"""Modèle d'un dossier de trophées PS3 (dev_hdd0/home/XXXXXXXX/trophy/NPWRxxxxx_00).

Port Python de TROPHYParser (darkautism, licence MIT), avec quelques corrections :
- TROPUSR.DAT et TROPTRNS.DAT reçoivent exactement les mêmes dates ;
- la date de création de la liste suit la date du premier trophée ;
- les fuseaux horaires (heure d'été comprise) sont gérés correctement ;
- TROPTRNS.DAT n'est jamais agrandi.
"""
from __future__ import annotations

import datetime as dt
import os
import re
import shutil
import tempfile
import json
import struct
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from .pfd import PFD

EPOCH = dt.datetime(1, 1, 1, tzinfo=dt.timezone.utc)
MAGIC = b"\x81\x8f\x54\xad"
GRADES = {"P": 1, "G": 2, "S": 3, "B": 4}
GRADE_NAMES = {1: "Platine", 2: "Or", 3: "Argent", 4: "Bronze"}
SYNC_NOT = b"\x00\x00\x10\x00"   # 0x100000 petit-boutiste, comme le fait la console
SYNC_FLAG = 0x01                 # octet 1 : déjà synchronisé PSN


class TrophyError(Exception):
    pass


def to_raw(t: dt.datetime | None) -> bytes:
    if t is None:
        return b"\0" * 16
    if t.tzinfo is None:
        raise ValueError("date sans fuseau horaire")
    us = (t - EPOCH) // dt.timedelta(microseconds=1)
    return struct.pack(">QQ", us, us)


def from_raw(b: bytes) -> dt.datetime | None:
    v = struct.unpack(">Q", b[:8])[0]
    return None if v == 0 else EPOCH + dt.timedelta(microseconds=v)


@dataclass
class Trophy:
    id: int
    grade: str            # P G S B
    hidden: bool
    name: str = ""
    detail: str = ""
    group: str | None = None  # None = jeu de base, sinon id du DLC
    pid: str | None = None    # trophée « parent » (le platine) ; -1 = ne compte pas pour le platine
    time: dt.datetime | None = None
    synced: bool = False

    @property
    def unlocked(self) -> bool:
        return self.time is not None


def _xml_from_sfm(path: str) -> ET.Element:
    raw = open(path, "rb").read()
    i = raw.find(b"<trophyconf")
    if i < 0:
        raise TrophyError(f"{os.path.basename(path)} illisible")
    txt = raw[i:].split(b"</trophyconf>")[0] + b"</trophyconf>"
    return ET.fromstring(txt.decode("utf-8", "replace"))


def _xml_escape(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rewrite_sfm_texts(raw: bytes, texts: dict[int, tuple[str, str]]) -> bytes:
    """Remplace <name>/<detail> des trophées dans un .SFM, sans toucher au reste du fichier.
    Garde l'en-tête binaire de 64 octets s'il existe (taille du XML à l'octet 8, puis XML
    complété de zéros jusqu'à un multiple de 16)."""
    head = b""
    body = raw
    if raw[:4] == b"\x45\x01\x95\xba":
        size = struct.unpack(">Q", raw[8:16])[0]
        head, body = raw[:64], raw[64:64 + size]
    txt = body.decode("utf-8")

    def one(m):
        tid = int(m.group(1))
        if tid not in texts:
            return m.group(0)
        name, detail = texts[tid]
        blk = m.group(0)
        blk = re.sub(r"(?s)(<name>).*?(</name>)", lambda x: x.group(1) + _xml_escape(name) + x.group(2), blk, count=1)
        blk = re.sub(r"(?s)(<detail>).*?(</detail>)", lambda x: x.group(1) + _xml_escape(detail) + x.group(2), blk, count=1)
        return blk
    txt = re.sub(r'(?s)<trophy\s+id="(\d+)"[^>]*>.*?</trophy>', one, txt)
    ET.fromstring(txt[txt.find("<trophyconf"):txt.rfind("</trophyconf>") + len("</trophyconf>")])  # XML toujours valide
    body = txt.encode("utf-8")
    if not head:
        return body
    head = head[:8] + struct.pack(">Q", len(body)) + head[16:]
    pad = (-len(body)) % 16
    return head + body + b"\0" * pad


def _records(data: bytes) -> dict[int, tuple[int, int, int]]:
    if data[:4] != MAGIC:
        raise TrophyError("fichier de trophées invalide")
    n = struct.unpack(">I", data[8:12])[0]
    out = {}
    for i in range(n):
        tid, size, _, used, off, _ = struct.unpack(">iiiiqq", data[48 + i * 32:80 + i * 32])
        out.setdefault(tid, (size, used, off))
    return out


def _journal_path(folder: str) -> str:
    folder = os.path.abspath(folder)
    return os.path.join(os.path.dirname(folder), f".{os.path.basename(folder)}.tf-publication.json")


def _sha(path: str) -> str:
    import hashlib
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def pending_publication(folder: str) -> bool:
    """Un enregistrement de ce set a-t-il été interrompu (journal présent, reprise pas encore faite) ?"""
    return os.path.exists(_journal_path(folder))


def _publish(folder: str, stage: str, files: list[str]) -> None:
    """Remplace les fichiers du set par ceux du dossier de travail. Les originaux sont d'abord mis de côté
    (copies VÉRIFIÉES) dans le dossier de travail et un journal est écrit : une interruption reste toujours
    récupérable. Si la remise en état immédiate échoue, journal et copies sont conservés pour recover()."""
    keep = os.path.join(stage, "_originaux")
    os.mkdir(keep)
    sums = {}
    for f in files:
        shutil.copy2(os.path.join(folder, f), keep)
        sums[f] = _sha(os.path.join(folder, f))
        if _sha(os.path.join(keep, f)) != sums[f]:
            shutil.rmtree(stage, ignore_errors=True)
            raise TrophyError(f"Copie de sécurité de {f} incorrecte : rien n'a été modifié.")
    order = [f for f in files if f != "PARAM.PFD"] + [f for f in files if f == "PARAM.PFD"]
    journal = _journal_path(folder)
    with open(journal + ".tmp", "w", encoding="utf-8") as j:
        json.dump({"dossier": os.path.basename(folder), "travail": os.path.basename(stage), "fichiers": order,
                   "sha256": sums}, j)
    os.replace(journal + ".tmp", journal)
    try:
        for f in order:
            os.replace(os.path.join(stage, f), os.path.join(folder, f))
    except BaseException as e:
        try:
            _restore(folder, keep, order, sums)
        except Exception:  # (un arrêt réel du processus ne passe pas ici : c'est recover() qui reprendra)
            raise TrophyError(f"Enregistrement interrompu ({e}) et remise en état impossible pour l'instant. "
                              f"Rien n'est perdu : la reprise sera retentée à la prochaine ouverture du jeu "
                              f"(copies dans {stage}).") from e
        os.remove(journal)
        shutil.rmtree(stage, ignore_errors=True)
        raise
    os.remove(journal)
    shutil.rmtree(stage, ignore_errors=True)


def _restore(folder: str, keep: str, files: list[str], sums: dict | None = None) -> None:
    """Remet les originaux. Vérifie AVANT de toucher au set que toutes les copies attendues sont là (et
    intactes si leurs empreintes sont connues), puis APRÈS que chaque fichier remis est identique à sa copie.
    Lève TrophyError sinon : l'appelant conserve alors journal et copies."""
    missing = [f for f in files if not os.path.isfile(os.path.join(keep, f))]
    if missing:
        raise TrophyError("Copies d'origine manquantes : " + ", ".join(missing))
    if sums:
        bad = [f for f in files if f in sums and _sha(os.path.join(keep, f)) != sums[f]]
        if bad:
            raise TrophyError("Copies d'origine altérées : " + ", ".join(bad))
    for f in files:
        tmp = os.path.join(folder, f + ".tf-restauration")
        shutil.copy2(os.path.join(keep, f), tmp)
        os.replace(tmp, os.path.join(folder, f))
    wrong = [f for f in files if _sha(os.path.join(folder, f)) != _sha(os.path.join(keep, f))]
    if wrong:
        raise TrophyError("Remise en état incomplète : " + ", ".join(wrong))


def recover(folder: str) -> list[str]:
    """Reprise après un arrêt brutal pendant une publication : remet les fichiers d'origine (état cohérent
    d'avant l'enregistrement) et efface le journal. Renvoie la liste des fichiers remis ([] si rien à faire).
    Si une copie manque ou ne correspond pas, lève TrophyError SANS rien effacer (journal et copies gardés) :
    la reprise pourra être retentée une fois le problème réglé."""
    journal = _journal_path(folder)
    if not os.path.exists(journal):
        return []
    with open(journal, encoding="utf-8") as j:
        info = json.load(j)
    stage = os.path.join(os.path.dirname(os.path.abspath(folder)), info["travail"])
    keep = os.path.join(stage, "_originaux")
    try:
        _restore(folder, keep, info["fichiers"], info.get("sha256"))
    except TrophyError as e:
        raise TrophyError(f"Un enregistrement précédent a été interrompu et la remise en état est impossible : {e}. "
                          f"Rien n'a été effacé (journal : {journal}). Restaure les fichiers manquants dans "
                          f"{keep}, ou utilise la copie de « _sauvegardes_trophees », puis rouvre le jeu.") from e
    os.remove(journal)
    shutil.rmtree(stage, ignore_errors=True)
    return list(info["fichiers"])


@dataclass
class TrophySet:
    folder: str
    np_id: str = ""
    title: str = ""
    account_id: str = ""
    trophies: list[Trophy] = field(default_factory=list)
    created: dt.datetime | None = None

    # ------------------------------------------------------------------ load
    @classmethod
    def load(cls, folder: str) -> "TrophySet":
        recovered = recover(folder)  # arrêt brutal pendant un enregistrement précédent : remise en état
        s = cls(folder)
        s.recovered = recovered
        s._pfd = PFD(folder)
        conf = _xml_from_sfm(os.path.join(folder, "TROPCONF.SFM"))
        names = {}
        trop_sfm = os.path.join(folder, "TROP.SFM")
        if os.path.exists(trop_sfm):
            x = _xml_from_sfm(trop_sfm)
            s.title = (x.findtext("title-name") or "").replace("\n", " ").strip()
            for t in x.iter("trophy"):
                names[int(t.get("id"))] = (t.findtext("name") or "", t.findtext("detail") or "")
        s.np_id = conf.findtext("npcommid") or ""
        if not s.title:
            s.title = (conf.findtext("title-name") or "").replace("\n", " ").strip()
        # Les DLC sont repérés par l'attribut gid="001" sur le trophée (les balises <group> ne contiennent
        # que le nom du pack). Certains fichiers imbriquent les trophées dans <group> : on gère les deux.
        s.groups = {g.get("id"): (g.findtext("name") or "").strip() for g in conf.findall("group")}
        for parent in [conf] + conf.findall("group"):
            for t in parent.findall("trophy"):
                tid = int(t.get("id"))
                gid = t.get("gid") or (None if parent is conf else parent.get("id"))
                if gid in ("", "000", None):
                    gid = None
                n, d = names.get(tid) or (t.findtext("name") or "", t.findtext("detail") or "")
                tr = Trophy(tid, t.get("ttype"), t.get("hidden") == "yes", n, d, gid)
                tr.pid = t.get("pid")
                s.trophies.append(tr)
        s.trophies.sort(key=lambda t: t.id)

        s._usr = bytearray(open(os.path.join(folder, "TROPUSR.DAT"), "rb").read())
        s._trns_encrypted = s._pfd.is_encrypted("TROPTRNS.DAT")
        s._trns = bytearray(s._pfd.decrypt_file("TROPTRNS.DAT") if s._trns_encrypted
                            else open(os.path.join(folder, "TROPTRNS.DAT"), "rb").read())
        r = _records(s._usr)
        s._ur = r
        o = r[2][2] + 16
        s.account_id = bytes(s._usr[o + 16:o + 32]).decode(errors="replace")
        s.created = from_raw(s._usr[r[5][2] + 32:r[5][2] + 48])
        base6 = r[6][2]
        for i, t in enumerate(s.trophies):
            b = s._usr[base6 + i * 112 + 16: base6 + (i + 1) * 112]
            if b[7]:
                t.time = from_raw(b[16:32])
            t.synced = bool(b[9] & SYNC_FLAG)
        o7 = r[7][2] + 16
        s._count7 = struct.unpack(">i", s._usr[o7:o7 + 4])[0]
        s._unlocked_at_load = sum(t.unlocked for t in s.trophies)
        return s

    # ------------------------------------------------------------ compte
    @staticmethod
    def read_sfo_account(path: str) -> tuple[str | None, str | None]:
        """ID de compte (et n° de profil si le chemin le contient) lus dans un PARAM.SFO :
        celui d'une sauvegarde de jeu (clé ACCOUNT_ID) ou d'un dossier de trophées (ACCOUNTID)."""
        sfo = open(path, "rb").read()
        if sfo[:4] != b"\0PSF":
            raise TrophyError("Ce fichier n'est pas un PARAM.SFO")
        _, _, kt, dt_, n = struct.unpack("<4sIIII", sfo[:20])
        acc = None
        for i in range(n):
            ko, _, ln, mx, do = struct.unpack("<HHIII", sfo[20 + i * 16:36 + i * 16])
            key = sfo[kt + ko:sfo.index(b"\0", kt + ko)]
            if key in (b"ACCOUNT_ID", b"ACCOUNTID"):
                v = sfo[dt_ + do:dt_ + do + 16].decode("ascii", "ignore").lower()
                if re.fullmatch(r"[0-9a-f]{16}", v) and v != "0" * 16:
                    acc = v
        m = re.search(r"home[/\\](\d{8})", os.path.abspath(path))
        return acc, (m.group(1) if m else None)

    def set_texts(self, texts: dict[int, tuple[str, str]]) -> int:
        """Nouveaux noms/descriptions (traduction). Écrits dans TROPCONF.SFM (et TROP.SFM s'il existe)
        à l'enregistrement, avec re-signature du PARAM.PFD. Retourne le nombre de trophées changés."""
        n = 0
        pend = getattr(self, "_new_texts", {})
        for t in self.trophies:
            if t.id in texts:
                name, detail = (x.strip() for x in texts[t.id])
                if name and (name, detail) != (t.name, t.detail):
                    t.name, t.detail = name, detail
                    pend[t.id] = (name, detail)
                    n += 1
        self._new_texts = pend
        return n

    def adopt(self, account_id: str, user_id: str = "00000001") -> None:
        """Adapte le set à un autre compte (ID de compte + n° de profil PS3)."""
        account_id = account_id.strip().lower()
        if not re.fullmatch(r"[0-9a-f]{16}", account_id):
            raise TrophyError("L'ID de compte doit faire 16 caractères hexadécimaux")
        if not re.fullmatch(r"\d{8}", user_id):
            raise TrophyError("Le n° de profil doit faire 8 chiffres (ex. 00000001)")
        self.account_id = account_id
        self._new_user_id = user_id

    def _write_account(self) -> None:
        acc = self.account_id.encode()
        o = self._ur[2][2] + 16
        self._usr[o + 16:o + 32] = acc
        o = _records(bytes(self._trns))[2][2] + 16
        self._trns[o + 16:o + 32] = acc
        p = os.path.join(self.folder, "PARAM.SFO")
        sfo = bytearray(open(p, "rb").read())
        _, _, kt, dt_, n = struct.unpack("<4sIIII", sfo[:20])
        for i in range(n):
            ko, _, ln, mx, do = struct.unpack("<HHIII", sfo[20 + i * 16:36 + i * 16])
            key = sfo[kt + ko:sfo.index(b"\0", kt + ko)]
            if key == b"ACCOUNTID":
                sfo[dt_ + do:dt_ + do + 16] = acc
        with open(p, "wb") as f:
            f.write(sfo)

    # ---------------------------------------------------------------- edit
    def get(self, tid: int) -> Trophy:
        return self.trophies[tid]

    def set_time(self, tid: int, when: dt.datetime | None) -> None:
        t = self.get(tid)
        if t.synced:
            raise TrophyError(f"Le trophée {tid} est déjà synchronisé avec le PSN")
        t.time = when

    def base_ids(self) -> list[int]:
        """Trophées nécessaires au platine : ceux rattachés au platine (pid), sinon ceux hors DLC."""
        plat = self.platinum()
        if plat is not None:
            linked = [t.id for t in self.trophies if t.grade != "P" and t.pid not in (None, "", "-1")
                      and int(t.pid) == plat.id]
            if linked:
                return linked
        return [t.id for t in self.trophies if t.group is None and t.grade != "P"]

    def platinum(self) -> Trophy | None:
        return next((t for t in self.trophies if t.grade == "P"), None)

    def problems(self) -> list[str]:
        """Liste des incohérences visibles."""
        out = []
        plat = self.platinum()
        got = [t for t in self.trophies if t.unlocked]
        if plat and plat.unlocked:
            missing = [i for i in self.base_ids() if not self.get(i).unlocked]
            if missing:
                out.append(f"Platine débloqué alors qu'il manque {len(missing)} trophée(s)")
            base = set(self.base_ids())
            later = [t.id for t in got if t.id in base and t.time > plat.time]
            if later:
                out.append(f"Trophée(s) {later} obtenus après le platine")
        if self.created and got:
            early = [t.id for t in got if t.time < self.created]
            if early:
                out.append(f"Trophée(s) {early} datés avant la création de la liste")
        return out

    # ---------------------------------------------------------------- save
    def _write_usr(self) -> None:
        u, r = self._usr, self._ur
        unlocked = [t for t in self.trophies if t.unlocked]
        base6 = r[6][2]
        mask = [0, 0, 0, 0]
        for i, t in enumerate(self.trophies):
            o = base6 + i * 112 + 16
            if t.synced:
                mask[t.id // 32] |= 1 << (t.id % 32)
                continue
            u[o + 4:o + 8] = struct.pack(">I", 1 if t.unlocked else 0)
            u[o + 8:o + 12] = SYNC_NOT if t.unlocked else b"\0" * 4
            u[o + 16:o + 32] = to_raw(t.time)
            if t.unlocked:
                mask[t.id // 32] |= 1 << (t.id % 32)
        # bloc 5 : infos de liste
        o5 = r[5][2] + 16
        last = max((t.time for t in unlocked), default=None)
        if self.created:
            u[o5 + 16:o5 + 32] = to_raw(self.created)
        if last:
            u[o5 + 64:o5 + 80] = to_raw(last)
            u[o5 + 32:o5 + 48] = to_raw(last + dt.timedelta(minutes=2))
        u[o5 + 112:o5 + 116] = struct.pack(">i", len(unlocked))
        u[o5 + 128:o5 + 144] = struct.pack(">4I", *mask)
        # bloc 7 : compteur
        o7 = r[7][2] + 16
        u[o7:o7 + 4] = struct.pack(">i", self._count7 + len(unlocked) - self._unlocked_at_load)
        # date d'installation de la liste (bloc 7, +16) : la console la remplit quand le jeu installe ses
        # trophées ; les sets copiés d'une autre console l'ont souvent à zéro, et la PS3 ne les affiche pas.
        if u[o7 + 16:o7 + 24] == b"\0" * 8:
            when = self.created or dt.datetime.now(dt.timezone.utc)
            u[o7 + 16:o7 + 24] = to_raw(when)[:8]

    def _write_trns(self) -> None:
        d = self._trns
        r = _records(bytes(d))
        o3 = r[3][2] + 16
        size4, used4, off4 = r[4]
        stride = size4 + 16
        slots = min(used4, (len(d) - off4) // stride) - 1
        entries = sorted([t for t in self.trophies if t.unlocked], key=lambda t: (t.time, t.grade == "P"))
        if len(entries) > slots:
            raise TrophyError("TROPTRNS.DAT trop petit pour ce nombre de trophées")
        # bloc d'initialisation (première ouverture du jeu)
        if self.created:
            d[off4 + 16 + 32:off4 + 16 + 48] = to_raw(self.created)
        synced = 0
        for i in range(slots):
            o = off4 + (i + 1) * stride + 16
            blk = bytearray(size4)
            blk[0:4] = struct.pack(">i", i + 1)
            if i < len(entries):
                t = entries[i]
                blk[4:8] = struct.pack(">I", 2)
                blk[8:12] = struct.pack(">I", 1 if t.synced else 0)
                blk[32:36] = struct.pack(">i", t.id)
                blk[36:40] = struct.pack(">i", GRADES[t.grade])
                blk[40:44] = SYNC_NOT
                blk[48:64] = to_raw(t.time)
                synced += t.synced
            d[o:o + size4] = blk
        d[o3 + 20:o3 + 24] = struct.pack(">i", len(entries) + 1)
        d[o3 + 24:o3 + 28] = struct.pack(">i", synced + 1)

    SET_FILES = ("TROPUSR.DAT", "TROPTRNS.DAT", "PARAM.PFD", "PARAM.SFO", "TROPCONF.SFM", "TROP.SFM")

    def _backup(self) -> str:
        """Copie de sécurité à côté du dossier (jamais dedans, pour ne pas la recopier sur la PS3).
        Nom réservé de façon exclusive : deux sauvegardes dans la même seconde ne se gênent pas."""
        folder = os.path.abspath(self.folder)
        root = os.path.join(os.path.dirname(folder), "_sauvegardes_trophees")
        os.makedirs(root, exist_ok=True)
        stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        base = os.path.join(root, f"{os.path.basename(folder)}_{stamp}")
        n = 1
        while True:
            bdir = base if n == 1 else f"{base}_{n}"
            try:
                os.mkdir(bdir)  # échoue si le nom existe déjà : réservation exclusive
                break
            except FileExistsError:
                n += 1
        for f in self.SET_FILES:
            if os.path.exists(os.path.join(self.folder, f)):
                shutil.copy2(os.path.join(self.folder, f), bdir)
        return bdir

    def save(self, backup: bool = True) -> str | None:
        """Écrit le set de façon sûre :
        1. sauvegarde (facultative) ;
        2. TOUS les fichiers sont préparés et signés dans un dossier de travail à côté du set, puis la
           signature est vérifiée — le set d'origine n'est pas touché tant que tout n'est pas prêt ;
        3. publication : un journal est écrit, les fichiers remplacent les originaux (PARAM.PFD en dernier),
           puis le journal est effacé. En cas d'erreur pendant la publication, les originaux sont remis.
           Après un arrêt brutal, le prochain TrophySet.load() termine la remise en état (voir recover)."""
        bdir = self._backup() if backup else None
        folder = os.path.abspath(self.folder)
        parent = os.path.dirname(folder)
        stage = tempfile.mkdtemp(prefix=f".{os.path.basename(folder)}.tf-travail-", dir=parent)
        present = [f for f in self.SET_FILES if os.path.exists(os.path.join(folder, f))]
        orig_folder, orig_pfd = self.folder, self._pfd
        try:
            for f in present:
                shutil.copy2(os.path.join(folder, f), stage)
            self.folder = stage
            self._pfd = PFD(stage)
            self._write_files(stage)
            checks = PFD(stage).verify()
            bad = [k for k, ok in checks.items() if not ok]
            if bad:
                raise TrophyError("Signature incorrecte après préparation, rien n'a été modifié : " + ", ".join(bad))
        except BaseException:
            self.folder, self._pfd = orig_folder, orig_pfd
            shutil.rmtree(stage, ignore_errors=True)
            raise
        self.folder = orig_folder
        _publish(folder, stage, present)
        self._pfd = PFD(folder)
        self._new_user_id = None
        self._new_texts = {}
        return bdir

    def _write_files(self, where: str) -> None:
        """Écrit tous les fichiers modifiés dans `where` (le dossier de travail) et les signe."""
        signed = ["TROPUSR.DAT", "TROPTRNS.DAT"]
        texts = getattr(self, "_new_texts", None)
        if texts:
            for f in ("TROPCONF.SFM", "TROP.SFM"):
                p = os.path.join(where, f)
                if os.path.exists(p):
                    new = rewrite_sfm_texts(open(p, "rb").read(), texts)
                    with open(p, "wb") as fh:
                        fh.write(new)
            signed.append("TROPCONF.SFM")
        new_uid = getattr(self, "_new_user_id", None)
        if not new_uid and not self._pfd.verify().get("fichier PARAM.SFO", True):
            new_uid = "00000001"  # signature de PARAM.SFO déjà cassée dans le set d'origine : on la refait
        if getattr(self, "_new_user_id", None):
            self._write_account()
        self._write_usr()
        self._write_trns()
        with open(os.path.join(where, "TROPUSR.DAT"), "wb") as f:
            f.write(self._usr)
        trns = bytes(self._trns)
        if self._trns_encrypted:
            trns = self._pfd.encrypt_bytes("TROPTRNS.DAT", trns)
        with open(os.path.join(where, "TROPTRNS.DAT"), "wb") as f:
            f.write(trns)
        self._pfd.resign(files=signed, sfo_user_id=new_uid)
        self._pfd.save()

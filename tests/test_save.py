"""Enregistrement d'un set de bout en bout (relecture Claude ↔ Codex, messages 001 et 002).

Nécessite un vrai dossier de trophées (jamais versionné) :
    TF_SAMPLE_SET=/chemin/vers/NPWRxxxxx_00 pytest
"""
import datetime as dt
import hashlib
import os
import shutil

import pytest

pytestmark = pytest.mark.skipif(not os.environ.get("TF_SAMPLE_SET"), reason="TF_SAMPLE_SET non défini")

FILES = ("TROPUSR.DAT", "TROPTRNS.DAT", "PARAM.PFD", "PARAM.SFO", "TROPCONF.SFM", "TROP.SFM")


def _digest(folder):
    return {f: hashlib.sha256(open(os.path.join(folder, f), "rb").read()).hexdigest()
            for f in FILES if os.path.exists(os.path.join(folder, f))}


@pytest.fixture
def setdir(tmp_path):
    d = tmp_path / "dossier é 名前" / "NPWR_TEST_00"  # espaces, accents et japonais dans le chemin
    shutil.copytree(os.environ["TF_SAMPLE_SET"], d)
    return str(d)


def _modify(ts):
    t = ts.trophies[1]
    when = dt.datetime(2020, 5, 17, 21, 30, 12, tzinfo=dt.timezone(dt.timedelta(hours=2)))
    ts.set_time(t.id, when)
    return t.id


def _traces(setdir):
    parent = os.path.dirname(setdir)
    return [n for n in os.listdir(parent) if "tf-travail" in n or "tf-publication" in n]


def test_bout_en_bout(setdir):
    from ps3trophy.pfd import PFD
    from ps3trophy.trophyset import TrophySet
    avant = _digest(setdir)
    ts = TrophySet.load(setdir)
    tid = _modify(ts)
    want = ts.trophies[1].time
    bdir = ts.save(backup=True)
    assert all(PFD(setdir).verify().values())
    again = TrophySet.load(setdir)
    assert again.trophies[1].id == tid and again.trophies[1].time == want and again.recovered == []
    assert _digest(bdir) == avant  # la sauvegarde contient l'état d'origine
    assert _traces(setdir) == []   # ni dossier de travail ni journal laissés derrière


@pytest.mark.parametrize("moment", ["copie_de_travail", "ecriture_finale"])
def test_erreur_pendant_preparation_ne_touche_pas_le_set(setdir, monkeypatch, moment):
    """Cas de Codex : erreur à l'écriture de TROPTRNS.DAT, après la sauvegarde. Le set doit rester intact.
    Deux moments : pendant la copie vers le dossier de travail, ou à l'écriture du TROPTRNS.DAT modifié."""
    import builtins
    from ps3trophy.trophyset import TrophySet
    avant = _digest(setdir)
    ts = TrophySet.load(setdir)
    _modify(ts)
    real_open = builtins.open
    armed = {"on": moment == "copie_de_travail"}
    real_trns = TrophySet._write_trns

    def arm(self):
        armed["on"] = True
        return real_trns(self)
    monkeypatch.setattr(TrophySet, "_write_trns", arm)

    def fail(path, mode="r", *a, **k):
        p = os.fspath(path)
        if armed["on"] and "w" in mode and p.endswith("TROPTRNS.DAT") and "_sauvegardes_trophees" not in p:
            raise OSError("panne simulée")
        return real_open(path, mode, *a, **k)
    monkeypatch.setattr(builtins, "open", fail)
    with pytest.raises(OSError):
        ts.save(backup=True)
    monkeypatch.setattr(builtins, "open", real_open)
    assert _digest(setdir) == avant and _traces(setdir) == []
    root = os.path.join(os.path.dirname(setdir), "_sauvegardes_trophees")
    assert len(os.listdir(root)) == 1 and _digest(os.path.join(root, os.listdir(root)[0])) == avant


def test_erreur_pendant_publication_remet_les_originaux(setdir, monkeypatch):
    from ps3trophy import trophyset as T
    from ps3trophy.pfd import PFD
    avant = _digest(setdir)
    ts = T.TrophySet.load(setdir)
    _modify(ts)
    real = os.replace
    n = {"i": 0}

    def flaky(src, dst):
        if os.path.dirname(os.path.abspath(dst)) == os.path.abspath(setdir) and "tf-travail" in src:
            n["i"] += 1
            if n["i"] == 2:
                raise OSError("disque plein simulé")
        return real(src, dst)
    monkeypatch.setattr(T.os, "replace", flaky)
    with pytest.raises(OSError):
        ts.save(backup=False)
    monkeypatch.setattr(T.os, "replace", real)
    assert _digest(setdir) == avant and _traces(setdir) == []
    assert all(PFD(setdir).verify().values())


def test_arret_brutal_repris_au_chargement(setdir, monkeypatch):
    """Arrêt brutal au milieu de la publication (la remise en état n'a pas eu lieu) : le chargement suivant
    remet l'état d'origine, cohérent et signé."""
    from ps3trophy import trophyset as T
    from ps3trophy.pfd import PFD
    avant = _digest(setdir)
    _crash_mid_publish(T, setdir, monkeypatch)
    assert _digest(setdir) != avant and _traces(setdir)  # état mélangé + journal présent
    again = T.TrophySet.load(setdir)
    assert again.recovered and _digest(setdir) == avant and _traces(setdir) == []
    assert all(PFD(setdir).verify().values())


def test_deux_sauvegardes_dans_la_meme_seconde(setdir, monkeypatch):
    from ps3trophy import trophyset as T
    fixed = dt.datetime(2026, 12, 17, 12, 0, 0)

    class FakeDT(dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed
    monkeypatch.setattr(T.dt, "datetime", FakeDT)
    ts = T.TrophySet.load(setdir)
    b1 = ts.save(backup=True)
    b2 = ts.save(backup=True)
    assert b1 != b2 and b2 == b1 + "_2" and os.path.isdir(b1) and os.path.isdir(b2)


def test_signature_sfo_deja_cassee(setdir):
    """Précondition forcée (Codex) : PARAM.SFO modifié d'un octet → sa vérification échoue avant ; après
    l'enregistrement, tous les contrôles locaux passent."""
    from ps3trophy.pfd import PFD
    from ps3trophy.trophyset import TrophySet
    with open(os.path.join(setdir, "PARAM.SFO"), "ab") as f:
        f.write(b"\0")
    assert not PFD(setdir).verify().get("fichier PARAM.SFO", True)
    ts = TrophySet.load(setdir)
    ts.save(backup=False)
    assert all(PFD(setdir).verify().values())


def _crash_mid_publish(T, setdir, monkeypatch):
    """Arrêt brutal au 2e remplacement, sans remise en état : laisse un état mélangé + journal."""
    ts = T.TrophySet.load(setdir)
    _modify(ts)
    real = os.replace
    n = {"i": 0}

    class Coupure(BaseException):
        pass

    def coupe(src, dst):
        if os.path.dirname(os.path.abspath(dst)) == os.path.abspath(setdir) and "tf-travail" in src:
            n["i"] += 1
            if n["i"] == 2:
                raise Coupure()
        return real(src, dst)
    monkeypatch.setattr(T.os, "replace", coupe)
    monkeypatch.setattr(T, "_restore", lambda *a, **k: (_ for _ in ()).throw(Coupure()))
    with pytest.raises(Coupure):
        ts.save(backup=False)
    monkeypatch.undo()


def test_reprise_avec_copie_manquante_ne_detruit_rien(setdir, monkeypatch, tmp_path):
    """Cas de Codex (004) : une copie d'origine a disparu avant la réouverture. Attendu : erreur explicite,
    journal et copies conservés ; une fois la copie remise, la réouverture suivante restaure l'état initial."""
    from ps3trophy import trophyset as T
    from ps3trophy.pfd import PFD
    avant = _digest(setdir)
    _crash_mid_publish(T, setdir, monkeypatch)
    parent = os.path.dirname(setdir)
    stage = [n for n in os.listdir(parent) if "tf-travail" in n][0]
    keep = os.path.join(parent, stage, "_originaux")
    cache = str(tmp_path / "TROPUSR.DAT.mis_de_cote")
    shutil.move(os.path.join(keep, "TROPUSR.DAT"), cache)
    with pytest.raises(T.TrophyError, match="manquantes"):
        T.TrophySet.load(setdir)
    assert T.pending_publication(setdir) and os.path.isdir(keep)  # rien d'effacé
    shutil.move(cache, os.path.join(keep, "TROPUSR.DAT"))
    again = T.TrophySet.load(setdir)
    assert again.recovered and _digest(setdir) == avant and _traces(setdir) == []
    assert all(PFD(setdir).verify().values())


def test_reprise_avec_copie_alteree_ne_detruit_rien(setdir, monkeypatch):
    from ps3trophy import trophyset as T
    _crash_mid_publish(T, setdir, monkeypatch)
    parent = os.path.dirname(setdir)
    keep = os.path.join(parent, [n for n in os.listdir(parent) if "tf-travail" in n][0], "_originaux")
    with open(os.path.join(keep, "PARAM.SFO"), "ab") as f:
        f.write(b"!")
    with pytest.raises(T.TrophyError, match="altérées"):
        T.TrophySet.load(setdir)
    assert T.pending_publication(setdir)


def test_remise_immediate_impossible_garde_journal_et_copies(setdir, monkeypatch):
    """Branche de remise en état immédiate de _publish : si elle échoue (copie manquante), le journal et les
    copies restent, l'erreur le dit, et la réouverture (copie remise) restaure l'état initial."""
    from ps3trophy import trophyset as T
    from ps3trophy.pfd import PFD
    avant = _digest(setdir)
    ts = T.TrophySet.load(setdir)
    _modify(ts)
    real = os.replace
    state = {"i": 0, "keep": None}

    def flaky(src, dst):
        if os.path.dirname(os.path.abspath(dst)) == os.path.abspath(setdir) and "tf-travail" in src:
            state["i"] += 1
            if state["i"] == 2:
                state["keep"] = os.path.join(os.path.dirname(src), "_originaux")
                os.rename(os.path.join(state["keep"], "TROPTRNS.DAT"), os.path.join(state["keep"], "x"))
                raise OSError("disque plein simulé")
        return real(src, dst)
    monkeypatch.setattr(T.os, "replace", flaky)
    with pytest.raises(T.TrophyError, match="remise en état impossible"):
        ts.save(backup=False)
    monkeypatch.undo()
    assert T.pending_publication(setdir) and os.path.isdir(state["keep"])
    os.rename(os.path.join(state["keep"], "x"), os.path.join(state["keep"], "TROPTRNS.DAT"))
    again = T.TrophySet.load(setdir)
    assert again.recovered and _digest(setdir) == avant and all(PFD(setdir).verify().values())

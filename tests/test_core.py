"""Tests sans données personnelles : lecture des pages web, index _TROPSYS_, FTP, chemins.

Pour tester aussi la signature sur un vrai dossier de trophées :
    TF_SAMPLE_SET=/chemin/vers/NPWRxxxxx_00 pytest
"""
import ftplib
import os
import shutil
import struct
import threading

import pytest

from ps3trophy import paths, tropsys
from ps3trophy.rarete import extract_timeline

PSNP_ROW = ('<tr><td><a class="title" href="/trophy/1-x/{i}-y">{name}</a><br>{desc}</td>'
            "<td>{date}<br>{hour}</td><td><span>{pct}</span></td></tr>")


def psnp_page(rows, extra=""):
    return extra + "<table>" + "".join(PSNP_ROW.format(i=i + 1, name=n, desc=d, date=a, hour=b, pct=p)
                                       for i, (n, d, a, b, p) in enumerate(rows)) + "</table>"


def test_timeline_ignores_100_percent_in_description():
    names = {0: "Platinum", 1: "Story Assembler"}
    page = psnp_page([("Platinum", "All trophies.", "19th Jul 2026", "5:22:46 PM", "9.93%"),
                      ("Story Assembler", "Collected 100% of the stories.", "18th Jul 2026", "9:01:02 PM", "20.5%")])
    tl = extract_timeline(page, names)
    assert set(tl) == {0, 1}


def test_timeline_maps_by_position_when_languages_differ():
    names = {0: "Meister des Dschungels", 1: "Erstes Blut"}
    page = psnp_page([("Mastered the Jungle", "Obtain all.", "18th Jun 2023", "2:46:42 PM", "15.43%"),
                      ("First Blood", "Kill.", "15th May 2023", "9:01:02 PM", "93.25%")],
                     extra="<div>Latest: 1st Jan 2024 3:00:00 PM</div>")
    tl = extract_timeline(page, names)
    assert tl[0].year == 2023 and tl[0].month == 6
    assert tl[1].month == 5


def _tropsys_plain(listed_sets):
    """TROPSYS.DAT déchiffré, même structure que celui d'une PS3."""
    used = len(listed_sets)
    d = bytearray(384)
    d[:4] = tropsys.MAGIC
    d[4:8] = b"\x00\x01\x00\x00"
    d[8:12] = struct.pack(">I", 4)
    for k, t in enumerate([(1, 48, 1, 1, 176, 0), (3, 48, 1, 1, 240, 0), (2, 64, 1, 1, 304, 0),
                           (0x100, 80, 1, used, 384, 0)]):
        struct.pack_into(">iiiiqq", d, 48 + k * 32, *t)
    for k, np in enumerate(listed_sets):
        d += struct.pack(">iiii", 0x100, 80, k, 0) + np.encode().ljust(16, b"\0") + b"\x01" + b"\0" * 15 \
            + b"\xaa" * 16 + b"\0" * 32
    return bytes(d)


def test_tropsys_adds_missing_sets_only():
    plain = _tropsys_plain(["NPWR01247_00", "NPWR00637_00"])
    new, added = tropsys.add_sets(plain, ["NPWR03297_00", "NPWR00637_00"])
    assert added == ["NPWR03297_00"]
    assert tropsys.listed(new) == ["NPWR01247_00", "NPWR00637_00", "NPWR03297_00"]
    assert len(new) == len(plain) + 96
    assert new[-48:-32] == b"\xaa" * 16  # valeur commune recopiée


def test_tropsys_needs_one_listed_game():
    with pytest.raises(tropsys.TropsysError):
        tropsys.add_sets(_tropsys_plain([]), ["NPWR03297_00"])


def test_paths_are_absolute():
    for p in (paths.DATA, paths.WORK, paths.STOCK, paths.HUB):
        assert os.path.isabs(p)
    assert paths.MOD in ("Cmd", "Ctrl")


@pytest.fixture
def fake_ps3(tmp_path):
    pyftpdlib = pytest.importorskip("pyftpdlib")  # noqa: F841
    from pyftpdlib.authorizers import DummyAuthorizer
    from pyftpdlib.handlers import FTPHandler
    from pyftpdlib.servers import FTPServer
    root = tmp_path / "ps3"
    (root / "dev_hdd0/home/00000001/trophy").mkdir(parents=True)
    (root / "dev_hdd0/home/00000001/localusername").write_text("Max")
    (root / "dev_flash2/etc").mkdir(parents=True)
    auth = DummyAuthorizer()
    auth.add_anonymous(str(root), perm="elradfmwMT")
    handler = type("H", (FTPHandler,), {"authorizer": auth, "banner": "webMAN test"})
    server = FTPServer(("127.0.0.1", 0), handler)
    port = server.socket.getsockname()[1]
    t = threading.Thread(target=server.serve_forever, kwargs={"timeout": 0.2}, daemon=True)
    t.start()
    yield root, port
    server.close_all()


def test_ftp_upload_cleans_macos_junk_and_protects_system(fake_ps3, tmp_path):
    from ps3trophy.ps3ftp import PS3FTP
    root, port = fake_ps3
    local = tmp_path / "NPWR09999_00"
    local.mkdir()
    for n in ("PARAM.SFO", "PARAM.PFD", "TROPUSR.DAT", "._PARAM.SFO", "PARAM.SFO_ORIGINAL"):
        (local / n).write_bytes(b"x")
    remote = root / "dev_hdd0/home/00000001/trophy/NPWR09999_00"
    remote.mkdir()
    (remote / "._TROP000.PNG").write_bytes(b"junk")
    with PS3FTP("127.0.0.1", port) as f:
        assert f.profile_names() == {"00000001": "Max"}
        f.upload_set(str(local), "00000001")
        with pytest.raises(PermissionError):
            f.delete("/dev_flash2/etc", True)
        with pytest.raises(PermissionError):
            f.delete("/dev_hdd0/home/00000001", True)
    assert sorted(os.listdir(remote)) == ["PARAM.PFD", "PARAM.SFO", "TROPUSR.DAT"]


@pytest.mark.skipif(not os.environ.get("TF_SAMPLE_SET"), reason="TF_SAMPLE_SET non défini")
def test_resign_round_trip(tmp_path):
    from ps3trophy.pfd import PFD
    from ps3trophy.trophyset import TrophySet
    src = os.environ["TF_SAMPLE_SET"]
    dst = tmp_path / "set"
    shutil.copytree(src, dst)
    ts = TrophySet.load(str(dst))
    before = [t.time for t in ts.trophies]
    ts.save(backup=False)
    assert all(PFD(str(dst)).verify().values())
    assert [t.time for t in TrophySet.load(str(dst)).trophies] == before


def test_flags_ignore_psnprofiles_sidebar():
    """Un sujet du forum dans la barre latérale ne doit pas rendre le platine « impossible »."""
    from ps3trophy.rarete import extract_flags
    names = {0: "Platinum", 1: "First"}
    rows = "".join(f'<tr><td><a class="title" href="/trophy/1-x/{i + 1}-t">{n}</a></td><td>5.0%</td></tr>'
                   for i, n in names.items())
    page = f"<table>{rows}</table><div>3 replies blur platinum unobtainable if you didn't create an account</div>"
    assert extract_flags(page, names) == {}
    bad = page.replace(">First</a></td><td>", ">First</a></td><td>Now unobtainable, servers closed ")
    assert list(extract_flags(bad, names)) == [1]


def test_ftp_retries_busy_data_socket(tmp_path):
    """webMAN répond parfois « 421 Could not create socket » : l'envoi doit réessayer tout seul."""
    import threading
    from pyftpdlib.authorizers import DummyAuthorizer
    from pyftpdlib.handlers import FTPHandler
    from pyftpdlib.servers import FTPServer
    from ps3trophy import ps3ftp
    a = DummyAuthorizer()
    a.add_anonymous(str(tmp_path), perm="elradfmwMT")
    fails = {"n": 2}

    class H(FTPHandler):
        authorizer = a

        def ftp_PASV(self, line):
            if fails["n"]:
                fails["n"] -= 1
                return self.respond("421 Could not create socket")
            return super().ftp_PASV(line)
    srv = FTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, kwargs={"timeout": 0.1}, daemon=True).start()
    try:
        f = ps3ftp.PS3FTP("127.0.0.1", srv.address[1], timeout=5)
        src = tmp_path / "a.bin"
        src.write_bytes(b"x" * 1000)
        f.ftp.mkd("/dev_hdd0")
        f.upload_file(str(src), "/dev_hdd0/b.bin")
        f.close()
        assert (tmp_path / "dev_hdd0" / "b.bin").read_bytes() == b"x" * 1000 and fails["n"] == 0
    finally:
        srv.close_all()

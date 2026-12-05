# -*- mode: python ; coding: utf-8 -*-
# Compilation de Trophy Forge avec PyInstaller :  pyinstaller TrophyForge.spec
# Donne dist/Trophy Forge.app (macOS) ou dist/TrophyForge/TrophyForge.exe (Windows).
import sys

block_cipher = None
hidden = ["PySide6.QtWebView", "PySide6.QtQuick", "PySide6.QtQml", "cryptography"]

a = Analysis(
    ["TrophyForge.py"],
    pathex=["."],
    datas=[("ps3trophy/icon.png", "ps3trophy"), ("profils", "profils")],
    hiddenimports=hidden,
    excludes=["tkinter"],
    cipher=block_cipher,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
icon = "packaging/windows/TrophyForge.ico" if sys.platform.startswith("win") else "packaging/macos/AppIcon.icns"
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name="TrophyForge",
    console=False,
    icon=icon,
)
coll = COLLECT(exe, a.binaries, a.zipfiles, a.datas, name="TrophyForge")
if sys.platform == "darwin":
    app = BUNDLE(
        coll,
        name="Trophy Forge.app",
        icon="packaging/macos/AppIcon.icns",
        bundle_identifier="com.obole.trophyforge",
        info_plist={"CFBundleShortVersionString": "2.0", "CFBundleVersion": "2.0",
                    "NSHighResolutionCapable": True, "LSMinimumSystemVersion": "11.0"},
    )

# -*- mode: python ; coding: utf-8 -*-

import sys

icon_stem = "img/app"
icon_png = icon_stem + ".png"

if sys.platform == "win32":
    icon = icon_stem + ".ico"
    platform_name = "win"
elif sys.platform == "linux":
    icon = icon_png
    platform_name = "linux"
elif sys.platform == "darwin":
    icon = icon_stem + ".icns"
    platform_name = "macos"
else:
    raise RuntimeError(f"Unsupported platform: {sys.platform}")

name = f"LazyAccCannonCalc_{platform_name}"


a = Analysis(
    ['app/GUI.py'],
    pathex=[],
    binaries=[],
    datas=[('src', 'src'), ('src_cheap', 'src_cheap'), (icon, 'img'), (icon_png, 'img')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

if sys.platform == "darwin":
    # Gather the executable and its dependencies for Finder
    exe = EXE(
        pyz,
        a.scripts,
        [],
        exclude_binaries=True,
        name=name,
        console=False,
    )
    files = COLLECT(exe, a.binaries, a.datas, name=name)

    # Wrap the files in a macOS app with the calculator icon
    app = BUNDLE(
        files,
        name=f"{name}.app",
        icon=icon,
        bundle_identifier="com.github.jimberrydev.lazyacccannoncalc",
    )
else:
    # Build a single executable for Windows and Linux
    exe = EXE(
        pyz,
        a.scripts,
        a.binaries,
        a.datas,
        [],
        name=name,
        debug=False,
        bootloader_ignore_signals=False,
        strip=False,
        upx=True,
        upx_exclude=[],
        runtime_tmpdir=None,
        console=False,
        disable_windowed_traceback=False,
        argv_emulation=False,
        target_arch=None,
        codesign_identity=None,
        entitlements_file=None,
        icon=icon,
    )

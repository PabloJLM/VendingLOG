# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['../vending_sim/app.py'],
    pathex=[],
    binaries=[],
    datas=[('C:/Users/pablo/OneDrive/Desktop/vending_sim/bg', 'bg'), ('C:/Users/pablo/OneDrive/Desktop/vending_sim/img', 'img'), ('C:/Users/pablo/OneDrive/Desktop/vending_sim/hdl', 'hdl'), ('C:/Users/pablo/OneDrive/Desktop/vending_sim/gtkwave-3.3.100-bin-win64', 'gtkwave-3.3.100-bin-win64'), ('C:/Users/pablo/OneDrive/Desktop/vending_sim/temas.json', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='VendingSim',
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
)

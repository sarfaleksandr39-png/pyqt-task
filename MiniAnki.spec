# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['mini_anki/authorization.py'],
    pathex=[],
    binaries=[],
    datas=[('mini_anki/the_main_window_design.ui', '.'), ('mini_anki/match_game.ui', '.'), ('mini_anki/write_game.ui', '.'), ('mini_anki/scramble_game.ui', '.'), ('mini_anki/e.qm', '.'), ('mini_anki/images', 'images')],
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
    name='MiniAnki',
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

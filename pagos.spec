# -*- mode: python ; coding: utf-8 -*-
import os

block_cipher = None
ROOT = os.path.dirname(os.path.abspath(SPEC))

a = Analysis(
    [os.path.join(ROOT, 'frontend', 'app.py')],
    pathex=[ROOT],
    binaries=[],
    datas=[
        (os.path.join(ROOT, 'esquemas'), 'esquemas'),
        (os.path.join(ROOT, 'src'), 'src'),
        (os.path.join(ROOT, 'frontend'), 'frontend'),
    ],
    hiddenimports=[
        'src.calculo',
        'src.load',
        'esquemas.reglas_alimentacion',
        'esquemas.reglas_pago_actividad',
        'esquemas.columnas_fuente_verdad',
        'frontend.themes',
        'frontend.page_procesamiento',
        'frontend.page_historial',
        'frontend.page_configuracion',
        'frontend.dialogo_efectividad',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'ipykernel', 'jupyter', 'notebook', 'matplotlib', 'tkinter',
        'pytest', 'sphinx',
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='PagosAutomaticos',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='PagosAutomaticos',
)

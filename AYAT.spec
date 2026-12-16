# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_all

site_packages = Path(".venv/Lib/site-packages")

# Bundle entire site-packages packages needed at runtime
google_path = site_packages / "google"

datas = [
    ('core/prompt.txt', 'core'),
    ('configs', 'configs'),
    (str(google_path), 'google'),
    (str(site_packages / 'tenacity'), 'tenacity'),
    (str(site_packages / 'websockets'), 'websockets'),
]
binaries = []

hiddenimports = [
    'google.genai',
    'google.genai._generative_models',
    'google.genai.types',
    'google.genai.api_client',
    'google.genai.chats',
    'google.genai.errors',
    'google.auth',
    'google.auth.environment_vars',
    'google.auth.transport',
    'google.auth.transport.requests',
    'sounddevice',
    'numpy',
    'PyQt6',
    'PyQt6.QtCore',
    'PyQt6.QtGui',
    'PyQt6.QtWidgets',
    'httpx',
    'fastapi',
    'uvicorn',
    'psutil',
    'pydantic',
    'pypdf',
    'requests',
    'urllib3',
    'certifi',
    'tenacity',
    'truststore',
    'websockets',
    'websockets.asyncio',
    'websockets.asyncio.client',
    'miniaudio',
]

for pkg in ['google', 'pydantic', 'fastapi', 'uvicorn', 'psutil']:
    try:
        p_datas, p_binaries, p_hidden = collect_all(pkg)
        for d in p_datas:
            if d not in datas:
                datas.append(d)
        for b in p_binaries:
            if b not in binaries:
                binaries.append(b)
        for h in p_hidden:
            if h not in hiddenimports:
                hiddenimports.append(h)
    except Exception:
        pass

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['PySide6', 'PySide2', 'tkinter', 'unittest', 'test'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='AYAT',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='AYAT',
)

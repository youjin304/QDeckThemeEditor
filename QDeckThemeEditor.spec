# Build independently of the hardware application.
from pathlib import Path
root = Path(SPECPATH)
a = Analysis([str(root / 'qdeck_theme_editor.py')],
             datas=[(str(root / "data/languages"), "data/languages"), (str(root / 'data/desktop.json'), 'data')],
             excludes=['tkinter','numpy','matplotlib','PySide6.QtQml','PySide6.QtQuick'],
             optimize=1)
plugins = {'qwindows.dll', 'qjpeg.dll', 'qgif.dll', 'qico.dll'}
a.binaries = [item for item in a.binaries if 'pyside6/plugins/' not in item[0].replace(chr(92), '/').lower()
              or Path(item[0]).name.lower() in plugins]
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='QDeckThemeEditor',
          console=False, upx=False, icon=str(root / 'data/qdeck-shell.ico'))

#!/usr/bin/env python3
"""package.py - build the PicoMultiLoader app folder for emu16: emu16/ with the P4 firmware, app.ini
and the icon, zipped for the root of the SD card (PicoMultiLoader docs/apps.md).

    python tools/pml-app/package.py 0.1.0 [build-dir]

build-dir is the arduino-cli --build-path of the P4 build (default build-rel-p4); it must hold
emu16.ino.bin. Output: build-pml/emu16/ and build-pml/emu16-pml-v<version>.zip. emu16 is also the
emulator's data folder on the card, so the app shows up where its files already are.
No ROMs go in the zip: they are copyrighted.
"""
import os
import re
import shutil
import sys
import zipfile

FOLDER, SKETCH, BINARY, REPO = 'emu16', 'emu16', 'emu16-p4.bin', 'emu16'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    version = sys.argv[1].lstrip('v')
    here = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.dirname(os.path.dirname(here))
    build = os.path.join(repo, sys.argv[2] if len(sys.argv) > 2 else 'build-rel-p4')
    out = os.path.join(repo, 'build-pml')
    app = os.path.join(out, FOLDER)
    shutil.rmtree(app, ignore_errors=True)
    os.makedirs(app)
    shutil.copyfile(os.path.join(build, SKETCH + '.ino.bin'), os.path.join(app, BINARY))
    shutil.copyfile(os.path.join(here, 'icon.bmp'), os.path.join(app, 'icon.bmp'))
    with open(os.path.join(here, 'app.ini')) as f:
        ini = re.sub(r'(?m)^(version\s*=\s*).*$', lambda m: m.group(1) + version, f.read())
    with open(os.path.join(app, 'app.ini'), 'w', newline='\n') as f:
        f.write(ini)
    zpath = os.path.join(out, f'{REPO}-pml-v{version}.zip')
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for name in sorted(os.listdir(app)):
            z.write(os.path.join(app, name), f'{FOLDER}/{name}')
    print(zpath)


if __name__ == '__main__':
    main()

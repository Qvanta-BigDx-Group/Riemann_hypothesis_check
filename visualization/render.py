"""Render one figure per edition using a local Chromium executable."""
from pathlib import Path
import os, subprocess, sys, tempfile
os.chdir(Path(__file__).resolve().parent)
for i, name in enumerate(['original','readable','community','compact']):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([sys.argv[1], '--headless', '--no-first-run',
            '--disable-background-networking', '--user-data-dir='+profile,
            '--window-size=1200,1000', '--force-device-scale-factor=1',
            '--screenshot='+str(Path('../figures',name+'.png').resolve()),
            Path('Proof.html').resolve().as_uri()+'#'+str(i)],check=True)

"""Generate all current README views from one declaration graph and one camera preset per selection."""
from pathlib import Path
import subprocess,sys,tempfile
root=Path(__file__).resolve().parents[1]
for name in ['rh','arm','mathlib']:
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([sys.argv[1],'--headless','--no-first-run','--disable-background-networking',
            '--user-data-dir='+profile,'--window-size=1280,900','--force-device-scale-factor=1',
            '--screenshot='+str(root/'figures'/('declarations-55408-'+name+'.png')),
            (root/'visualization/Proof.html').as_uri()+'?focus='+name],check=True)

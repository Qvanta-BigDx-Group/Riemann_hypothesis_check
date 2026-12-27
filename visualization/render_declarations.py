"""Generate all current README views from one declaration graph and one camera preset per selection."""
from pathlib import Path
import shutil, subprocess, sys, tempfile

KNOWN_NAMES = (
    "chromium",
    "chromium-browser",
    "google-chrome",
    "google-chrome-stable",
    "chrome",
)
KNOWN_PATHS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
)

def chromium_executable():
    """Find an installed browser by name. Only the names and paths listed above are used."""
    if len(sys.argv) != 2 or sys.argv[1] not in KNOWN_NAMES:
        raise SystemExit("usage: python3 visualization/render_declarations.py chromium\nbrowser names: " + ", ".join(KNOWN_NAMES))
    wanted = sys.argv[1]
    candidates = [path for path in KNOWN_PATHS if Path(path).is_file()]
    candidates += [found for found in map(shutil.which, KNOWN_NAMES) if found]
    for candidate in candidates:
        if Path(candidate).name == wanted:
            return str(Path(candidate).resolve())
    if candidates:
        return str(Path(candidates[0]).resolve())
    raise SystemExit("Chromium executable not found: " + wanted)

root=Path(__file__).resolve().parents[1]
chrome = chromium_executable()
for name in ['rh','arm','mathlib']:
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([chrome,'--headless','--no-first-run','--disable-background-networking',
            '--user-data-dir='+profile,'--window-size=1280,900','--force-device-scale-factor=1',
            '--screenshot='+str(root/'figures'/('declarations-55408-'+name+'.png')),
            (root/'visualization/Proof.html').as_uri()+'?focus='+name],check=True)

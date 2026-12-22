"""Boot a 3DS build in a separate portable Azahar, take a screenshot, and collect its log.

usage: python -I notes/tools/azahar_test.py <file.3dsx|.cia> [--seconds N]
First run copies the installed Azahar program to C:/Users/ender/SPM_harness/azahar and gives it its own `user` folder
(portable mode), so the normal Azahar settings, saves and SD card in %APPDATA% are not used.
Never run azahar.exe with --help (it opens the GUI). Only the Azahar this script starts is closed.
"""
import runpy
import shutil
import subprocess
import sys
import time
from pathlib import Path

here = Path(__file__).resolve().parent
SOURCE = Path.home() / 'spm3ds/tools/azahar'
HOME = Path.home() / 'SPM_harness'
COPY = HOME / 'azahar'

if len(sys.argv) < 2:
    sys.exit(__doc__)
seconds = int(sys.argv[sys.argv.index('--seconds') + 1]) if '--seconds' in sys.argv else 20
app = Path(sys.argv[1]).resolve()
if not app.exists():
    sys.exit(f'FAILED: no file {app}')
if not (COPY / 'azahar.exe').exists():
    shutil.copytree(SOURCE, COPY, ignore=shutil.ignore_patterns('user', '*.iso', '*.wbfs', '*.rvz'))
(COPY / 'user').mkdir(exist_ok=True)
shot = runpy.run_path(str(here / 'dolphin_test.py'), run_name='lib')['screenshot']
out = HOME / 'runs' / (time.strftime('%Y%m%d-%H%M%S') + '-azahar-' + app.stem)
out.mkdir(parents=True)
log = COPY / 'user/log/azahar_log.txt'
runpy.run_path(str(here / 'emu_lock.py'))['acquire']('azahar_test ' + app.name)  # one emulator at a time, released at exit
proc = subprocess.Popen([str(COPY / 'azahar.exe'), str(app)], cwd=COPY, stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL)
try:
    time.sleep(seconds)
    alive = proc.poll() is None
    if alive:
        shot(proc.pid, out / 'screen.png')
finally:
    if proc.poll() is None:
        proc.terminate()  # our own child only
        proc.wait(timeout=30)
lines = log.read_text(encoding='utf-8', errors='replace').splitlines() if log.exists() else []
if lines:
    shutil.copy2(log, out / 'azahar_log.txt')
bad = [ln for ln in lines if '<Error>' in ln or '<Critical>' in ln]
print(f'{app.name}: {"ran " + str(seconds) + " s" if alive else "Azahar CLOSED early"}; log {len(lines)} lines, '
      f'{len(bad)} errors; portable folder used: {log.exists()}')
for ln in bad[:10]:
    print('  ' + ln[-180:])
print(f'files: {out}')

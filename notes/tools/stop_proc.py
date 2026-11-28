"""The only allowed way to stop a process: checks that it belongs to this run in spm-decomp first.

usage: python -I notes/tools/stop_proc.py --mark          record "now" as the start of this run
       python -I notes/tools/stop_proc.py PID [--dry-run]  stop PID (and its children) only if all checks pass
Checks (all must pass, else nothing is stopped):
- the process is python.exe, ninja.exe, objdiff-cli.exe or cat.exe (never a shell)
Only the coordinator uses this script; subagents never stop processes, not even through it.
- it, or a parent, has a command line that mentions SPM_N3DS_XL/spm-decomp (and never spm-decomp-ag)
- a parent is a Claude Code shell (command line contains .claude/shell-snapshots)
- it started after the run mark in notes/phase3-queue/run-started.txt
"""
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
mark = proj / 'notes/phase3-queue/run-started.txt'
NAMES = {'python.exe', 'ninja.exe', 'objdiff-cli.exe', 'cat.exe'}


def processes():
    ps = ("Get-CimInstance Win32_Process | ForEach-Object { [pscustomobject]@{ pid=$_.ProcessId; "
          "ppid=$_.ParentProcessId; name=$_.Name; cmd=$_.CommandLine; "
          "created=$(if ($_.CreationDate) { $_.CreationDate.ToUniversalTime().ToString('o') } else { '' }) } } "
          "| ConvertTo-Json -Compress")
    out = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', ps],
                         capture_output=True, text=True, errors='replace', timeout=120).stdout
    return {p['pid']: p for p in json.loads(out)}


args = sys.argv[1:]
if args == ['--mark']:
    mark.write_text(datetime.datetime.now(datetime.timezone.utc).isoformat() + '\n', encoding='utf-8')
    sys.exit(f'run mark set: {mark.read_text().strip()}')
if not args or not args[0].isdigit():
    sys.exit(__doc__)
pid, dry = int(args[0]), '--dry-run' in args
if not mark.exists():
    sys.exit('REFUSED: no run mark; run with --mark at the start of the run')
started = datetime.datetime.fromisoformat(mark.read_text().strip())
procs = processes()
p = procs.get(pid)
if p is None:
    sys.exit(f'{pid}: no such process (already gone)')
chain, q = [], p
while q and len(chain) < 12:
    chain.append(q)
    q = procs.get(q['ppid'])
cmds = ' '.join((c['cmd'] or '') for c in chain).replace('\\', '/')
problems = []
if p['name'].lower() not in NAMES:
    problems.append(f'name {p["name"]} not allowed')
if 'spm-decomp-ag' in cmds:
    problems.append('belongs to spm-decomp-ag')
if not re.search(r'SPM_N3DS_XL/spm-decomp(?!-ag)', cmds, re.I):
    problems.append('not started in spm-decomp')
if '.claude/shell-snapshots' not in cmds:
    problems.append('no Claude Code shell among its parents')
created = datetime.datetime.fromisoformat(p['created'].replace('Z', '+00:00')) if p['created'] else None
if created is None or created < started:
    problems.append(f'started {p["created"] or "?"}, before the run mark {started.isoformat()}')
desc = f'{pid} {p["name"]} started {p["created"]}: {(p["cmd"] or "")[:100]}'
if problems:
    sys.exit(f'REFUSED {desc}\n  ' + '; '.join(problems))
if dry:
    sys.exit(f'would stop {desc}')
r = subprocess.run(['taskkill', '/PID', str(pid), '/T', '/F'], capture_output=True, text=True, errors='replace')
print(f'stopped {desc}' if r.returncode == 0 else f'taskkill failed: {(r.stdout + r.stderr).strip()[:200]}')

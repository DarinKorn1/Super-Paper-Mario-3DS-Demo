"""Copy the extracted game files (orig/EU0, build/compilers, build/tools, build/binutils) from spm-decomp into a new worktree.

Disc images (*.iso, *.wbfs, *.rvz) are never copied (rule since 2026-12-21).
usage: python -I notes/tools/copy_orig.py <worktree folder name, e.g. spm-decomp-merge>
"""
import shutil, sys
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
SKIP = shutil.ignore_patterns('*.iso', '*.wbfs', '*.rvz')
if len(sys.argv) != 2:
    sys.exit(__doc__)
dst = proj / sys.argv[1]
if not dst.name.startswith('spm-decomp') or dst.name in ('spm-decomp', 'spm-decomp-ag') or not dst.is_dir():
    sys.exit('REFUSED: destination must be an existing worktree folder named spm-decomp-<x> (not spm-decomp or -ag)')
src = proj / 'spm-decomp'
for rel in ('orig/EU0', 'build/compilers', 'build/tools', 'build/binutils'):
    s, d = src / rel, dst / rel
    if s.exists() and not (d.exists() and any(x.name != '.gitkeep' for x in d.iterdir())):
        shutil.copytree(s, d, ignore=SKIP, dirs_exist_ok=True)
        print('copied', rel)
bad = [p for p in dst.rglob('*') if p.suffix.lower() in ('.iso', '.wbfs', '.rvz')] if (dst / 'orig').exists() else []
print('disc images in destination:', len(bad))

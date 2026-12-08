"""Does the m2c first draft reduce attempts? Compare the first 20 functions finished with it against earlier ones.

usage: python -I notes/tools/m2c_measure.py [--baseline]
--baseline (once, before phase 3 resumes) saves which functions were already finished without m2c.
Compared per size class, because attempts depend mostly on size.
"""
import json
import sys
from pathlib import Path

q = Path(__file__).resolve().parents[1] / 'phase3-queue'
data = json.loads((q / 'attempts.json').read_text(encoding='utf-8'))
done = {k: v for k, v in data.items() if v.get('result')}
base = q / 'm2c-baseline.json'
if '--baseline' in sys.argv:
    if base.exists():
        sys.exit('baseline already saved')
    base.write_text(json.dumps(sorted(done)) + '\n', encoding='utf-8')
old = set(json.loads(base.read_text(encoding='utf-8')))
new = sorted((v['result'].get('time', 0), k) for k, v in done.items() if k not in old)[:20]


def cls(size):
    return 'tiny' if size <= 64 else 'small' if size <= 128 else 'medium' if size <= 640 else 'large'


def line(recs):
    exact = sum(r['result']['pct'] == 100.0 for r in recs)
    return f'{len(recs):4} functions, {sum(r["builds"] for r in recs) / len(recs):.1f} builds, {exact / len(recs):.0%} exact'


print(f'{len(new)} of 20 measured with m2c')
for c in ('tiny', 'small', 'medium', 'large'):
    before = [done[k] for k in old if k in done and cls(done[k]['size']) == c]
    after = [done[k] for _, k in new if cls(done[k]['size']) == c]
    if before:
        print(f'{c:6} before: {line(before)}' + (f' | with m2c: {line(after)}' if after else ''))

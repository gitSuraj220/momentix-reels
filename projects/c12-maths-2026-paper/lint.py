"""Resolve every cue of every spec against the aligned words; flag missing cues and steps out of order per page."""
import json, re, subprocess, sys, os
specs = json.loads(subprocess.run(['node', '-e', "eval(require('fs').readFileSync('specs.js','utf8')+';process.stdout.write(JSON.stringify(SPECS))')"], capture_output=True, text=True).stdout)
def cue(c, W):
    if isinstance(c, (int, float)): return c
    m = re.match(r'^([^:+\-]+)(?::(\d+))?([+-][\d.]+)?$', c); w, n, off = m[1].lower(), int(m[2] or 1), float(m[3] or 0); k = 0
    for x in W:
        if x['w'] == w:
            k += 1
            if k == n: return x['s'] + off
    return None
only = sys.argv[1:]
for q, S in specs.items():
    if only and q not in only: continue
    if not os.path.exists(f'scenes/{q}.json'): continue
    D = json.load(open(f'scenes/{q}.json')); W = D['words']; bad = []
    pages = [cue(c, W) for c in S.get('pages', [])]
    last = {}
    for s in S.get('steps', []):
        t = cue(s['at'], W); p = s.get('pg', 0)
        if t is None: bad.append(f"MISS step {s['at']}"); continue
        if pages and p > 0 and t < pages[p - 1] - .05: bad.append(f"step '{s['at']}'@{t:.1f} before page{p} start {pages[p-1]:.1f}")
        if pages and p < len(pages) and t > pages[p]: bad.append(f"step '{s['at']}'@{t:.1f} after page{p} end")
        if p in last and t < last[p] - .05: bad.append(f"order: '{s['at']}'@{t:.1f} < prev {last[p]:.1f}")
        last[p] = t
        if t < (2.75 if not S.get('hero') else 5.5) and p == 0: bad.append(f"early '{s['at']}'@{t:.1f} (under paper)")
        if s.get('markAt') and cue(s['markAt'], W) is None: bad.append(f"MISS markAt {s['markAt']}")
    for k in ('notes',):
        for n in S.get(k, []):
            t = cue(n['at'], W); p = n.get('pg', 0)
            if t is None: bad.append(f"MISS note {n['at']}")
            elif pages and n.get('pg') is not None and p > 0 and t < pages[p - 1]: bad.append(f"note '{n['at']}' before its page")
            elif pages and n.get('pg') is not None and p < len(pages) and t > pages[p]: bad.append(f"note '{n['at']}' after its page")
    for k in ('ans', 'pack'):
        for a in ([S[k]] if isinstance(S.get(k), dict) else S.get(k, []) or []):
            if cue(a['at'], W) is None: bad.append(f"MISS {k} {a['at']}")
    for v in S.get('verdicts', []):
        if cue(v['at'], W) is None: bad.append(f"MISS verdict {v['at']}")
    if S.get('opts'):
        ok = cue(S.get('okAt', 'option'), W)
        if ok is None: bad.append('MISS okAt')
    figs = S.get('fig'); figs = [figs] if isinstance(figs, dict) else (figs or [])
    for f in figs:
        for a in re.findall(r'data-at="([^"]+)"', f['svg']) + [f.get('at', 0)]:
            if cue(a, W) is None: bad.append(f'MISS fig {a}')
    print(q, f"end {D['end']}", 'OK' if not bad else bad)

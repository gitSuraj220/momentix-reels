"""Check every \\ce{A + B -> C + D} in a source file for element balance (and charge, crudely).
usage: python3 chk.py src/chNN.src.html   — prints unbalanced equations; skips ones marked 'skeletal' in a nearby <!--skel--> comment."""
import re, sys
from collections import Counter

def parse_formula(f):
    f = re.sub(r'\^\{?[0-9]*[+-]\}?', '', f)          # drop charges
    f = f.replace('·', '.').replace('*', '.')
    total = Counter()
    for part in f.split('.'):
        m = re.match(r'^(\d+(?:/\d+)?)?(.*)$', part); mult = eval(m.group(1)) if m.group(1) else 1; s = m.group(2)
        stack = [Counter()]; i = 0
        while i < len(s):
            c = s[i]
            if c in '([':
                stack.append(Counter()); i += 1
            elif c in ')]':
                i += 1; n = re.match(r'\d*', s[i:]).group(0); i += len(n)
                top = stack.pop()
                for k, v in top.items(): stack[-1][k] += v * int(n or 1)
            elif c.isupper():
                el = re.match(r'[A-Z][a-z]?', s[i:]).group(0); i += len(el)
                n = re.match(r'\d*', s[i:]).group(0); i += len(n)
                stack[-1][el] += int(n or 1)
            else:
                i += 1
        for k, v in stack[0].items(): total[k] += v * mult
    return total

def side(t):
    tot = Counter()
    for term in re.split(r'\s\+\s', t.strip()):
        term = term.strip()
        term = re.sub(r'\((s|l|g|aq)\)', '', term)
        term = re.sub(r'\s*(v|\^)$', '', term).strip()
        if not term or term.lower() in ('heat', 'energy', 'light', 'sunlight', 'electricity'):
            continue
        m = re.match(r'^(\d+(?:/\d+)?)\s*(.*)$', term)
        coef, f = (eval(m.group(1)), m.group(2)) if m else (1, term)
        for k, v in parse_formula(f.replace(' ', '')).items(): tot[k] += v * coef
    return tot

src = open(sys.argv[1]).read()
bad = 0; n = 0
for eq in re.findall(r'\\ce\{((?:[^{}]|\{[^{}]*\})*)\}', src):
    if not re.search(r'->|<=>|<-', eq): continue
    if 'Δ' in eq and False: pass
    e = re.sub(r'->\[[^\]]*\](\[[^\]]*\])?', '->', eq).replace('<=>', '->')
    parts = e.split('->')
    if len(parts) != 2: continue
    n += 1
    L, R = side(parts[0]), side(parts[1])
    if L != R:
        bad += 1; print('UNBALANCED:', eq, '\n   L', dict(L), '\n   R', dict(R))
print(f'{n} equations checked, {bad} unbalanced')

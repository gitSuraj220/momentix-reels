import json
W = json.load(open('words.json'))
def at(w, n=1):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['s']
    raise KeyError((w, n))
names = dict(class12='class', paintees='paintees', marks='marks', calculus='calculus',
  integration='integration', paanch='paanch', repeat='repeat',
  q1='pehla', subst='substitution', andar='andar', deriv='derivative', bahar='bahar', trakh=('t', 1),
  q2='doosra', partial='partial', neeche=('neeche', 1), tod='tod', A=('a', 1), B='b',
  q3='teesra', parts='parts', ilate='ilate', epow=('e', 1), fdash='dash', seedha=('seedha', 1), into='into',
  q4='chautha', quad='quadratic', complete='complete', square='square', formula='formula',
  q5='paanchwa', favourite='favourite', definite='definite', fax=('minus', 1), jodo='jodo', aadha='aadha',
  cta=('maths', 2), nau='nau', paanchon='paanchon', solved='solved', practice='practice', pdf='pdf', comment='comment', maths3=('maths', 3), link='link', dm='dm')
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in names.items()}
T['end'] = round(W[-1]['e'] + 1.0, 2)
D = {'assi': '80', 'paintees': '35', 'paanch': '5', 'nau': '9', 'dm': 'DM', 'pdf': 'PDF', 'ilate': 'ILATE', 'upon': '/', 'one': '1', 'two': '2', 'dash': "′"}
for i, w in enumerate(W):
    p = W[i - 1]['w'] if i else ''
    d = D.get(w['w'], w['w'])
    if w['w'] in ('a', 'b') and W[i + 1]['w'] == 'upon': d = w['w'].upper()
    if w['w'] == 'plus' and p in ('x', 'f') and W[i + 1]['w'] in ('one', 'two', 'f'): d = '+'
    if w['w'] == 'f': d = 'f'
    if w['w'] == 'maths' and p == 'karo': d = '"MATHS"'
    w['d'] = d
# 'e to the power x' -> eˣ ; 'f of x' -> f(x); 'f of a minus x' -> f(a−x)
out, i = [], 0
while i < len(W):
    ws = [x['w'] for x in W[i:i + 6]]
    if ws[:9] == ['a', 'upon', 'x', 'plus', 'one', 'plus', 'b', 'upon', 'x'] or ws[:6] == ['a', 'upon', 'x', 'plus', 'one', 'plus']:
        j = i + 11; out.append(dict(W[i], d='A/(x+1) + B/(x+2)', e=W[j - 1]['e'], m=1)); i = j; continue
    if ws[:4] == ['e', 'to', 'the', 'power'] and len(ws) > 4: out.append(dict(W[i], d='eˣ', e=W[i + 4]['e'], m=1)); i += 5; continue
    if ws[:5] == ['f', 'of', 'a', 'minus', 'x']: out.append(dict(W[i], d='f(a−x)', e=W[i + 4]['e'], m=1)); i += 5; continue
    if ws[:3] == ['f', 'of', 'x']: out.append(dict(W[i], d='f(x)', e=W[i + 2]['e'], m=1)); i += 3; continue
    if ws[:3] == ['f', '+', 'f'] or ws[:4] == ['f', 'plus', 'f', 'dash']: out.append(dict(W[i], d="(f + f′)", e=W[i + 3]['e'], m=1)); i += 4; continue
    if ws[:2] == ['into', 'f']: out.append(dict(W[i], d='· f', e=W[i + 1]['e'], m=1)); i += 2; continue
    out.append(W[i]); i += 1
WD = out
caps, cur = [], []
BB = {'a', 'pehla', 'doosra', 'teesra', 'chautha', 'paanchwa', 'aur', 'toh', 'phir', 'comment', 'link', 'maths', 'complete'}
BA = {'hain', 'do', 'substitution', 'fractions', 'parts', 'rakho', 'ho', 'karo', 'lagao', 'property', 'badlo', 'jodo', 'aadha', 'hai', 'chahiye', 'jayega', 'calculus'}
for i, w in enumerate(WD):
    cur.append(w)
    nxt = WD[i + 1] if i + 1 < len(WD) else None
    brk = nxt is None or w['w'] in BA or nxt['w'] in BB
    if len(cur) >= 4 or brk or nxt['s'] - w['e'] > .25:
        caps.append([cur[0]['s'], (nxt['s'] if nxt else T['end']), ' '.join((x['d'] if x.get('m') or x['w'] == 't' else x['d'].upper()) for x in cur if x['d'])]); cur = []
m = []
for c in caps:
    if len(c[2].split()) == 1 and m and c[2] not in ('PEHLA', 'DOOSRA', 'TEESRA', 'CHAUTHA', 'PAANCHWA', '"MATHS"'):
        m[-1][1] = c[1]; m[-1][2] += ' ' + c[2]
    else: m.append(c)
caps = m
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T); print(len(caps)); print([c[2] for c in caps])

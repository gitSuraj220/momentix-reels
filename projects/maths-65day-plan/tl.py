import json, re
W = json.load(open('words.json')); S = {s['id']: s for s in json.load(open('vo/segs.json'))}
def at(seg, w, n=1):
    a, b = S[seg]['s'] - .3, S[seg]['e'] + .3; c = 0
    for x in W:
        if a <= x['s'] <= b and x['w'] == w:
            c += 1
            if c == n: return round(x['s'], 3)
    raise KeyError((seg, w, n))
C = dict(
 s1=dict(satrah='satrah', paper='paper', approx='approx', saath='saath', bache='bache', itna='itna', strategy='strategy', full='full', follow='follow', eighty='eighty', surprise='surprise', skip='skip'),
 s2=dict(maths='maths', algebra='algebra', geometry='geometry', trig='trigonometry', stats='statistics', mens='mensuration', number='number', coord='coordinate', matlab='matlab', inhi='inhi', saint='saintaalees', aadhe='aadhe', pattern='pattern', adtees='adtees', one=('bees', 1), two=('paanch', 2), three=('chhe', 3), five=('chaar', 1), case=('case', 1), isliye='isliye', likhne='likhne'),
 s3=dict(phase='phase', real='real', poly='polynomials', linear='linear', quad='quadratic', ap='ap', alg='algebra', tri='triangles', circ=('circles', 1), geo='geometry', trig='trigonometry', heights='heights', coord='coordinate', areas='areas', surface='surface', stats='statistics', prob='probability', rule='rule', roz='roz', ncert='ncert', exercise='exercise', board='board', formulas='formulas', cheat='cheat'),
 s4=dict(phase='phase', practice='practice', har='har', sample='sample', teen='teen', timer='timer', marks=('marks', 1), galtiyon='galtiyon', notebook='notebook', apne='apne', yahi='yahi', asli='asli'),
 s5=dict(phase='phase', sirf='sirf', pehla='pehla', subah='subah', bina='bina', doosra='doosra', weak='weak', teesre='teesre', total='total', pro='pro', case='case', baarah='baarah', easy='easy'),
 s6=dict(last='last', naya='naya', formula=('formula', 1), mistake='mistake', aakhri='aakhri', halke='halke', solah='solah', neend='neend', thaka='thaka'),
 s7=dict(surprise='surprise', painsath='painsath', free='free', pdf='pdf', link=('link', 1), agar='agar', important='important', practice='practice', classw='class', rs1=('ninyanve', 1), science='science', rs2=('ninyanve', 2), dono='dono'))
T = {}
for seg, d in C.items():
    T[seg] = S[seg]['s']; T[seg + 'e'] = S[seg]['e']
    for k, v in d.items(): T[f'{seg}_{k}'] = at(seg, *v) if isinstance(v, tuple) else at(seg, v)
T['end'] = round(W[-1]['e'] + 1.2, 2)
# ---- captions ----
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17, 'eighteen': 18, 'nineteen': 19, 'twenty': 20, 'sixty': 60}
HI = {'satrah': '17', 'assi': '80', 'bees': '20', 'pandrah': '15', 'baarah': '12', 'gyarah': '11', 'das': '10', 'chhe': '6', 'saintaalees': '47', 'adtees': '38', 'paanch': '5', 'teen': '3', 'chaar': '4', 'nau': '9', 'pachchees': '25', 'do': '2', 'solah': '16', 'painsath': '65', 'saath': '60'}
toks = [dict(x) for x in W]
i = 0; out = []
while i < len(toks):
    w = toks[i]['w']; nxt = [t['w'] for t in toks[i + 1:i + 5]]
    if w == 'do' and nxt[:2] == ['hazaar', 'sattaees']: out.append(dict(toks[i], d='2027', e=toks[i + 2]['e'])); i += 3; continue
    if w == 'eighty' and nxt[:3] == ['out', 'of', 'eighty']: out.append(dict(toks[i], d='80/80', e=toks[i + 3]['e'])); i += 4; continue
    if w == 'saat' and nxt[:2] == ['se', 'aath']: out.append(dict(toks[i], d='7–8', e=toks[i + 2]['e'])); i += 3; continue
    if w in NUM and NUM[w] >= 20 and nxt and nxt[0] in NUM and NUM[nxt[0]] < 10: out.append(dict(toks[i], d=str(NUM[w] + NUM[nxt[0]]), e=toks[i + 1]['e'])); i += 2; continue
    if w in ('one', 'two', 'three', 'four') and i and toks[i - 1]['w'] == 'phase': out.append(dict(toks[i], d=str(NUM[w]))); i += 1; continue
    p = toks[i - 1]['w'] if i else ''
    if w in NUM and p in ('day', 'aur') and (p == 'day' or (i > 1 and toks[i - 2]['w'] in NUM)): out.append(dict(toks[i], d=str(NUM[w]))); i += 1; continue
    if w == 'ninyanve': out.append(dict(toks[i], d='₹99', e=toks[i + 1]['e'] if nxt and nxt[0] == 'rupaye' else toks[i]['e'])); i += 2 if nxt and nxt[0] == 'rupaye' else 1; continue
    d = HI.get(w, w)
    if w == 'do' and nxt and nxt[0] in ('se', 'baar', 'minute'): d = '2'
    if w == 'do' and p == 'badal': d = 'do'
    if w == 'saath' and p == 'ke': d = 'saath'
    if w == 'ap': d = 'AP'
    if w == 'ncert': d = 'NCERT'
    if w == 'pdf': d = 'PDF'
    if w == 'teen' and nxt and nxt[0] == 'mein': d = 'teen'
    out.append(dict(toks[i], d=d)); i += 1
caps, cur = [], []
for j, w in enumerate(out):
    cur.append(w); n = out[j + 1] if j + 1 < len(out) else None
    gap = (n['s'] - w['e']) if n else 9
    if len(cur) >= 5 or gap > .22 or n is None:
        caps.append([cur[0]['s'], n['s'] if n and gap < .6 else w['e'] + .25, ' '.join(x['d'] for x in cur)]); cur = []
m = []
for c in caps:
    if m and len(c[2].split()) == 1 and c[0] - m[-1][1] < .3: m[-1][1] = c[1]; m[-1][2] += ' ' + c[2]
    else: m.append(c)
caps = m
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False)
print(len(caps)); print([c[2] for c in caps[:40]])

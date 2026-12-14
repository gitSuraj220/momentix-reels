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
 s1=dict(maths='maths', hard='hard', kyun='kyun', galat='galat', saat='saat', fast='fast', hack='hack', pen='pen', darr='darr', end='end', maths3=('maths', 3), tu='tu'),
 s2=dict(nafrat='nafrat', atak='atak', ghanta='ghanta', formula='formula', gayab='gayab', subject='subject', skill='skill', gym='gym', practice='practice', train='train', hara='hara'),
 s3=dict(galti='galti', paanch='paanch', overload='overload', rule='rule', ek4=('ek', 4), tees='tees', paint='paintaalees', tees2=('tees', 2)),
 s4=dict(science='science', mehnat='mehnat', notes='notes', solve='solve', atak='atak', formula='formula', ek='ek', teen='teen', saat='saat', active='active', mahino='mahino'),
 s5=dict(question='question', chhalaang='chhalaang', st1=('step', 1), st2=('step', 2), st3=('step', 3), st4=('step', 4), seedha='seedha', thak='thak'),
 s6=dict(mann='mann', normal='normal', sirf2=('sirf', 2), timer='timer', das3=('das', 3), garam='garam', cont='continue', procr='procrastination', khatam='khatam'),
 s7=dict(sirf='sirf', ghanta='ghanta', bees='bees', tees='tees', das='das', roz3=('roz', 3), syllabus='syllabus', record='record'),
 s8=dict(freeze='freeze', pressure='pressure', hafte='hafte', timer='timer', paper='paper', likho='likho', jab='jab', panic='panic', chill='chill'),
 s9=dict(main='main', band='band', bolo='bolo', galti='galti', proof='proof', weak2=('weak', 2), sahi='sahi', tareeka='tareeka'),
 s10=dict(plan='plan', shuru='shuru', future='future', thank='thank'))
T = {}
for seg, d in C.items():
    T[seg] = S[seg]['s']; T[seg + 'e'] = S[seg]['e']
    for k, v in d.items(): T[f'{seg}_{k}'] = at(seg, *v) if isinstance(v, tuple) else at(seg, v)
T['end'] = round(W[-1]['e'] + 1.2, 2)
# ---- captions ----
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17, 'eighteen': 18, 'nineteen': 19, 'twenty': 20, 'sixty': 60}
HI = {'tees': '30', 'paintaalees': '45', 'saat': '7', 'satrah': '17', 'assi': '80', 'bees': '20', 'pandrah': '15', 'baarah': '12', 'gyarah': '11', 'das': '10', 'chhe': '6', 'saintaalees': '47', 'adtees': '38', 'paanch': '5', 'teen': '3', 'chaar': '4', 'nau': '9', 'pachchees': '25', 'do': '2', 'solah': '16', 'painsath': '65', 'saath': '60'}
toks = [dict(x) for x in W]
i = 0; out = []
while i < len(toks):
    w = toks[i]['w']; nxt = [t['w'] for t in toks[i + 1:i + 5]]
    if w == 'do' and nxt[:2] == ['hazaar', 'sattaees']: out.append(dict(toks[i], d='2027', e=toks[i + 2]['e'])); i += 3; continue
    if w == 'eighty' and nxt[:3] == ['out', 'of', 'eighty']: out.append(dict(toks[i], d='80/80', e=toks[i + 3]['e'])); i += 4; continue
    if w == 'saat' and nxt[:2] == ['se', 'aath']: out.append(dict(toks[i], d='7–8', e=toks[i + 2]['e'])); i += 3; continue
    if w in NUM and NUM[w] >= 20 and nxt and nxt[0] in NUM and NUM[nxt[0]] < 10: out.append(dict(toks[i], d=str(NUM[w] + NUM[nxt[0]]), e=toks[i + 1]['e'])); i += 2; continue
    if w in ('one', 'two', 'three', 'four', 'five', 'six', 'seven') and i and toks[i - 1]['w'] in ('number', 'step'): out.append(dict(toks[i], d=str(NUM[w]))); i += 1; continue
    p = toks[i - 1]['w'] if i else ''
    if w == 'number' and nxt and nxt[0] in NUM: out.append(dict(toks[i], d='#' + str(NUM[nxt[0]]), e=toks[i + 1]['e'])); i += 2; continue
    if w == 'paanch' and nxt and nxt[0] == 'paanch': out.append(dict(toks[i], d='5-5', e=toks[i + 1]['e'])); i += 2; continue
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

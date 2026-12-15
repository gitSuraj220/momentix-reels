import json
W = json.load(open('words.json'))
def at(w, n=1):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['s']
    raise KeyError((w, n))
names = dict(
  # Anika (message typed in phone)
  sir='sir', fail='fail', jee1=('jee', 1), perform='perform', kya='kya', karun='karun',
  # Suraj
  ye='ye', bheja='bheja', sirf='sirf', roz='roz', kharab='kharab', chhod='chhod', sabko='sabko', marks=('marks', 1),
  sach='sach', time='time', critical='critical', abhi='abhi', decision='decision', result='result',
  isliye='isliye', physics='physics', chemistry='chemistry', maths=('maths', 2), pack='pack',
  poora='poora', syllabus='syllabus', chapter='chapter', solutions='solutions', pichhle='pichhle', papers=('papers', 1),
  cbse='cbse', sample='sample', solved='solved', har='har', marking='marking',
  saath='saath', important='important', derivations='derivations', figures='figures', formula='formula',
  quick='quick', revision='revision', taaki='taaki', mahine='mahine', top='top',
  matlab='matlab', dec16=('sixteen', 1), december='december', jan16=('sixteen', 2), january='january',
  band='band', ready='ready', comment='comment', pcm='pcm', link='link', dm='dm')
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in names.items()}
T['s1'] = 8.958; T['s2'] = 39.409
T['end'] = round(W[-1]['e'] + 1.6, 2)
for k in ('fail', 'kya', 'karun', 'perform', 'jee1'): T[k + '_e'] = [x for x in W if x['s'] == T[k]][0]['e']
D = {'twelfth': '12th', 'twelve': '12', 'sixteen': '16', 'jee': 'JEE', 'cbse': 'CBSE', 'pcm': '"PCM"', 'dm': 'DM'}
for w in W: w['d'] = D.get(w['w'], w['w'])
# message text (Anika) for the phone bubble, word by word
MSG = [[w['s'], w['d']] for w in W if w['s'] < T['s1']]
# captions only for Suraj
WD = [w for w in W if w['s'] >= T['s1'] - .05]
caps, cur = [], []
BB = {'aur', 'toh', 'kisi', 'abhi', 'isliye', 'poora', 'pichhle', 'saath', 'taaki', 'matlab', 'comment', 'har', 'quick', 'roz', 'wahi'}
BA = {'bheja', 'hai', 'hain', 'gaya', 'diya', 'chahiye', 'karega', 'banaya', 'solutions', 'solved', 'se', 'liye', 'jaye', 'kiya', 'ready', 'pcm', 'jayega', 'critical', 'derivations', 'figures'}
for i, w in enumerate(WD):
    cur.append(w)
    nxt = WD[i + 1] if i + 1 < len(WD) else None
    brk = nxt is None or w['w'] in BA or nxt['w'] in BB
    if len(cur) >= 4 or brk or nxt['s'] - w['e'] > .25:
        caps.append([cur[0]['s'], (nxt['s'] if nxt else T['end']), ' '.join(x['d'].upper() if not x['d'].startswith('"') else x['d'] for x in cur)]); cur = []
m, carry = [], None
for c in caps:
    if carry: c = [carry[0], c[1], carry[2] + ' ' + c[2]]; carry = None
    if len(c[2].split()) == 1 and c[2] in ('AUR', 'TOH'): carry = c; continue
    if len(c[2].split()) == 1 and m and len(m[-1][2].split()) < 4 and c[2] not in ('"PCM"', 'SOLUTIONS', 'PAPERS'):
        m[-1][1] = c[1]; m[-1][2] += ' ' + c[2]
    else: m.append(c)
caps = m
# highlight words (yellow)
HL = {'MESSAGE', 'ROZ', 'PRE', 'BOARD', 'JEE', 'MATHS', 'MARKS', 'CRITICAL', 'DECISION', 'RESULT', 'PHYSICS', 'CHEMISTRY',
      'PACK', 'SYLLABUS', 'SOLUTIONS', 'PAPERS', 'CBSE', 'SAMPLE', 'SOLVED', 'MARKING', 'SCHEME', 'DERIVATIONS', 'FIGURES',
      'FORMULA', 'SHEET', 'REVISION', 'MAHINE', 'TOP', 'NOTCH', '16', 'DECEMBER', 'JANUARY', 'BAND', 'READY', '"PCM"', 'DM', 'LINK', 'EXAM'}
json.dump({'T': T, 'caps': caps, 'msg': MSG, 'hl': sorted(HL)}, open('timeline.json', 'w'), ensure_ascii=False)
print(T); print(len(caps)); [print(round(c[0], 2), round(c[1], 2), c[2]) for c in caps]

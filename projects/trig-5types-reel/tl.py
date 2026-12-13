import json
W = json.load(open('words.json'))
def at(w, n=1):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['s']
    raise KeyError((w, n))
names = dict(dasvi='dasvi', trig='trigonometry', baarah='baarah', paanch='paanch', sawaal='sawaal', zaroor='zaroor',
  q1='pehla', ratio='ratio', sinA=('sin', 1), triangle='triangle', pyth='pythagoras', hogaya='gaya',
  q2='doosra', standard='standard', evaluate='evaluate', zero='zero', tees='tees', paint='paintalees', saath='saath', nabbe='nabbe', table='table', minute='minute',
  q3='teesra', root='root', tan3=('tan', 1), square='square',
  q4='chautha', identity='identity', trick='trick', sin4=('sin', 3), badal='badal',
  q5='paanchva', tower='tower', elevation='elevation', tan5=('tan', 2), height='height', distance='distance',
  cta='paanchon', pure2=('pure', 2), imp='imp', solution='solution', crash='crash', sirf='sirf', ninyanve='ninyanve', comment='comment', dus='dus', link='link', dm='dm')
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in names.items()}
T['end'] = round(W[-1]['e'] + 1.0, 2)
D = {'dasvi': '10th', 'baarah': '12', 'paanch': '5', 'zero': '0°', 'tees': '30°', 'paintalees': '45°', 'saath': '60°', 'nabbe': '90°', 'ninyanve': '₹99', 'rupaye': '', 'dus': '"10"', 'theta': 'θ', 'dm': 'DM', 'pdf': 'PDF'}
for i, w in enumerate(W):
    p = W[i - 1]['w'] if i else ''; n = W[i + 1]['w'] if i + 1 < len(W) else ''
    d = D.get(w['w'], w['w'])
    if w['w'] == 'a' and p == 'sin': d = 'A'
    if w['w'] == 'teen' and p == 'a': d = '= 3'
    if w['w'] == 'by' and p == 'teen': d = '/'
    if w['w'] == 'teen' and p == 'root': d = '√3'
    if w['w'] == 'root': d = '='
    if w['w'] == 'ek' and p == 'cot': d = '= 1'
    if w['w'] == 'barabar': d = '='
    if w['w'] == 'by' and p == 'height': d = '/'
    if w['w'] == 'chaar' and p == 'by': d = '4'
    w['d'] = d
# word captions: 2-3 word chunks, break at segment boundaries / long pauses
caps, cur = [], []
for i, w in enumerate(W):
    cur.append(w)
    nxt = W[i + 1] if i + 1 < len(W) else None
    BB = {'pehla', 'doosra', 'teesra', 'chautha', 'paanchva', 'triangle', 'bas', 'trick', 'comment', 'link', 'sirf', 'ye', 'toh', 'zero'}
    BA = {'chaar', 'gaya', 'evaluate', 'kaam', 'karo', 'karna', 'elevation', 'distance', 'rupaye', 'dus', 'nikalo', 'jaana', 'chahiye', 'nabbe', 'solution', 'hain'}
    brk = nxt is None or w['w'] in BA or (nxt['w'] in BB) or (w['w'] == 'ek' and W[i - 1]['w'] == 'cot') or (w['w'] == 'do' and W[i - 1]['w'] == 'badal')
    if len(cur) >= 4 or brk or nxt['s'] - w['e'] > .25:
        caps.append([cur[0]['s'], (nxt['s'] if nxt else T['end']), ' '.join(x['d'] for x in cur if x['d']).upper()]); cur = []
m = []
for c in caps:
    one = len(c[2].split()) == 1 or c[2] in ('= 1', '/ DISTANCE')
    if one and c[2] != '"10"' and m and c[2] not in ('PEHLA', 'CHAUTHA', 'PAANCHVA', 'TOH'):
        m[-1][1] = c[1]; m[-1][2] += ' ' + c[2]
    else: m.append(c)
m2 = []
for c in m:
    if m2 and m2[-1][2] in ('CHAUTHA', 'TOH'): m2[-1][1] = c[1]; m2[-1][2] += ' ' + c[2]
    else: m2.append(c)
caps = m2
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T); print(len(caps))

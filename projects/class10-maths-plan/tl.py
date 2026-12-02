"""words.json (forced-aligned) + vo_text.txt -> timeline.json (T anchors, display words, caption chunks)"""
import re, json
W = json.load(open('words.json')); RAW = open('vo_text.txt').read().split()
toks = [t for t in RAW if re.sub(r"[^A-Za-z0-9']", '', t)]
assert len(toks) == len(W), (len(toks), len(W))
HOT = {'80', '76', '17', 'February', 'Algebra', 'Geometry', 'Trigonometry', '20', '15', '12', '32', '25', '23', 'December', 'January', 'Mensuration', 'MATHS', 'DM', 'game', 'over', '1', 'galti', 'formula', 'sheet'}
F_END = W[[w['w'] for w in W].index('paper')]['s'] - 0.05
words = []
for t, w in zip(toks, W):
    d = re.sub(r'[^\w\'!?]', '', t) if not t.endswith(',') else re.sub(r'[^\w\']', '', t)
    words.append({'w': d.rstrip(','), 's': w['s'], 'e': w['e'], 'hot': re.sub(r'\W', '', d) in HOT, 'f': w['s'] < F_END})
chunks, cur = [], []
for i, t in enumerate(toks):
    cur.append(i)
    if t[-1] in '.,?:!' or len(cur) >= 4 or (i + 1 < len(toks) and words[i + 1]['f'] != words[i]['f']): chunks.append(cur); cur = []
if cur: chunks.append(cur)
caps = [{'i': c, 's': words[c[0]]['s']} for c in chunks]
def a(word, n=1, after=0):
    k = 0
    for w in W:
        if w['s'] >= after and w['w'] == word:
            k += 1
            if k == n: return w['s']
    raise SystemExit(word)
T = dict(n80=a('80'), galti=a('galti'), paper=a('paper'), n17=a('17'), n76=a('76'), agar2=a('agar', 2), game=a('game'), kyunki=a('kyunki'),
  alg=a('algebra'), geo=a('geometry'), trig=a('trigonometry'), plan=a('plan'), dec=a('december'), n32=a('32'), jan=a('january'), n25=a('25'),
  phir=a('phir'), real=a('real'), n23=a('23'), last=a('last'), sample=a('sample'), full=a('full'), roz=a('roz'), sabse2=a('sabse', 2),
  nahi=a('nahi'), comment=a('comment'), dm=a('dm'), fend=F_END)
T['end'] = 36.94
json.dump({'T': T, 'words': words, 'caps': caps}, open('timeline.json', 'w')); print(T)

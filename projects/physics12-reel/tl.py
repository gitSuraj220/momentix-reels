import json, re
W = json.load(open('words.json')); toks = []
for t in open('vo_text.txt').read().split():
    parts = re.sub(r"[^A-Za-z0-9' ]", ' ', t).split()
    if not parts: continue
    toks.append(t); toks += [''] * (len(parts) - 1)
assert len(toks) == len(W), (len(toks), len(W))
def at(w, n=1, e=False):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['e'] if e else x['s']
    raise KeyError((w, n))
T = dict(yaar=at('yaar'), solah=at('solah'), feb=at('february'), padha=at('padha'), samajh=at('samajh'), ruk=at('ruk'), ncert=at('ncert'), chapter=at('chapter'),
  game=at('game'), over=at('over'), kyunki=at('kyunki'), optics=at('optics'), atharah=at('atharah'), magnet=at('magnetism'), satrah=at('satrah'),
  electro=at('electrostatics'), solah2=at('solah', 2), modern=at('modern'), semi=at('semiconductors'), unnees=at('unnees'), easy=at('easy'),
  matlab=at('matlab'), optics2=at('optics', 2), deriv1=at('derivations'), wahi=at('wahi'), haan=at('haan'), bade=at('bade'), phir=at('phir'), easy2=at('easy', 2),
  abhi=at('abhi', 2), bigda=at('bigda'), deriv2=at('derivations', 2), qns=at('questions'), revision=at('revision'), boards=at('boards'), pdf=at('pdf'), follow=at('follow'), saare=at('saare'), chaudah=at('chaudah'),
  pachaas=at('pachaas'), deriv3=at('derivations', 3), har=at('har'), step=at('step'), marks3=at('marks', 3), ek2=at('ek', 2), practice=at('practice'), answers=at('answers'),
  board=at('board', 2), marking=at('marking'), style=at('style'), ye2=at('ye', 2), kahan=at('kahan'), milega=at('milega'), bas=at('bas'), ninyanve=at('ninyanve'),
  comment=at('comment'), pdf2=at('pdf', 2), link=at('link'), dm=at('dm'), dmend=at('mein', at_count := sum(1 for x in W if x['w'] == 'mein'), e=True))
T['end'] = round(W[-1]['e'] + 1.5, 2)
NUM = {'solah': '16', 'atharah': '18', 'satrah': '17', 'unnees': '19', 'chaudah': '14', 'pachaas': '50', 'ninyanve': '₹99', 'twelfth': '12th'}
caps = []; cur = []
def flush():
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(c[2] for c in cur)]); cur.clear()
for w, tk in zip(W, toks):
    if not tk: continue
    core = re.sub(r'[^A-Za-z]', '', tk); disp = tk.replace(core, NUM[core.lower()]) if core.lower() in NUM else tk
    cur.append([w['s'], w['e'], disp])
    if len(cur) >= 4 or re.search(r'[.?!:,]$', tk): flush()
flush()
for c in caps:
    c[2] = c[2].replace('ek sau saath', '160').replace('chapter ek', 'chapter 1').replace('₹99 rupaye', '₹99')
caps = [c for c in caps if c[2].strip()]
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T); print([c[2] for c in caps])

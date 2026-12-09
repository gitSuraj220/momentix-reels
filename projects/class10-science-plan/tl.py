import json, re
W = json.load(open('words.json')); toks = []
for t in open('vo_text.txt').read().split():
    parts = re.sub(r"[^A-Za-z0-9' ]", ' ', t).split()
    if not parts: continue
    toks.append(t); toks += [''] * (len(parts) - 1)
assert len(toks) == len(W), (len(toks), len(W))
def at(w, n=1):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['s']
    raise KeyError(w)
T = dict(suno=at('suno'), assi=at('assi'), cbse=at('cbse'), band=at('band'), galti=at('galti'), paper=at('paper'), baais=at('baais'), tih=at('tihattar'),
         agar=at('agar'), barabar=at('barabar'), game=at('game'), over=at('over'), chem=at('chemistry'), bio=at('biology'), phy=at('physics'), p1=at('pachchees'), p2=at('pachchees', 2), p3=at('pachchees', 3),
         env=at('environment'), paanch=at('paanch'), toh=at('toh', 3), plan=at('plan'), dec=at('december'), chem2=at('chemistry', 2), react=at('reactions'), p4=at('pachchees', 4), pakke=at('pakke'),
         jan=at('january'), bio2=at('biology', 2), roz=at('roz'), diag=at('diagram'), p5=at('pachchees', 5), poora=at('poora'), react2=at('reactions', 2), formulas=at('formulas'), diagrams=at('diagrams'),
         sheet=at('sheet'), comment=at('comment'), kw=at('science', 3), dm=at('dm'))
T['end'] = round(W[-1]['e'] + 1.3, 2)
NUM = {'ten': '10', 'assi': '80', 'baais': '22', 'tihattar': '73', 'chaar': '4', 'pachchees': '25', 'Pachchees': '25', 'paanch': '5', 'do': '2'}
caps = []; cur = []
def flush():
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(c[2] for c in cur)]); cur.clear()
for w, tk in zip(W, toks):
    if not tk: continue
    core = re.sub(r'[^A-Za-z]', '', tk); disp = tk.replace(core, NUM[core]) if core in NUM else tk
    cur.append([w['s'], w['e'], disp])
    if len(cur) >= 4 or re.search(r'[.?!:,]$', tk): flush()
flush()
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T); print([c[2] for c in caps])

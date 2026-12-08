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
T = dict(poori=at('poori'), ten=at('ten'), revise=at('revise'), calc=at('calculus'), alg=at('algebra'), vec=at('vectors'), trig=at('trigonometry'), har=at('har'),
         page=at('page'), aur=at('aur', 2), nahi=at('nahi'), most=at('most'), rep=at('repeated'), baar=at('baar'), plus=at('plus'), trap=at('trap'), silly=at('silly'),
         roz=at('roz'), ten2=at('ten', 2), exam=at('exam'), finger=at('fingertips'), sheet=at('sheet'), free=at('free'), comment=at('comment'), kw=at('jee', 3), pdf=at('pdf'), dm=at('dm'))
T['end'] = round(W[-1]['e'] + 1.4, 2)
caps = []; cur = []
def flush():
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(c[2] for c in cur)]); cur.clear()
for w, tk in zip(W, toks):
    if not tk: continue
    cur.append([w['s'], w['e'], tk.replace('ten', '10')])
    if len(cur) >= 4 or re.search(r'[.?!:,]$', tk): flush()
flush()
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps, 'boxes': json.load(open('boxes.json'))}, open('timeline.json', 'w'), ensure_ascii=False); print(T); print(caps[:4])

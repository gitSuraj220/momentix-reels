import json, re
W = json.load(open('words.json')); toks = []
for t in open('vo_text.txt').read().split():
    parts = re.sub(r"[^A-Za-z0-9' ]", ' ', t).split()
    if not parts: continue
    toks.append(t); toks += [''] * (len(parts) - 1)
assert len(toks) == len(W), (len(toks), len(W))
def at(w, after=0):
    for x in W:
        if x['w'] == w and x['s'] >= after: return x['s']
    raise KeyError(w)
T = dict(topper=at('topper'), bas1=at('bas'), poori=at('poori'), nahi=at('nahi'), sheet=at('sheet', 5.8), formulas=at('formulas'), reactions=at('reactions'),
         diagrams=at('diagrams'), jagah=at('jagah'), roz=at('roz'), padho=at('padho'), ready=at('ready'), phir=at('phir'), result=at('result'), mummy=at('mummy'),
         mithai=at('mithai'), cls=at('class', 16), c12=at('12'), last=at('last'), free=at('free'), comment=at('comment'), kw=at('class', 20.5), dm=at('dm'))
T['end'] = round(W[-1]['e'] + 1.4, 2)
caps = []; cur = []
def flush():
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(c[2] for c in cur)]); cur.clear()
for w, tk in zip(W, toks):
    if not tk: continue
    cur.append([w['s'], w['e'], tk])
    if len(cur) >= 4 or re.search(r'[.?!:,]$', tk): flush()
flush()
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps, 'boxes': json.load(open('boxes10b.json'))}, open('timeline.json', 'w'), ensure_ascii=False); print(T)

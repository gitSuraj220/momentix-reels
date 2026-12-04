import json, re
W = json.load(open('words.json')); toks = open('vo_text.txt').read().split()
toks = [t for t in toks if re.sub(r"[^A-Za-z0-9']", '', t)]
assert len(toks) == len(W), (len(toks), len(W))
def at(w, after=0):
    for x in W:
        if x['w'] == w and x['s'] >= after: return x['s']
    raise KeyError(w)
T = dict(half=at('half'), kahan=at('kahan'), ek=at('ek'), base=at('base', 8), height=at('height', 10), kaat=at('kaat'), kaato=at('kaato'),
         beech=at('side', 18), ghum1=at('ek', 21) + .2, fit1=at('fit') - .05, ghum2=at('right', 25), fit2=at('fit', 26) , arre=at('arre'),
         bb=at('b', 29), h2=at('2', 31), kuch=at('kuch'), rect=at('rectangle', 34), rb=at('b', 35.5), rh2=at('h', 36), matlab=at('matlab'),
         half2=at('half', 37), ratta=at('ratta', 39), logic=at('logic'), aise=at('aise'))
T['end'] = round(W[-1]['e'] + 1.3, 2)
# captions: break at punctuation or every 4 words
caps = []; cur = []
def flush():
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(c[2] for c in cur)]); cur.clear()
SUB = {'half': '½', 'into': '×', 'by': '/'}
for w, tk in zip(W, toks):
    disp = tk.strip('"'); key = re.sub(r"[^a-z]", '', disp.lower())
    if key in ('b', 'h') : disp = f'<b>{disp}</b>'
    cur.append([w['s'], w['e'], disp])
    if len(cur) >= 4 or re.search(r'[.?!:,]$', tk): flush()
flush()
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T); print(len(caps))

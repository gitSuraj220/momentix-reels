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
T = dict(loss=at('loss'), panic=at('panic'), chill=at('chill'), jan=at('january'), p165=at('65'), aaj=at('aaj'), p127=at('27'), pct=at('23'),
  kyun=at('kyun'), ek=at('ek', 15), fd=at('fd'), zero=at('zero'), shift=at('shift'), do=at('do', 21.5), strong=at('strong'), mehenga=at('mehenga'), demand=at('demand'),
  teen=at('teen', 27), taraf=at('taraf'), girte=at('girte'), scene=at('scene'), koi=at('koi'), y1980=at('1980'), p850=at('850'), saal28=at('28'),
  y2011=at('2011'), p1900=at('1900'), p45=at('45'), record=at('record'), y2020=at('2020'), pattern=at('pattern', 46), correction=at('correction'))
T['end'] = round(W[-1]['e'] + 1.2, 2)
caps = []; cur = []
def flush():
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(c[2] for c in cur)]); cur.clear()
for w, tk in zip(W, toks):
    if not tk: continue
    cur.append([w['s'], w['e'], tk.replace('percent', '%')])
    if len(cur) >= 4 or re.search(r'[.?!:,]$', tk): flush()
flush()
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T)

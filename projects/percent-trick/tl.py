"""words.json (spelled-out numbers) -> timeline.json: T anchors + subtitle chunks (digits shown)."""
import json, re
W = json.load(open('words.json'))
NUM = {'600': 2, '24': 2, '120': 2, '500': 2, '84': 2, '27': 2}  # digit tokens spoken as 2 words
orig = re.sub(r"[^A-Za-z0-9'%?!.,₹ ]", ' ', open('vo_text_digits.txt').read()).split()
# map original tokens -> spoken word spans
toks, i = [], 0
for o in orig:
    core = re.sub(r"[^A-Za-z0-9']", '', o)
    if not core: continue
    n = NUM.get(core, 1)
    toks.append({'t': o, 's': W[i]['s'], 'e': W[i + n - 1]['e']}); i += n
assert i == len(W), (i, len(W))

def at(word, after=0.0, k=1):
    c = 0
    for w in W:
        if w['w'] == word and w['s'] >= after - 1e-6:
            c += 1
            if c == k: return w['s']
    raise KeyError((word, after))

T = {}
T['gole'] = at('gole'); T['zero0'] = at('zero'); T['m0'] = at('kya')
# ex1 4% of 600
T['e1'] = at('dekh', 4.5); T['e1z1'] = at('ek', T['e1']); T['e1z2'] = at('ek', T['e1z1'] + 0.1)
T['e1k1'] = at('kaato', T['e1']); T['e1k2'] = at('kaato', T['e1k1'] + 0.1)
T['e1m'] = at('multiply'); T['e1a'] = at('twenty', T['e1m'])
T['m1'] = at('bas'); T['m2'] = at('accha')
# ex2 30% of 90
T['e2'] = at('toh', T['m2']); T['e2n'] = at('thirty', T['e2']); T['e2g'] = at('gola', T['e2'])
T['e2k1'] = at('kaatega'); T['e2k2'] = at('ninety', T['e2k1']); T['e2m'] = at('three', T['e2k2']); T['e2a'] = at('twenty', T['e2m'])
T['done'] = at('done')
T['m3'] = at('aur', T['done'])
# ex3 8% of 50
T['e3'] = at('chill'); T['e3k1'] = at('kaato', T['e3']); T['e3m'] = at('eight', T['e3k1']); T['e3a'] = at('forty')
T['e3g'] = at('gola', T['e3a']); T['e3k2'] = at('kaato', T['e3g']); T['e3f'] = at('four', T['e3k2'])
T['m4'] = at('itna'); T['m5'] = at('aur', T['m4'] + 1.5)
# ex4 7% of 120
T['e4'] = at('seven', T['m5']); T['e4k1'] = at('kaato', T['e4']); T['e4m'] = at('seven', T['e4k1']); T['e4a'] = at('eighty')
T['e4g'] = at('gola', T['e4a']); T['e4p'] = at('point', T['e4g']); T['e4l'] = at('left'); T['e4f'] = at('eight', T['e4l'])
T['m6'] = at('op') - 0.7
# ex5 GST
T['e5'] = at('bill'); T['e5n'] = at('five', T['e5']); T['e5gst'] = at('gst'); T['e5d'] = at('do', T['e5gst'])
T['e5k'] = at('kaato', T['e5gst']); T['e5m'] = at('eighteen', T['e5k']); T['e5a'] = at('ninety', T['e5m'])
T['m7'] = at('mummy'); T['cta'] = at('aisi'); T['comment'] = at('comment'); T['trick'] = at('trick', T['comment'])
T['vo_end'] = W[-1]['e']; T['end'] = round(T['vo_end'] + 0.75, 2)
T = {k: round(v, 2) for k, v in T.items()}

# subtitle chunks: break at sentence punctuation or every 4 tokens / 1.6 s
caps, cur = [], []
for tk in toks:
    cur.append(tk)
    if (tk['t'][-1] in '.?!' or (tk['t'][-1] == ',' and len(cur) > 1)) or len(cur) >= 4:
        caps.append({'s': cur[0]['s'], 'e': cur[-1]['e'], 'txt': ' '.join(c['t'] for c in cur).rstrip(',.')}); cur = []
if cur: caps.append({'s': cur[0]['s'], 'e': cur[-1]['e'], 'txt': ' '.join(c['t'] for c in cur)})
for a, b in zip(caps, caps[1:]): a['e'] = max(a['e'], min(b['s'], a['e'] + 0.4))
json.dump({'T': T, 'caps': caps, 'words': W}, open('timeline.json', 'w'), indent=0)
print(json.dumps(T)); print(len(caps), 'caps'); print(' | '.join(c['txt'] for c in caps[:12]))

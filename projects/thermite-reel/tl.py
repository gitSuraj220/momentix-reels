import json
W = json.load(open('words.json'))
def at(w, n=1, e=False):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['e'] if e else x['s']
    raise KeyError((w, n))
N = dict(railway='railway', tukde='tukde', bijli='bijli', bees='bees', jud='jud', bina2=('bina', 2), kaise='kaise', grout='grout', kya='kya', nahi='nahi', powder='powder',
  alu='aluminium', iron='iron', alu2=('aluminium', 2), oxygen='oxygen', chheen='chheen', garmi='garmi', taap='taapmaan', hazaar='hazaar', degree='degree', loha='loha', pighal='pighal',
  behta='behta', pighla='pighla', gap='gap', bharta='bharta', patri2=('patri', 2), ek2=('ek', 2), arre='arre', klass='class', thermite='thermite', haan='haan', teen='teen', marks='marks',
  liquid='liquid', heat='heat', reducing='reducing', galat='galat', wo='wo', alu3=('aluminium', 3), saare='saare', reactions='reactions', sheet='sheet', comment='comment', science='science')
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in N.items()}
T['end'] = 35.08
C = [(0.38, 'Railway ki patri ke do tukde…'), ('bina', 'bina bijli ke,'), ('bees', '20 second mein jud jaate hain.'),
  (('bina', 2), 'Bina bijli? Kaise…'), ('grout', 'grout bharte ho kya?'), ('nahi', 'Nahi.'), ('ek', 'Ek powder se:'), ('aluminium', 'aluminium aur iron oxide.'),
  (('aluminium', 2), 'Aluminium, iron oxide se'), ('oxygen', 'oxygen chheen leta hai.'), ('garmi', 'Garmi itni ki taapmaan'), (('do', 2), '2500 °C tak,'),
  (('aur', 2), 'aur loha pighal ke behta hai.'), ('ye', 'Ye pighla loha gap mein bharta hai,'), (('aur', 3), 'aur patri ek ho jaati hai.'),
  ('arre', 'Arre, ye toh Class 10 ka'), ('thermite', 'thermite reaction hai!'), ('haan', 'Haan, aur board mein'), ('teen', 'teen galti pe marks katte hain:'),
  (('iron', 3), 'iron ke aage (l) likhna bhoolna,'), ('heat', '"heat" likhna bhoolna,'), (('aur', 5), 'aur reducing agent galat batana.'), ('wo', 'Wo aluminium hai.'),
  ('saare', 'Saare important reactions ki sheet chahiye?'), ('comment', 'Comment kar "SCIENCE".')]
caps = []
for s, txt in C:
    t = s if isinstance(s, float) else (at(*s) if isinstance(s, tuple) else at(s))
    caps.append([t, 0, txt])
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False)
print(T); print([round(c[0],2) for c in caps])

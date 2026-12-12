import json
W = json.load(open('words.json'))
def at(w, n=1, e=False):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['e'] if e else x['s']
    raise KeyError((w, n))
names = dict(board='board', chapters='chapters', reactions='reactions', diagrams='diagrams', numericals='numericals', kahan='kahan', ruk='ruk', dekh='dekh',
  chem='chemistry', bio='biology', light='light', elec='electricity', mag='magnetism', env='environment', teen='teen', kul='kul', naye='naye', syllabus='syllabus',
  pdf='pdf', chh='chhattees', eq='equations', atom='atom', balance='balance', heart='heart', nephron='nephron', neuron='neuron', eye='eye', ray='ray',
  examiner='examiner', labels='labels', numericals2=('numericals', 2), step=('step', 1), har2=('har', 1), marks='marks', practice='practice', most='most', boards='boards',
  pura='pura', complete='complete', bonus='bonus', study='study', revision='revision', itna='itna', pdf2=('pdf', 2), eighty='eighty', pakka='pakka',
  sci_pack=('science', 4), sirf='sirf', comment='comment', sci_kw=('science', 5), link='link', dm='dm')
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in names.items()}
T['end'] = round(W[-1]['e'] + 1.0, 2)
C = [(0.3, '10th board Science mein itne saare chapters…'), ('reactions', 'reactions, diagrams, numericals…'), ('kahan', 'kahan se shuru karun?'),
  ('ruk', 'Ruk. Pehle ye dekh, kya-kya aata hai.'), ('chemistry', 'Chemistry ke 4 chapters, Biology ke 4,'), ('light', 'Light ke 2,'), ('aur', 'aur Electricity, Magnetism, Environment ke 3.'),
  ('kul', 'Kul 13 chapters,'), ('naye', 'naye 2027 syllabus ke hisaab se.'), ('is', 'Is PDF mein 136 equations,'), (('atom', 1), 'atom by atom balance karke.'),
  ('heart', 'Heart, nephron, neuron, eye, ray diagrams,'), ('sab', 'sab examiner wale labels ke saath.'), (('numericals', 2), 'Numericals step by step,'), (('har', 1), 'har step ke marks ke saath.'),
  (('har', 2), 'Har chapter mein practice sheet,'), ('most', 'most imp boards question,'), (('aur', 2), 'aur pura science ke chapters complete.'), ('bonus', 'Bonus mein Study Plan aur Revision Sheet bhi.'),
  ('itna', 'Itna sab ek PDF mein?'), ('ab', 'Ab Science mai 80/80 pakka!'), (('science', 4), 'Science Board Pack, sirf ₹99.'), ('comment', 'Comment kar "SCIENCE",'), ('link', 'link seedha DM mein.')]
caps = []
for s, txt in C:
    t = s if isinstance(s, float) else (at(*s) if isinstance(s, tuple) else at(s))
    caps.append([t, 0, txt])
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T)
for c in caps: print(c)

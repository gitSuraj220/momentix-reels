import json
W = json.load(open('words.json'))
def at(w, n=1, e=False):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['e'] if e else x['s']
    raise KeyError((w, n))
names = dict(board='board', fail='fail', kuch='kuch', ruk='ruk', marks='marks', algebra='algebra', bees='bees', poly='polynomials', linear='linear', quad='quadratic', ap='ap',
  geometry='geometry', pandrah='pandrah', triangles='triangles', circles='circles', trig='trigonometry', barah='barah', stats='statistics', gyarah='gyarah', mens='mensuration', das='das',
  bas='bas', focus='focus', aadha='aadha', pdf='pdf', har='har', chapter='chapter', easy='easy', board2=('board', 2), imp='imp', nabbe='nabbe', solved='solved', examples='examples',
  repeat='repeat', chh='chhiyalis', sawaal='sawaal', topper='topper', step='step', practice='practice', answer='answer', key='key', tips='tips', galti='galti',
  itna='itna', clear='clear', darr='darr', chaudah='chaudah', sattar='sattar', crash='crash', sirf='sirf', ninyanve='ninyanve', comment='comment', maths4=('maths', 4), link='link', dm='dm')
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in names.items()}
T['end'] = round(W[-1]['e'] + 1.0, 2)
C = [(0.3, '10th board mein Maths ka kya hoga…'), ('kahin', 'kahin fail na ho jaun?'), ('kuch', 'Kuch samajh hi nahi aa raha!'),
  ('ruk', 'Ruk. Pehle ye dekh,'), ('marks', 'marks kahan hain.'), ('algebra', 'Algebra 20 marks:'), ('polynomials', 'Polynomials, Linear Equations,'), ('quadratic', 'Quadratic, AP.'),
  ('geometry', 'Geometry 15:'), ('triangles', 'Triangles aur Circles.'), ('trigonometry', 'Trigonometry 12.'), ('statistics', 'Statistics-Probability 11,'), ('mensuration', 'Mensuration 10.'),
  ('bas', 'Bas inhi pe focus,'), ('aadha', 'aadha kaam ho gaya.'), ('is', 'Is PDF mein har chapter'), ('easy', 'easy tareeke se samjhaya hai,'), (('jo', 1), 'jo board paper ke liye imp hai,'),
  (('aur', 2), 'aur 90+ solved examples,'), (('jo', 2), 'jo boards mein repeat hue hain.'), ('chhiyalis', '46 imp board sawaal,'), ('waise', 'waise hi solved jaise topper likhta hai,'),
  ('step', 'step by step.'), ('practice', 'Practice sheet, answer key,'), (('aur', 3), 'aur board tips,'), ('jahan', 'jahan sabse zyada galti hoti hai.'),
  ('itna', 'Itna clear…'), ('ab', 'ab Maths se darr nahi lagega!'), ('chaudah', '14 chapters, 70 pages ka'), (('maths', 3), 'Maths crash course,'), ('sirf', 'sirf ₹99.'),
  ('comment', 'Comment kar "MATHS",'), ('link', 'link seedha DM mein.')]
caps = []
for s, txt in C:
    t = s if isinstance(s, float) else (at(*s) if isinstance(s, tuple) else at(s))
    caps.append([t, 0, txt])
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T)
for c in caps: print(c)

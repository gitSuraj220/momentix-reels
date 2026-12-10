import json
W = json.load(open('words.json'))
def at(w, n=1, e=False):
    c = 0
    for x in W:
        if x['w'] == w:
            c += 1
            if c == n: return x['e'] if e else x['s']
    raise KeyError((w, n))
names = dict(boards='boards', cheating='cheating', khair='khair', poora='poora', camera='camera', aur='aur', recording='recording', result='result', do='do', mahine='mahine',
  save='save', par='par', imaan='imaandaari', answer='answer', sahi='sahi', marks='marks', kat='kat', kyun='kyun', ek='ek', step='step', detail='detail', board='board',
  alag='alag', do2=('do', 2), diagram='diagram', labels='labels', answer2=('answer', 2), unit='unit', teen='teen', sawa='sawa', saade='saade', reading='reading', paper='paper',
  aasaan='aasaan', pehle='pehle', topper='topper', same='same', galat='galat', sahi2=('sahi', 2), marks3=('marks', 3), sab='sab', pdf='pdf', comment='comment', pdf2=('pdf', 2),
  seedha='seedha', dm='dm', har2=('har', 2), step2=('step', 2))
T = {k: at(*v) if isinstance(v, tuple) else at(v) for k, v in names.items()}
T['end'] = round(W[-1]['e'] + 1.0, 2)
C = [(0.34, 'Boards mein cheating karne walon ki'), ('ab', 'ab khair nahi!'), ('poora', 'Poora exam hall camera pe hoga.'), ('aur', 'Aur recording result ke'),
  ('do', '2 mahine baad tak save rahegi.'), ('par', 'Par main toh imaandaari se likhti hoon…'), ('answer', 'Answer poora sahi,'), ('phir', 'phir bhi marks kat jaate hain.'),
  ('kyun', 'Kyun?'), ('ek', '1. Har step detail mein likh.'), ('board', 'Board har step ke'), ('alag', 'alag marks deta hai.'), (('do', 2), '2. Diagram pe labels,'),
  (('aur', 2), 'aur answer ke saath unit.'), ('teen', '3. 10:15 se 10:30 ka'), ('reading', 'reading time: poora paper padh,'), (('aur', 3), 'aasaan sawaal pehle kar.'),
  ('topper', 'Topper kaise likhte hain:'), ('same', 'same sawaal ka galat aur sahi answer,'), (('marks', 3), 'marks ke saath,'), ('sab', 'sab ek PDF mein hai.'),
  ('comment', 'Comment kar "PDF",'), ('seedha', 'seedha DM mein.')]
caps = []
for s, txt in C:
    t = s if isinstance(s, float) else (at(*s) if isinstance(s, tuple) else at(s))
    caps.append([t, 0, txt])
for i in range(len(caps) - 1): caps[i][1] = caps[i + 1][0]
caps[-1][1] = T['end']
json.dump({'T': T, 'caps': caps}, open('timeline.json', 'w'), ensure_ascii=False); print(T)

"""Join all rendered scenes -> final/Class12_Maths_2026_Paper_Solution.mp4 (+ chapters.txt)."""
import json, subprocess, os
ORDER = ['hook', 'structure', 'cardA'] + [f'q{i}' for i in range(1, 21)] + ['pitch', 'cardB'] + [f'q{i}' for i in range(21, 26)] + ['secB_done', 'cardC'] + \
        [f'q{i}' for i in range(26, 32)] + ['secC_done', 'cardD'] + [f'q{i}' for i in range(32, 36)] + ['secD_done', 'cardE'] + [f'q{i}' for i in range(36, 39)] + ['secE_done', 'recap', 'outro']
missing = [q for q in ORDER if not os.path.exists(f'final/scenes/{q}.mov')]
if missing: raise SystemExit(f'missing {missing}')
open('build/concat.txt', 'w').write(''.join(f"file '../final/scenes/{q}.mov'\n" for q in ORDER))
t = 0; CH = []
NAMES = {'hook': 'Intro: CBSE Class 12 Maths 2026 (65/1/1)', 'structure': 'Paper structure', 'cardA': 'Section A (MCQ + Assertion-Reason)', 'pitch': 'Class 12 Maths Crash Course',
         'cardB': 'Section B (2 marks)', 'cardC': 'Section C (3 marks)', 'cardD': 'Section D (5 marks)', 'cardE': 'Section E (Case studies)', 'recap': 'Topper ki 3 baatein', 'outro': 'Outro'}
CHQ = {'q9': 'Q9 Odd function trick', 'q17': 'Q17 LPP graph', 'q21': 'Q21 Continuity', 'q22': 'Q22 Rate of change (cone)', 'q26': 'Q26 x tan⁻¹x by parts', 'q29': 'Q29 Differential equations', 'q30': 'Q30 LPP', 'q31': 'Q31 Probability', 'q32': 'Q32 Equivalence relation', 'q33': 'Q33 Matrix inverse (Aᵀ trap)', 'q34': 'Q34 Second derivative proof', 'q35': 'Q35 Lines in 3D', 'q36': 'Q36 Case study: delivery revenue', 'q37': 'Q37 Case study: jackpot', 'q38': 'Q38 Case study: roundabout area'}
for q in ORDER:
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'final/scenes/{q}.mov'], capture_output=True, text=True).stdout)
    if q in NAMES: CH.append((t, NAMES[q]))
    elif q in CHQ: CH.append((t, CHQ[q]))
    t += d
fmt = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
open('final/chapters.txt', 'w').write('\n'.join(f'{fmt(a)} {n}' for a, n in CH) + '\n'); print(open('final/chapters.txt').read(), 'total', fmt(t))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'build/concat.txt', '-c', 'copy', 'build/joined.mov'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/joined.mov', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '8M', '-bufsize', '16M', '-tune', 'animation',
                '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', 'final/Class12_Maths_2026_Paper_Solution.mp4'], check=True)
print('ok')

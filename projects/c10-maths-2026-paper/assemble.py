"""Join all rendered scenes -> final/Class10_Maths_2026_Paper_Solution.mp4 (+ chapters.txt)."""
import json, subprocess, os
ORDER = ['hook', 'structure', 'cardA'] + [f'q{i}' for i in range(1, 21)] + ['pitch', 'cardB'] + [f'q{i}' for i in range(21, 26)] + ['secB_done', 'cardC'] + \
        [f'q{i}' for i in range(26, 32)] + ['secC_done', 'cardD'] + [f'q{i}' for i in range(32, 36)] + ['secD_done', 'cardE'] + [f'q{i}' for i in range(36, 39)] + ['secE_done', 'outro']
missing = [q for q in ORDER if not os.path.exists(f'final/scenes/{q}.mov')]
if missing: raise SystemExit(f'missing {missing}')
open('build/concat.txt', 'w').write(''.join(f"file '../final/scenes/{q}.mov'\n" for q in ORDER))
t = 0; CH = []
NAMES = {'hook': 'Intro: CBSE 2026 official paper', 'structure': 'Paper structure', 'cardA': 'Section A (MCQ + Assertion-Reason)', 'pitch': 'Class 10 Maths Crash Course',
         'cardB': 'Section B (2 marks)', 'cardC': 'Section C (3 marks)', 'cardD': 'Section D (5 marks)', 'cardE': 'Section E (Case studies)', 'outro': '3 things to remember'}
for q in ORDER:
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'final/scenes/{q}.mov'], capture_output=True, text=True).stdout)
    if q in NAMES: CH.append((t, NAMES[q]))
    elif q in ('q26', 'q32', 'q36', 'q37', 'q38', 'q23', 'q30', 'q34'): CH.append((t, f'Q{q[1:]}'))
    t += d
fmt = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
open('final/chapters.txt', 'w').write('\n'.join(f'{fmt(a)} {n}' for a, n in CH) + '\n'); print(open('final/chapters.txt').read(), 'total', fmt(t))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'build/concat.txt', '-c', 'copy', 'build/joined.mov'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/joined.mov', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '20M',
                '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', 'final/Class10_Maths_2026_Paper_Solution.mp4'], check=True)
print('ok')

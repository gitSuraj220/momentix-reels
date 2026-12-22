"""Join scenes of order.txt -> final/<name>.mp4 + chapters.txt. usage: assemble.py <name> [maxrate M]"""
import subprocess, os, sys
name = sys.argv[1]; MR = sys.argv[2] if len(sys.argv) > 2 else '8'
O = [l.rstrip('\n').split(' ', 1) for l in open('order.txt') if l.strip()]
miss = [o[0] for o in O if not os.path.exists(f'final/scenes/{o[0]}.mov')]
if miss: raise SystemExit(f'missing {miss}')
t = 0; CH = []
for o in O:
    d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'final/scenes/{o[0]}.mov'],capture_output=True,text=True).stdout)
    if len(o) > 1: CH.append((t, o[1]))
    t += d
fmt = lambda s: f'{int(s//60)}:{int(s%60):02d}'
open('final/chapters.txt','w').write('\n'.join(f'{fmt(a)} {n}' for a,n in CH)+'\n'); print(open('final/chapters.txt').read(),'total',fmt(t))
open('build/concat.txt','w').write(''.join(f"file '../final/scenes/{o[0]}.mov'\n" for o in O))
C = ['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','build/concat.txt']
# level: gentle compression + limiter, then linear loudness to -14 LUFS (no pumping between scenes)
import json,re
PRE = 'volume=13dB,acompressor=threshold=-20dB:ratio=3:attack=4:release=120:makeup=1.6,alimiter=limit=0.75:attack=3:release=60:level=false'
def meas(af): 
    r = subprocess.run(['ffmpeg','-hide_banner','-f','concat','-safe','0','-i','build/concat.txt','-vn','-af',af+',loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    return json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r)[0])
m = meas(PRE); g = -14 - float(m['input_i']); print('pre', m['input_i'], m['input_tp'], 'LRA', m['input_lra'], 'gain', round(g,2))
af = f"{PRE},volume={g:.2f}dB,alimiter=limit=0.82:attack=2:release=50:level=false,aresample=48000"
subprocess.run(C+['-c:v','copy','-af',af,'-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',f'final/{name}.mp4'],check=True)
print('ok', f'final/{name}.mp4', os.path.getsize(f'final/{name}.mp4')//1000000, 'MB')

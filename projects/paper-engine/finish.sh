#!/bin/bash
# usage (in a project folder): bash ../paper-engine/finish.sh <name> ; assemble, details, loudness, contact sheet, outputs copy
N=$1; python3 assemble.py $N | tail -4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 final/$N.mp4); M=$(python3 -c "d=$D;print(f'{int(d//60)}:{int(d%60):02d}')")
python3 - "$M" <<'P'
import sys; s=open('details.txt').read().replace('DUR',sys.argv[1]).replace('CHAPTERS_HERE',open('final/chapters.txt').read().strip()); open('final/Upload_Details.txt','w').write(s)
print('title', [len(l) for l in s.split('\n') if l.startswith('Class 1') and '2026' in l][:1])
P
ffmpeg -hide_banner -nostats -i final/$N.mp4 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "^ +(I:|Peak:|LRA:)"
ffprobe -v error -show_entries stream=codec_name,duration,nb_frames,bit_rate -of csv final/$N.mp4; rm -f build/f_*.jpg
python3 - "$D" "$N" <<'P'
import sys,subprocess
d=float(sys.argv[1]); n=40
for i in range(n): subprocess.run(['ffmpeg','-y','-v','error','-ss',str(d*(i+.6)/n),'-i',f'final/{sys.argv[2]}.mp4','-frames:v','1','-vf','scale=480:-1',f'build/f_{i:02d}.jpg'])
P
montage build/f_*.jpg -tile 5x -geometry +4+4 build/final_sheet.jpg
mkdir -p /mnt/user-data/outputs/$N; cp final/$N.mp4 final/Thumbnail.jpg final/Upload_Details.txt /mnt/user-data/outputs/$N/

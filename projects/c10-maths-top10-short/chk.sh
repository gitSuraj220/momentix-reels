#!/bin/bash
# chk.sh q out t1 t2 ...
q=$1; o=$2; shift 2; rm -f build/s_*; python3 snap.py "short.html?q=$q" build/s "$@" | grep -v "^[0-9.]* [0-9.]*$"; python3 - $o <<'P'
import glob,sys
from PIL import Image
f=sorted(glob.glob('build/s_*.png'),key=lambda x:float(x.split('_')[-1][:-4]));n=6;R=-(-len(f)//n);S=Image.new('RGB',(n*400,R*711))
for i,x in enumerate(f):S.paste(Image.open(x).convert('RGB').resize((400,711)),(i%n*400,i//n*711))
S.save(sys.argv[1],quality=88)
P
rm -f build/s_*

#!/bin/bash
# render every scene that has aligned audio and no .mov yet
cd "$(dirname "$0")"
for q in hook structure cardA $(seq -f q%g 1 20) pitch cardB $(seq -f q%g 21 25) secB_done cardC $(seq -f q%g 26 31) secC_done cardD $(seq -f q%g 32 35) secD_done cardE $(seq -f q%g 36 38) secE_done recap outro; do
  [ -f scenes/$q.json ] || continue
  [ -f final/scenes/$q.mov ] && continue
  case $q in q*) page="";; *) page="extras.html?q=$q";; esac
  python3 build_scene.py $q 3 $page 2>&1 | grep -E "^ok|MISS|ERR|Traceback|Error" 
done
echo ALLDONE

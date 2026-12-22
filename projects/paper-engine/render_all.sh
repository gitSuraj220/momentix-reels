#!/bin/bash
# render every scene in order.txt that has no .mov yet (run inside a project folder)
awk '{print $1}' order.txt | while read q; do
  [ -f final/scenes/$q.mov ] && continue
  python3 build_scene.py $q 2 2>&1 </dev/null | grep -E "^ok|MISS|ERR|Traceback|Error|peak"
done
echo ALLDONE

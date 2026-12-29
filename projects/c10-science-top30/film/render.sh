cd "$(dirname "$0")/.."; s=$1; N=$2; h=$((N/2))
python3 film/snap.py $s RENDER 0 $h build/${s}_a.mp4 > build/ra.log 2>&1 & python3 film/snap.py $s RENDER $h 99999 build/${s}_b.mp4 > build/rb.log 2>&1 & wait; echo ALLDONE

s=$1; python3 film/mk.py >/dev/null 2>&1; bash film/build.sh $s && shift && timeout 1400 python3 film/snap.py $s "$@"

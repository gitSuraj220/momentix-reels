set -e
cd "$(dirname "$0")"
R="74 168|172 206|213 240|259 271.5|288 295"
i=0; IFS='|'
for r in $R; do IFS=' '; set -- $r; OUT=build/r$i python3 render.py 2 $1 $2 > build/r$i.log 2>&1; i=$((i+1)); IFS='|'; done
echo RENDERED

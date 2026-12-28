# film/sheet.sh name ver t...   -> build/sh_name.jpg
n=$1; v=$2; shift; shift; rm -f build/f_*.jpg; timeout 590 python3 film/snap.py $v "$@"; montage -label '%f' $(ls build/f_*.jpg | sort) -tile 7x -geometry 270x480+3+3 -quality 88 build/sh_$n.jpg

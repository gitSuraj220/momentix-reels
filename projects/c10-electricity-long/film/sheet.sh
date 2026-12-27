# film/sheet.sh name t1 t2 ...  -> build/sh_name.jpg (3 columns)
n=$1; shift; rm -f build/f_*.jpg; timeout 590 python3 film/snap.py "$@" | grep -v "^[0-9]"; montage $(ls build/f_*.jpg | sort) -tile 3x -geometry 800x450+3+3 -quality 88 build/sh_$n.jpg

A="1:3 2:1 3:1 4:3 5:1 6:3 7:1 8:1 9:1 10:1"; B="11:1 12:1 13:1 14:1 15:1 31:1 16:1 17:1 18:1 19:1 20:1"; C="21:1 22:1 23:1 24:1 25:1 26:1 27:1 28:1 29:1 30:1 32:1"
for x in ${1:-a b c}; do case $x in a) L=$A;; b) L=$B;; c) L=$C;; esac; python3 align_q.py $x $L > build/al_$x.log 2>&1; tail -n1 build/al_$x.log; done

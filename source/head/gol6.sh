cd /tmp/b;export OMP_NUM_THREADS=1;P=/tmp/bl/v/bin/python;S=$1;shift
HK=($($P -c "
from headmus import *
import sys;a=sys.argv[1:] or list(LM);print(*[k for k in a if k not in PEL])" $*));PK=$($P -c "
from headmus import *
import sys;a=sys.argv[1:] or list(LM);print(','.join(k for k in a if k in PEL))" $*)
j(){ local IFS=,;echo "${HK[*]:$1:$2}";};N=$(( (${#HK[@]}+2)/3 ))
for q in 0 1 2;do [ -n "$(j $((q*N)) $N)" ] && $P loc6.py $S $(j $((q*N)) $N) >log/l6$q.txt 2>&1 & done;[ -n "$PK" ] && $P loc6.py $S $PK >log/l6p.txt 2>&1 & wait;echo done>log/l6.done

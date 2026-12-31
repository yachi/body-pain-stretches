cd /tmp/b; export WCACHE=/tmp/b/wz.npz OMP_NUM_THREADS=1 FULL=1; P=/tmp/bl/v/bin/python;S=$1;shift
K=($*);j(){ local IFS=,;echo "${K[*]:$1:$2}";};N=$(( (${#K[@]}+3)/4 ))
for q in 0 1 2 3;do [ -n "$(j $((q*N)) $N)" ] && $P zatlas.py loct.py $S $(j $((q*N)) $N) >log/lt$q.txt 2>&1 & done;wait;echo done>log/lt.done

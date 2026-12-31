# go.sh H samples job...  (4 at a time)
cd /tmp/b; export OMP_NUM_THREADS=1; H=$1; S=$2; shift 2
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "timeout 150 /tmp/bl/v/bin/python ren.py $H $S {} > log/{}.txt 2>&1"; grep -hE "miss|Error" log/*

cd /tmp/b; export OMP_NUM_THREADS=1;P=/tmp/bl/v/bin/python
($P /tmp/w/moves.py 1000x1200 20 efist:s efist:m >log/h1.txt 2>&1)& ($P /tmp/w/moves.py 800x960 20 hk:m opp5b:m >log/h2.txt 2>&1)& ($P ren.py 900 20 sup:s >log/h3.txt 2>&1;$P ren.py 900 20 pron:s >>log/h3.txt 2>&1)& (for k in sup pron;do WCACHE=/tmp/b/wz.npz FULL=1 FORE=1 $P zatlas.py ren.py 900 20 $k:a >log/h4$k.txt 2>&1;done)& wait
echo done>log/go5.done;bash gol5.sh 20 $(cat keys5.txt)

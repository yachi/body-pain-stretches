cd /tmp/b; export WCACHE=/tmp/b/wz.npz OMP_NUM_THREADS=1; P=/tmp/bl/v/bin/python
a(){ for k in $@;do TRUNK=1 FULL=1 $P zatlas.py ren.py 900 20 $k:a >>log/fa.txt 2>&1;done; }
s(){ for k in $@;do $P ren.py 900 20 $k:s >>log/fs.txt 2>&1;done; }
:>log/fa.txt;:>log/fs.txt
(a neckrot neckside neckfwd levsc; s neckrot neckside neckfwd levsc)& (a scal neckext chin twist; s scal neckext chin twist)& (a pec cross sidebend tri; s pec cross sidebend tri)& (a bic hbb child cobra; s bic hbb child cobra)& wait
echo done>log/go4.done
bash golt.sh 20 $(cat keys.txt)

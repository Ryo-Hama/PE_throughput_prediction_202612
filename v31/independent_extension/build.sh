set -eu
export OPENBLAS_NUM_THREADS=1
g++ -std=gnu++17 -O3 -fPIC -shared verify.cpp -o verify.so
g++ -std=gnu++17 -O3 -fPIC -shared fast.cpp -o fast.so
g++ -std=gnu++17 -O3 -fPIC -shared kl2.cpp -o libkl.so
mkdir -p cells
python run.py > run.log
python compare.py
python kl.py 160 >kl160
python kl.py 192 >kl192
python hard.py 256 >kl256
python hard.py 384 >kl384
for p in '160 82' '192 88' '256 98' '384 109' '512 119';do python certify.py $p;done
while read m k L i grp a rest;do python larger.py "$m" "$k" "$L" "$i" "$grp" "$a";done <large_inputs >biglog
python wide.py 768 125
python wide.py 1024 130
python finalize.py
g++ -std=gnu++17 -O3 -fPIC -shared terminal.cpp -o terminal.so
g++ -std=gnu++17 -O3 -fPIC -shared tail_check.cpp -o tailcheck.so
python tail.py >tail.log
python terminal.py 147 >t147
python asym.py
python tail_check.py >tailcheck.log

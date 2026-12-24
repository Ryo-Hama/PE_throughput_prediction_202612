#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
g++ -O3 -shared -fPIC window.cpp -o window.so
python grid.py >grid.log
python parse.py
python allcert.py
python certify.py
python verify.py
python o.py
g++ -O3 scan.cpp -o scan
./scan >scan.log
(cd curve128; g++ -O3 -shared -fPIC window.cpp -o window.so; python run.py; cp partial.csv ..)
python stats.py
python samplecert.py
python sensitivity.py
python dcf.py
python figsens.py
python bands.py
python figs.py
python limits.py
python value.py
cp Bands.pdf f2.pdf f3.pdf f4.pdf f5.pdf f6.pdf f7.pdf ..
python excel.py

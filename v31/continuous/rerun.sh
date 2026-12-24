#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
g++ -O3 -shared -fPIC conv.cpp -o conv.so
g++ -O3 -shared -fPIC bayes.cpp -o liblower.so
g++ -O3 -shared -fPIC joint.cpp -o libstate.so
python continuous.py >progress
python affine.py >aff.log
python oracle.py >oracle.log
python tighter.py >lower.log
python ucert.py >ucert.log
python jcert.py >jcert.log
python audit.py

#!/bin/sh
set -eu
g++ -std=gnu++17 -O3 -shared -fPIC verify.cpp -o verify.so
g++ -std=gnu++17 -O3 -shared -fPIC fixed.cpp -o fixed.so
python validate.py lower >lower.txt
python validate.py upper >upper.txt
python fixed.py >fixed.log
python audit.py

set -eu
export OPENBLAS_NUM_THREADS=1
for src in verify fast second;do g++ -std=gnu++17 -O3 -shared -fPIC "$src.cpp" -o "$src.so";done
mv second.so libsecond.so
python first.py > first.log &
a=$!
python second.py >second.log &
b=$!
python old.py >old.log
python cross.py
wait $a
wait $b
python audit.py

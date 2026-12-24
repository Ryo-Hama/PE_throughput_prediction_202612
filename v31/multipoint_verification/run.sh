set -eu
g++ -std=c++17 -O3 -shared -fPIC independent.cpp -o independent.so
for m in 160 192 256 384;do
 python3 verify.py "$m" > "$m.log"
done
python3 audit.py
python3 compare.py

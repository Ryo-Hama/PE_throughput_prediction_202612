set -eu
export OPENBLAS_NUM_THREADS=1
g++ -O3 -fPIC -shared conv.cpp -o conv.so
g++ -O3 -fPIC -shared joint.cpp -o libstate.so
g++ -O3 -fPIC -shared bayes.cpp -o liblower.so
cp WLAN_bounds.csv before.csv
python replay.py
python audit_ext.py
cmp before.csv WLAN_bounds.csv
echo 'All rows matched'

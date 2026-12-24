#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python -c 'assert __debug__'
sha256sum -c --quiet SHA256SUMS
tmp=$(mktemp -d ../verify.XXXXXXXX)
trap 'rm -rf "$tmp"' EXIT
cp -R . "$tmp/"
cd "$tmp"
compile(){ g++ -std=gnu++17 -O3 -shared -fPIC "$1.cpp" -o "$1.so"; }
(cd continuous; compile conv; python audit.py)
(cd independent; compile verify; python audit.py)
(cd extension; compile conv; python audit_ext.py)
(cd independent_extension; compile verify; python compare.py; python finalize.py; python asym.py)
(cd multipoint_verification; python audit.py; python compare.py)
python sync.py
python check31.py

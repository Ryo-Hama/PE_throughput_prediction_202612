# Throughput prediction in multi-rate WLANs

Research code and numerical data for *Reliability Limits of Throughput Prediction in Multi-Rate WLANs With and Without Connection Counts* by Ryo Hamamoto. This study was conducted independently. WS Solutions Inc. is listed for identification only.

## Reproduce the figures and local checks

Use Python 3 with NumPy, SciPy, Matplotlib and mpmath. Run from the repository root. Noto Sans CJK JP is used for the optional Japanese plot. Work in a copy because scripts overwrite outputs.

```sh
python units.py
python extension.py
python check_local.py
OPENBLAS_NUM_THREADS=1 python finite.py
python plot4.py
g++ -std=c++17 -O3 -frounding-math -ffp-contract=off test/down.cpp -o down
python finite_cert.py
```

Figures 1 and 2 use supplied plotting data (thin.json and bias_curve.csv). Figure 3 uses transition.csv. Table 2 uses units.csv and scales.csv. The local check compares the limiting expression with numerical minimization.

Figure 4 uses difference.csv (120 m minus 132 m, percentage points). The same multinomial draws in finite.csv are used at both offsets. Intervals are marginal. Table 4 uses independent convolution bounds in cert_local.csv. Final fractions are probabilities, percentage columns are rounded. The design varies with population.

## Threshold and cap calculations

Table 1 and Table 3 results are in test/report.csv and test/class.csv. To regenerate intermediate records (computationally intensive), use Linux with IEEE binary64 and dynamic downward rounding. Do not use fast-math. From the root after compiling down:

```sh
cd test
cp ../down .
python fresh.py
python refine.py
python judge.py
```

The repository contains model calculations, not individual station measurements. The numerical bounds depend on the arithmetic assumptions in the paper. ChatGPT assisted with implementation and numerical analysis.

## Revision 12: additional checks

Use a clean copy. All widths are relative half-widths. Benchmarks here used Linux x86-64, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, mpmath 1.3.0 and GCC 14.2.0. Timings are approximate wall times for selected steps, not hardware-independent requirements.

- Run OPENBLAS_NUM_THREADS=1 python fig_inputs.py to rebuild thin.json and bias_curve.csv (about 4 s). Then run extension.py. Figure 1 uses midpoints of numerical bounds, not certified decisions.
- Run OPENBLAS_NUM_THREADS=1 python count.py for Table 5 and all 48 paired cases in count.csv (about 10 s). No association cap. The comparator is the limiting relative-bias optimum, not the nominal Table 1 forecast. The paired standard error is in percentage points and the individual intervals are exact binomial 95% intervals. Zero observed events do not imply zero probability.
- With existing records, test/judge.py takes about 1 s from test/. Building records is separate and may take many minutes. Table 4 takes about 4 s after compilation. Random outputs may vary across library versions.
- The additional wide/ implementation uses fixed-point grid propagation and shares grids and interval arithmetic with the other calculation. Its summary.csv covers the wider cases. The complete reported Table 1 uses test/report.csv, not summary.csv. Equality applies to classifications, not bound endpoints. From wide/ in a fresh copy:

~~~sh
set -e
export OPENBLAS_NUM_THREADS=1
mkdir -p cache
for name in bands weights fast; do g++ -O3 -std=c++17 "$name.cpp" -o "$name"; done
for step in wide refine rest split plus last residual sharp finalsplit verify audit margins cap limits check6; do python "$step.py"; done
~~~

The first nine steps generate caches and may need several GB. With caches present verify and audit together took about 5 s. The repository omits regenerable caches. No formal proof assistant is used.

## Three additional fixed-point runs for Table 1

The previous/ directory contains the separate small-width programs. From the repository root:

~~~sh
set -e
cd previous
g++ -O3 -std=c++17 eight.cpp -o eight
python joint.py
cd experiments
g++ -O3 -std=c++17 eight.cpp -o eight
g++ -O3 -std=c++17 lower.cpp -o lower
python partial.py
python certify.py
~~~

The checks correspond to U120 at 1%, U120 at 0%, and U70 at 1%, respectively. Use test/report.csv for the printed enclosures from the second implementation.

## Revision 13 — run these final steps after the preceding workflow

Run at the repository root in a clean copy. The updated figure commands must come last because earlier plotting scripts also write Figures 1 and 4.

~~~sh
export OPENBLAS_NUM_THREADS=1
g++ -std=c++17 -O3 -frounding-math -ffp-contract=off test/down.cpp -o down
python enclose.py
python robust.py
python stress.py
python panels.py
~~~

- enclose.py writes table3_bounds.csv (both bounds on the two-point quantity, not on the optimal risk), table5_bounds.csv (fixed rule), and box_bounds.csv (specific perturbation witnesses). Fraction columns are probabilities. Display columns are percentages.
- robust.py uses two CPU workers. It checks the whole rate box for a frozen forecast by splitting the scale interval at 20 m. In robust.csv, side -5 denotes [19,20] and +5 denotes [20,21]. A passing size is sufficient, not necessarily minimal. Use verified_k and the larger of the two upper bounds for each row. The integer comparisons and interval checks, not rounded CSV values, determine the result.
- stress.py writes corners.csv (256 rate perturbation vertices then baseline), normal.csv (two normal approximations on a spatial grid) and dcf.csv (conditional saturated contention model, seed 131223). These are sensitivity experiments, not device measurements.
- panels.py writes the final Figures 1 and 4 and diff_ci.csv. The latter uses two 99.5% marginal intervals per point to get at least 99% coverage for each difference separately. It reads finite.csv and thin.json.
- The simulation in count.py uses 10,001 points for the populations reported here. For a consistency argument this mesh must shrink as population grows.

# Throughput prediction in multi-rate WLANs

Research code and numerical data for *Reliability Limits of Throughput Prediction in Multi-Rate WLANs under Spatial Uncertainty: When Do More Stations Help?* by Ryo Hamamoto. This study was conducted independently. WS Solutions Inc. is listed for identification only.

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

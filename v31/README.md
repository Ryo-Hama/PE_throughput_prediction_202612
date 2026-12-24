# Reproducing manuscript revision 31

The reference results are in [analysis](analysis). All inputs for the computer-assisted checks are included. No manuscript, network simulator, external data download or cloud account is needed after installing dependencies. The adjacent historical directories outside v31 use different numbering and model assumptions.

## Setup and quick verification

Start in this directory, in a writable checkout with a writable parent. Tested on Linux x86-64, Python 3.12.16 and GCC 14.2. Use GNU C++17 with 128-bit integer support, coreutils, Python virtual environments, and the Liberation Serif font for rendering. Do not disable assertions. The packages in requirements.txt pin the tested direct dependencies.

```sh
python3 -m venv ../.venv
. ../.venv/bin/activate
python -m pip install -r requirements.txt
sh verify.sh
```

The script checks every path in [SHA256SUMS](SHA256SUMS), copies v31 into a temporary sibling directory, compiles required libraries there and checks stored records. It checks interval coverage and rational inequalities, including the 45 accepted rows of the limiting test. It does not regenerate every endpoint distribution. Expect seconds to a minute. Run this first. All other commands below overwrite working files, so use fresh copies.

## Recalculate the proofs

Each command starts in v31. Run the listed commands separately. Some snapshots keep their original filenames, READMEs and earlier draft numbers so the historical checks can be run without changing the hypotheses. In particular the last three rows below supersede intermediate results, not the other way around.

| Result | Command | Records and interpretation |
|---|---|---|
| Tables 4 and 7, six 128-station minima and fixed predictors | (cd continuous && sh rerun.sh) | [minimax.csv](continuous/minimax.csv), [decision.npz](continuous/decision.npz), [u_rule.txt](continuous/u_rule.txt), [certified.csv](continuous/certified.csv) |
| Second 128-station implementation | (cd independent && sh run.sh) | [independent.csv](independent/independent.csv), [check108.csv](independent/check108.csv) |
| Table 4, remaining 48 cases, first pass | (cd extension && sh rerun.sh) | [WLAN_bounds.csv](extension/WLAN_bounds.csv). Four intervals are still open here. |
| Independent extension, larger groups, first multipoint test and Appendix C | (cd independent_extension && sh build.sh) | [WLAN_recheck.csv](independent_extension/WLAN_recheck.csv), [WLAN_N10.csv](independent_extension/WLAN_N10.csv), [t147](independent_extension/t147), [tail.log](independent_extension/tail.log), [tailcheck.log](independent_extension/tailcheck.log) |
| Table 5, second multipoint exclusion and Pinsker ceiling | (cd multipoint_verification && sh run.sh) | [WLAN_multipoint.csv](multipoint_verification/WLAN_multipoint.csv) and [Pinsker.csv](multipoint_verification/Pinsker.csv). This stage tests one fewer report, not a new upper rule. |
| Table 5, revised upper test at 384 stations and 109 reports | (cd U4 && sh run.sh) | [Two separate verifiers](U4/README.md) use the same [fixed rule](U4/rule.npz). The previous rule is preserved for comparison. |

In a single working copy after those steps run `python sync.py && python check31.py` to audit the revised upper bounds and compare the stored final counts to the component results. This checks the summary rather than regenerating all 54 rows from scratch. The earlier CSV files deliberately retain their old 384-station upper bound. The authoritative summaries are [Full54.csv](analysis/Full54.csv), [WLAN_N10.csv](analysis/WLAN_N10.csv) and [comparison.csv](analysis/comparison.csv) in analysis.

For resource planning, the U4 recomputation took about 79 seconds with five worker processes and a control check in the development environment. The full extension is much heavier. Allow hours for the complete collection on a multicore machine, with several GB of free memory. This is a planning estimate, not a benchmark of every stage. To check only the limiting proof from its records, compile verify.cpp as in the first compile command of independent_extension/build.sh, then run python asym.py inside that directory.

## Numerical experiments and editable figures

```sh
sh analysis/reproduce.sh
```

The numerical run uses the stored proof summaries. It builds two different window libraries in separate directories, runs the known-law calculations, the fixed-rule comparisons and seeded DCF simulations, then writes Bands.pdf, f2.pdf through f7.pdf and WLAN_figures_v31.xlsx here. Allow several minutes or longer depending on the CPU. For display-only regeneration in a working copy with saved data use:

```sh
(cd analysis && python bands.py && python figs.py && python limits.py && python value.py && python excel.py)
```

This shorter command leaves PDFs in analysis. Run limits.py after figs.py to replace the historical Figure 4. Percentages are in percent unless a column explicitly stores a fraction. Use integer comparisons for decisions, not rounded table values.

| Paper | Files in analysis |
|---|---|
| Figure 1, Table 1 | bands.py, bands.json, timing.csv |
| Figure 2, Table 2 | observations.csv, allcert.csv, metrics.csv |
| Figure 3, Table 3 | partial.csv, certificate.csv, reverse.csv |
| Figure 4, Table 4 | Full54.csv, fullgrid.csv |
| Figure 5, Table 5 | WLAN_N10.csv, comparison.csv, Pinsker.csv, U4.csv |
| Table 6, Appendix A | samplecert.csv, known.csv |
| Figure 6, Table 7 | value.csv, survey.csv, certified.csv |
| Figure 7, Table 8 | dcf.py, dcf.csv, seed 270128, 8 million draws per non-census row |
| Table 9 | priors.csv |
| Bibliographic metadata | References.csv |

## Reading the decisions

The lower and upper tests use different observation counts. At each positive minimum the previous budget is excluded. At zero only feasibility is needed. The Pinsker ceiling limits a specific lower-bound expression, not the true risk. For 384 stations and 10% Gaussian uncertainty the two updated upper certificates give 4.953936% and 4.954802%. The original 4.999825% is retained only in the earlier checkpoints. For Theorem 2 the 147 reports are an eventual minimum, not the first group size attaining it. The large sufficient group size in Appendix C is a conservative proof threshold.

Research code by Ryo Hamamoto with AI assistance as described in the repository README. The scripts include no manuscript source, reviewer correspondence or author photograph.

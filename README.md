# Reliability Limits of Distribution-Based Throughput Prediction in Multi-Rate WLANs under Limited Station Information

**Reproduction code and data for manuscript revision 31** · Ryo Hamamoto

Start in [v31](v31/README.md). It contains the numerical experiments, the rules used in the proofs, saved interval certificates, independent checks and an [editable workbook](v31/WLAN_figures_v31.xlsx). The study was conducted independently. The results concern a mathematical service model. They are not measurements of a deployed access point.

The controller observes a fixed random sample of rates from the connected stations. The question is how many reports suffice to predict aggregate throughput within 5% with probability at least 95%. The minimum can rise and then fall with group size. For Gaussian coordinate spread in 18–22 m, 147 is an asymptotic result, not a recommended AP size.

## Quick start

On Linux x86-64 with Python 3.12, GNU g++ and the packages below, run from the repository root in a clean checkout.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r v31/requirements.txt
sh v31/verify.sh
```

This checks the SHA-256 manifest and stored proof records in a temporary copy. It does not rerun all convolutions. See [reproduction instructions](v31/README.md) for full recomputation and the numerical experiments.

| Manuscript result | Direct access |
|---|---|
| Theorem 1, Table 4 | [54 decisions](v31/analysis/Full54.csv) · [128-station rule](v31/continuous/decision.npz) · [square rule](v31/continuous/u_rule.txt) |
| Table 5 | [Multipoint lower bounds](v31/analysis/WLAN_multipoint.csv) · [Pinsker comparison](v31/analysis/Pinsker.csv) · [revised 109-report rule](v31/U4/rule.npz) · [two upper checks](v31/U4/README.md) |
| Larger finite groups | [Gaussian 10% results](v31/analysis/WLAN_N10.csv) |
| Theorem 2, Appendix C | [146-report test](v31/independent_extension/tail.log) · [147-report thresholds](v31/independent_extension/t147) · [audit](v31/independent_extension/asym.py) |
| Contention sensitivity | [DCF simulation](v31/analysis/dcf.py) · [results](v31/analysis/dcf.csv) |

Paths outside v31 containing earlier experiments are retained for provenance. [Earlier instructions](README-pre-v31.md) refer to the earlier manuscript and its numbering. Use the v31 results above for the current paper.

## Research workflow

ChatGPT assisted with research methods, implementation, numerical analysis, drafting, English editing and review. Claude and Gemini assisted with review and revision. No AI service is required to run these programs. Independent implementations check arithmetic and algorithms. They share the model and specified inputs and are not independent authorship or formal proof checking.

## Licensing and citation

The following terms apply by content across v31 and earlier revisions.

| Material | License |
|---|---|
| Program source, build scripts, simulation and verification code | [MIT](LICENSE) |
| Numerical inputs and outputs, saved rules, certificates, figures and Excel workbooks | [CC BY 4.0](LICENSE-DATA.md) |
| Documentation, including READMEs and reproduction instructions | [CC BY 4.0](LICENSE-DATA.md) |

Third-party materials retain their own terms. The two licenses cover separate materials.

Please cite the version you used via [CITATION.cff](CITATION.cff).
For data and documentation, see the [attribution example](LICENSE-DATA.md).

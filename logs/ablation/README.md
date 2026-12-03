# Ablation runs (Section 6.4 of the paper)

Each run solves one canonical cube with the full formula (C1)-(C8), without (C6), or without (C7),
using `code/ablate.py` (CaDiCaL 1.9.5 through PySAT, no proof output, time limit in seconds):
```
cd code
python3 ablate.py CUBE {full|noC6|noC7} LIMIT
```
Environment: a machine different from the certification runs (2 cores of an Intel Xeon at 2.10 GHz, 8 GB RAM,
Linux, Python 3, python-sat 1.9.dev22); two runs in parallel (`xargs -P 2`). Times are therefore
comparable only with each other, not with the certification runs.

- `easy_cubes.log`: first attempt, cubes 201, 171, 129 (limit 600 s). These cubes are solved in
  7-23 s and the differences are within run-to-run noise, so they are not reported in the paper.
- `medium_cubes.log`: cubes 340, 333, 872 (limit 900 s), solved in 302, 455 and 597 s in the
  certification runs. These are Table 4 of the paper.

Commands used:
```
for c in 201 171 129; do for v in full noC6 noC7; do echo "$c $v"; done; done |
  xargs -P 2 -n 2 sh -c 'python3 ablate.py $0 $1 600'  >> easy_cubes.log
for c in 340 333 872; do for v in full noC6 noC7; do echo "$c $v"; done; done |
  xargs -P 2 -n 2 sh -c 'python3 ablate.py $0 $1 900'  >> medium_cubes.log
```
No other ablation runs were made.

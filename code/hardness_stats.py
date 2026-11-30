"""Statistics of Section 6.3 of the paper, computed from the certification records.

usage (from code/): python3 hardness_stats.py ../certificates/certified_*.txt
Needs scipy. Spearman correlations use average ranks for ties.
"""
import glob, itertools, re, statistics, sys
from scipy.stats import spearmanr

vecs = list(itertools.product((1, 0), repeat=3))
cubes = list(itertools.combinations_with_replacement(range(8), 6))

rec = {}
for f in sys.argv[1:] or glob.glob('../certificates/certified_*.txt'):
    for line in open(f):
        m = re.match(r'cube (\d+) VERIFIED .*solve=(\d+)s check=(\d+)s proof=(\d+)B', line)
        if m:
            rec[int(m[1])] = tuple(map(int, m.groups()[1:]))
assert len(rec) == 584, len(rec)

ks = sorted(rec)
solve = [rec[k][0] for k in ks]
check = [rec[k][1] for k in ks]
proof = [rec[k][2] for k in ks]
bits = [sum(sum(vecs[v]) for v in cubes[k]) for k in ks]
all3 = [sum(vecs[v] == (1, 1, 1) for v in cubes[k]) for k in ks]

print('cubes:', len(ks))
print(f'Spearman(solve, proof size)        = {spearmanr(solve, proof)[0]:.3f}')
print(f'Spearman(solve, check time)        = {spearmanr(solve, check)[0]:.3f}')
print(f'Spearman(solve, Helly bits)        = {spearmanr(solve, bits)[0]:.3f}')
print(f'Spearman(solve, members with 111)  = {spearmanr(solve, all3)[0]:.3f}')
print(f'median check/solve ratio           = {statistics.median(c / s for c, s in zip(check, solve)):.2f}')
print(f'proof GB per solve hour            = {sum(proof) / 1e9 / (sum(solve) / 3600):.2f}')
print(f'median solve, <= 5 Helly bits      = {statistics.median(s for s, b in zip(solve, bits) if b <= 5)} s')
print(f'median solve, >= 14 Helly bits     = {statistics.median(s for s, b in zip(solve, bits) if b >= 14)} s')
print('\nFigure 2 data: Helly bits, cubes, median, quartiles of solving time (s)')
for b in range(19):
    xs = sorted(s for s, bb in zip(solve, bits) if bb == b)
    if xs:
        q = statistics.quantiles(xs, n=4) if len(xs) > 1 else [xs[0]] * 3
        print(f'{b:2d} {len(xs):4d} {statistics.median(xs):7.1f} {q[0]:7.1f} {q[2]:7.1f}')
print('\nfive hardest cubes (solve s, Helly vectors of D3..D8):')
for k in sorted(ks, key=lambda k: -rec[k][0])[:5]:
    print(k, rec[k][0], ' '.join(''.join(map(str, vecs[v])) for v in cubes[k]))

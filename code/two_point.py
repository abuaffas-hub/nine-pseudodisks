"""The encoding with (C5) replaced by 'not pierceable by two points' (Section 'Reusing the encoding').

usage: python3 two_point.py 5 6
For each n: (C1)-(C4) and the 4-type table (C3), plus one clause per partition of {0..n-1} into at
most two blocks requiring a non-Helly triple in some block. Prints SAT/UNSAT; for SAT it also checks
(R1)-(R3) for the whole family of the satisfying assignment.
"""
import sys, itertools, time
from encode import Enc, add_four_table
from pysat.solvers import Solver
from arr import analyse


def partitions_k(n, k):
    def rec(i, blocks):
        if i == n:
            yield [list(b) for b in blocks]; return
        for b in blocks:
            b.append(i); yield from rec(i + 1, blocks); b.pop()
        if len(blocks) < k:
            blocks.append([i]); yield from rec(i + 1, blocks); blocks.pop()
    yield from rec(0, [])


for n in map(int, sys.argv[1:]):
    E = Enc(n, pierce=False); add_four_table(E)
    for P in partitions_k(n, 2):
        E.cl.append([-E.H[t] for b in P for t in itertools.combinations(sorted(b), 3)])
    S = Solver(name='cadical195', bootstrap_with=E.cl); t = time.time(); r = S.solve()
    msg = f'n={n}: {"SAT" if r else "UNSAT"} ({time.time() - t:.1f}s)'
    if r:
        msg += f'; (R1)-(R3) for the whole family: {analyse(E.decode(S.get_model()))[0]}'
    print(msg)

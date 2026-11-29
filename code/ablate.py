"""Ablation: solve a cube with the full formula, without (C6), and without (C7). usage: ablate.py CUBE VARIANT LIMIT"""
import sys, time, threading
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from encode import Enc, add_vertex_helly, add_k1
from run_sb import sb
import gen_cnf
from pysat.solvers import Solver
ci, var, lim = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
E=Enc(9); sb(E)
if var!='noC6': add_vertex_helly(E)
if var!='noC7': add_k1(E)
hb={i:[E.H[(0,1,i)],E.H[(0,2,i)],E.H[(1,2,i)]] for i in range(3,9)}
units=[]
for k,vi in enumerate(gen_cnf.cubes[ci]):
    for x,b in zip(hb[3+k], gen_cnf.vecs[vi]): units.append(x if b else -x)
S=Solver(name='cadical195',bootstrap_with=E.cl+[[u] for u in units])
timer=threading.Timer(lim, S.interrupt); timer.start(); t=time.time()
r=S.solve_limited(expect_interrupt=True); dt=time.time()-t; timer.cancel()
print(f'cube {ci} {var}: {"UNSAT" if r is False else ("SAT" if r else "TIMEOUT")} {dt:.1f}s', flush=True)

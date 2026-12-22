"""Validate the existing HMBD primary decision. Optional raw endpoints if recovered."""
from pathlib import Path
from itertools import product
import sys, json
import numpy as np
import pandas as pd
from scipy.stats import rankdata
root=Path(__file__).resolve().parent
p=pd.read_csv(root/'HMBD_primary_printed.csv').iloc[0]
assert p.wins==4 and p.losses==1 and p.ties==3
sec=pd.read_csv(root/'HMBD_secondary_printed.csv')
secondary=sec.loc[sec.endpoint=='worst_family_retention_auc'].iloc[0]
assert p.wins+p.losses==5 and secondary.p_two_sided_exact_secondary==.125
# The primary display truncates the p-value column; the same endpoint's exact p is visible in the secondary table. Both use the unchanged signed-rank algorithm.
assert not bool(p.primary_p_pass) and not bool(p.INDEPENDENT_EXTERNAL_CONFIRMATION)
def rank(d):
    d=np.asarray(d,float);nz=d[np.abs(d)>1e-15]
    if not len(nz): return 1.
    r=rankdata(abs(nz));obs=abs(np.dot(np.sign(nz),r))
    return float(np.mean([abs(np.dot(s,r))>=obs-1e-12 for s in product([-1,1],repeat=len(nz))]))
res={'data_source':'executed primary and same-endpoint secondary printed tables; primary display truncates p column; not raw per-seed endpoint file','mean_delta_displayed':float(p.mean_delta),'bootstrap95_displayed':[float(p.bootstrap95_lo),float(p.bootstrap95_hi)],'p_exact':.125,'n_nonzero':5,'min_possible_p':2/2**5,'criterion':.05,'confirmed':False}
if len(sys.argv)>1:
    d=pd.read_csv(sys.argv[1]);s=[42,123,2026,7,999,314,777,2024]
    q=d.pivot(index='seed',columns='variant',values='worst_family_retention_auc').loc[s]
    diff=(q['G-HSPAIN']-q['LaplacianNorm-CNN']).to_numpy()
    assert rank(diff)==.125 and (diff==0).sum()==3
    rng=np.random.default_rng(260907)
    ci=np.quantile(diff[rng.integers(0,8,size=(50000,8))].mean(1),[.025,.975])
    assert np.isclose(diff.mean(),p.mean_delta,atol=5.1e-7,rtol=0)
    assert np.allclose(ci,[p.bootstrap95_lo,p.bootstrap95_hi],atol=5.1e-7,rtol=0)
    res.update(raw_recomputed=True,delta=float(diff.mean()),ci=ci.tolist())
print(json.dumps(res,indent=2))

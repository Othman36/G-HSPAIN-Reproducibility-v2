"""Exact rational test of the mathematical frontend, NOT a Torch runtime test."""
from fractions import Fraction as F
import json
def lap(x):
    h,w=len(x),len(x[0]);v=[x[i-1][j]+x[i+1][j]+x[i][j-1]+x[i][j+1]-4*x[i][j] for i in range(1,h-1) for j in range(1,w-1)]
    m=sum(abs(a) for a in v)/len(v)
    return [a/(m if m>0 else F(1)) for a in v]
def pf(x,k,alpha=F(3,20)):
    r=k//2;h,w=len(x),len(x[0])
    offsets=[(i,j) for i in range(-r,r+1) for j in range(-r,r+1) if (i,j)<(0,0)]
    d=[[2*x[i][j]-x[i+di][j+dj]-x[i-di][j-dj] for di,dj in offsets] for i in range(r,h-r) for j in range(r,w-r)]
    loc=[sum(abs(a) for a in q)/len(q) for q in d];glob=sum(loc)/len(loc)
    den=[max(l,alpha*glob) for l in loc];safe=[v if v>0 else F(1) for v in den]
    return [[a/s for a in q] for s,q in zip(safe,d)],[l/s for l,s in zip(loc,safe)]
cases={'constant':[[F(1,4) for j in range(9)] for i in range(9)],'planar':[[F(i+j,32) for j in range(9)] for i in range(9)],'nonplanar':[[F((i*j)%13,16) for j in range(9)] for i in range(9)]}
n=0
for name,x in cases.items():
    for a,b,gx,gy in [(F(3,2),F(-1,8),F(1,16),F(-1,32)),(F(1,3),F(2),F(-1,3),F(1,5))]:
        t=[[a*v+b+gx*j+gy*i for j,v in enumerate(row)] for i,row in enumerate(x)]
        assert lap(x)==lap(t),(name,'lap')
        for k in [3,5,7]: assert pf(x,k)==pf(t,k),(name,k)
        n+=1
print(json.dumps({'exact_rational_cases':n,'status':'PASS','scope':'algebraic stencil and scale ratios including exact-zero cases; not floating-point model execution'},indent=2))

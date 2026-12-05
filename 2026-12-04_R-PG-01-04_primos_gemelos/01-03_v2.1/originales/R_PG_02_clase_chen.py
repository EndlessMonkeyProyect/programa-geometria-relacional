#!/usr/bin/env python3
"""R-PG-02 · Chen class per window and the share of twins inside it.
Chen class C10: centres m=6t in (p^2,q^2) with one side prime and the other
prime or a product of two primes, each factor >= n^(1/10) (Chen 1973).
PP = twin pairs (inside C10).  Independent-sides prediction: 1/(1+2 ln 9) = 0.1854.
Prints PP/C by p-band and by gap, and its minimum.  Needs numpy."""
import math, sys, csv
import numpy as np
def primes_upto(n):
    s=np.ones(n+1,bool); s[:2]=False
    for p in range(2,math.isqrt(n)+1):
        if s[p]: s[p*p::p]=False
    return np.nonzero(s)[0].tolist()
ps=primes_upto(200000); nwin=1999; wp=ps[1:nwin+2]; N=wp[-1]**2
spf=np.zeros(N+2,dtype=np.int16)
for r in ps:
    if r*r>N+1: break
    sl=spf[r*r::r]; sl[sl==0]=r
def omega(n):
    n=n.copy(); om=np.zeros(len(n),np.int64); act=n>1
    while act.any():
        idx=np.nonzero(act)[0]; v=n[idx]; f=spf[v].astype(np.int64); pr=f==0
        om[idx]+=1; n[idx[pr]]=1; nz=~pr; n[idx[nz]]=v[nz]//f[nz]; act=n>1
    return om
def side(n):
    """(n prime, n = p1*p2 with both factors >= n^(1/10))"""
    f=spf[n].astype(np.int64); pr=f==0
    f2=np.where(pr,1,f); co=np.where(pr,1,n//f2)
    semi=(~pr)&(spf[co]==0)&(co>1)&(f2.astype(float)>=n.astype(float)**0.1)
    return pr, semi
rows=[]
for i in range(nwin):
    p,q=wp[i],wp[i+1]
    t=np.arange((p*p)//6,(q*q)//6+2,dtype=np.int64); t=t[(6*t-1>p*p)&(6*t+1<q*q)]
    a,b=6*t-1,6*t+1
    pa,ca=side(a); pb,cb=side(b)
    PP=int(np.sum(pa&pb)); C=int(np.sum((pa&(pb|cb))|(pb&(pa|ca))))
    rows.append((p,q-p,PP,C))
out=sys.argv[1] if len(sys.argv)>1 else 'R_PG_02_clase_chen.csv'
with open(out,'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['p','g','gemelos_PP','clase_Chen_C10','PP_sobre_C10']); w.writerows([(p,g,a,c,f'{a/c:.6f}' if c else '') for p,g,a,c in rows])
print('total PP',sum(r[2] for r in rows),' total C10',sum(r[3] for r in rows))
for lo,hi in [(100,1000),(1000,3000),(3000,6000),(6000,10000),(10000,14000),(14000,17400)]:
    v=[a/c for p,g,a,c in rows if lo<=p<hi and c]
    print(f'{lo:5d}-{hi:<6d} mean {np.mean(v):.4f}  min {min(v):.4f}  max {max(v):.4f}')
tl=[r for r in rows if r[0]>=1000]
m=min(tl,key=lambda r:r[2]/r[3]); print('p>=1000 min PP/C %.4f at p=%d g=%d (PP=%d, C=%d)'%(m[2]/m[3],m[0],m[1],m[2],m[3]))
print('windows with C=0:',sum(1 for r in rows if r[3]==0),' with PP=0:',sum(1 for r in rows if r[2]==0))

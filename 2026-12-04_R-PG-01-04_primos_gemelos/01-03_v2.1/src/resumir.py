#!/usr/bin/env python3
"""Compare exact segmented factorization with the two archived datasets."""
import csv, json, math, statistics, sys
from fractions import Fraction
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(path):
    with path.open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
a=read(root/'datos/R_PG_03_chen_exacto.csv'); b=read(root/'originales/R_PG_02_clase_chen.csv'); v=read(root/'datos/R_PG_02_ventanas.csv')
assert len(a)==len(b)==len(v)==1999
rows=[]
for x,y,z in zip(a,b,v):
    p,q,H,T,S,C,F=(int(x[k]) for k in ('p','q','H','PP','PS','C10','firma'))
    assert (p,q-p,T,C)==tuple(int(y[k]) for k in ('p','g','gemelos_PP','clase_Chen_C10'))
    assert (p,q,H,T)==tuple(int(z[k]) for k in ('p','q','H','A'))
    assert T+S==C and T-S==F and C>0 and 0<T<=C<=H
    rows.append((p,q,T,S,C,F))
T=sum(x[2] for x in rows); S=sum(x[3] for x in rows); C=T+S; F=T-S
worst=min(rows,key=lambda x:Fraction(x[2],x[4])); bands=[]
for lo,hi in [(3,100),(100,1000),(1000,3000),(3000,6000),(6000,10000),(10000,14000),(14000,17400)]:
    r=[x for x in rows if lo<=x[0]<hi]; t=sum(x[2] for x in r); c=sum(x[4] for x in r)
    bands.append(dict(lo=lo,hi=hi,windows=len(r),PP=t,C10=c,pooled=t/c,mean=statistics.mean(x[2]/x[4] for x in r),minimum=min(x[2]/x[4] for x in r)))
summary=dict(windows=len(rows),matched_rows=len(rows),PP=T,PS=S,C10=C,signature=F,pooled=T/C,signature_mean=F/C,heuristic=1/(1+2*math.log(9)),minimum=dict(p=worst[0],q=worst[1],PP=worst[2],C10=worst[4],ratio=worst[2]/worst[4]),zero_PP=sum(x[2]==0 for x in rows),zero_C10=sum(x[4]==0 for x in rows),bands=bands)
(root/'datos/R_PG_03_resultados.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8'); print(json.dumps(summary,indent=2))

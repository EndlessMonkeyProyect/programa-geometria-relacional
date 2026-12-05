#!/usr/bin/env python3
"""R-PG-04: primer retorno, frontera cuadrática y certificado finito.
Python 3.10+, biblioteca estándar. No demuestra la cota asintótica.
"""
import csv
from bisect import bisect_right
from math import isqrt, prod
from fractions import Fraction
from pathlib import Path

# Factor primo mínimo; prueba por división independiente más abajo.
N=200_000
spf=list(range(N+1))
for r in range(2,isqrt(N)+1):
    if spf[r]==r:
        for v in range(r*r,N+1,r):
            if spf[v]==v:
                spf[v]=r
ps=[n for n in range(2,N+1) if spf[n]==n]
assert len(ps)>2001

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

rows=[]
for i in range(1,2000):
    p,q=ps[i:i+2]
    # 6t-1 >= q es necesario: todo entero >1 compatible tiene factor mínimo >=q.
    start=(q+6)//6
    t=start
    while True:
        a,b=6*t-1,6*t+1
        assert b<=N
        if spf[a]>p and spf[b]>p:
            break
        t+=1
    # Comprobación independiente de todos los candidatos desde la cota inferior.
    for u in range(start,t):
        assert any((6*u-1)*(6*u+1)%r==0 for r in ps[:i+1] if r>=5)
    assert all((6*t-1)*(6*t+1)%r!=0 for r in ps[:i+1] if r>=5)
    assert 6*t>=q+1
    K=(q*q-1)//6
    cert=t<K
    twin=prime(a) and prime(b)
    assert not cert or twin
    assert (6*t==q+1)==(q%6==5 and prime(q+2))
    # Cota normalizada, comprobada exactamente con la construcción de tres elevaciones.
    if p>=5:
        M=prod(ps[2:i+1]); B=M//p
        good=[h for h in (1,2,3) if (6*h*B)%p not in (1,p-1)]
        assert good and t<=min(good)*B<=3*B
    rows.append((p,q,t,a,b,K,int(cert),int(twin),f'{6*t}/{q*q-1}',int(6*t==q+1)))

out=Path(__file__).with_name('retornos_cierre.csv')
with out.open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['p','q','R','a','b','umbral_K','R_menor_K','par_gemelo','rho_fraccion','retorno_minimo_teorico']); w.writerows(rows)
mx=max(rows,key=lambda z:Fraction(6*z[2],z[1]**2-1))
mn=min(rows,key=lambda z:Fraction(6*z[2],z[1]**2-1))
print('etapas',len(rows),'p inicial/final',rows[0][0],rows[-1][0],'q final',rows[-1][1])
print('retornos bajo umbral',sum(z[6] for z in rows),'pares certificados',sum(z[7] for z in rows),'retornos minimos',sum(z[9] for z in rows))
print('pares distintos',len({(z[3],z[4]) for z in rows}))
print('rho maximo',mx[:6],Fraction(6*mx[2],mx[1]**2-1))
print('rho minimo',mn[:6],Fraction(6*mn[2],mn[1]**2-1))
print('CSV',out.name)

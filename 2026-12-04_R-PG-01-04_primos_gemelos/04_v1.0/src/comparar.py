#!/usr/bin/env python3
"""Cross-check all local return rows against the two historical series."""
import csv, json
from fractions import Fraction
from pathlib import Path
from math import gcd
ROOT=Path(__file__).resolve().parents[1]
def read(p):
    with (ROOT/p).open(newline='') as f: return list(csv.DictReader(f))
a=read('datos/retornos.csv'); b=read('antecedentes/R_PG_02_ventanas.csv'); c=read('antecedentes/R_PG_03_chen_exacto.csv')
assert len(a)==len(b)==len(c)==1999
for x,y,z in zip(a,b,c):
    assert (x['p'],x['q'],x['H'],x['gemelos'])==(y['p'],y['q'],y['H'],y['A'])==(z['p'],z['q'],z['H'],z['PP'])
    assert 0<=int(x['retorno'])<int(x['H'])
    assert int(z['PP'])*2==int(z['C10'])+int(z['firma'])
# Independent enumeration of every phase for the first five complete wheels.
M=1; checked=0
for row in read('datos/ciclos.csv')[:5]:
    p=int(row['p']); M=int(row['M']); C=[t for t in range(M) if gcd(36*t*t-1,M)==1]
    gaps=[v-u for u,v in zip(C,C[1:]+[M])]
    assert len(C)==int(row['clases']) and max(gaps)==int(row['G']) and sum(gaps)==M
    # Distribution of forward delays, computed without relying on gap lengths.
    d=0; delays=[]
    for t in range(M-1,-1,-1):
        d=0 if gcd(36*t*t-1,M)==1 else d+1
        delays.append(d)
    for h in range(1,max(gaps)+1):
        assert sum(d>=h for d in delays)==sum(max(g-h,0) for g in gaps)
        checked+=1
maxr=max(a,key=lambda x:Fraction(int(x['retorno']),int(x['H'])))
maxd=max(a,key=lambda x:int(x['retorno']))
out={'ventanas':len(a),'coincidencias_RPG02_RPG03':len(a),'centros_examinados':sum(int(x['H']) for x in a),'gemelos':sum(int(x['gemelos']) for x in a),'ventanas_sin_retorno':sum(int(x['retorno'])<0 for x in a),'maximo_retorno':maxd,'maxima_fraccion':maxr,'ciclos_completos':len(read('datos/ciclos.csv')),'identidades_distribucion_verificadas':checked}
(ROOT/'datos/resumen.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2,ensure_ascii=False))

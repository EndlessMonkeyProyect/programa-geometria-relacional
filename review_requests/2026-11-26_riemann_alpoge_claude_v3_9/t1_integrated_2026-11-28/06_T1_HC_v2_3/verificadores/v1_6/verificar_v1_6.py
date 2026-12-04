"""Exact rational checks of finite identities in T.1-HC v1.6.
No dependencies beyond Python 3. Numerical table is illustrative, not Arb.
"""
from fractions import Fraction as F
from math import gcd, prod, pi
import json
from pathlib import Path

PRIMES = [2,3,5,7,11,13,17,19]
def mu(n):
    m, v, p = n, 1, 2
    while p*p <= m:
        if m%p == 0:
            m //= p; v = -v
            if m%p == 0: return 0
        p += 1
    return -v if m>1 else v

def divisors(ps):
    ds=[1]
    for p in ps: ds += [p*d for d in ds]
    return sorted(ds)

def weights(ps):
    # W/Z, with Z=zeta(2)
    return {g:F(1,g*g)*prod(F(p*p-1,p*p) for p in ps if g%p) for g in divisors(ps)}

rows=[]; checks=0; P=1; ps=[]
for n,p in enumerate(PRIMES,1):
    old=weights(ps); new=weights(ps+[p]);
    for g,w in old.items():
        assert new[g]==(1-F(1,p*p))*w
        assert new[p*g]==F(1,p*p)*w
        checks+=2
    # Entire-period phase check for the small primorials.
    if P<=210:
        for k in range(1,P+1):
            assert sum(gcd(k+j*P,p*P)==1 for j in range(p))==(p-1)*(gcd(k,P)==1)
            checks+=1
    P*=p; ps.append(p); ds=divisors(ps)
    mult={g:prod(r-1 for r in ps if g%r) for g in ds}
    den=sum(F(mult[g]**2,new[g]) for g in ds)
    lam=F(mult[1],new[1])/den
    assert lam==F(1,2**n*P)
    jz={g:(int(g==1)-lam*mult[g])/new[g] for g in ds}  # j times Z
    assert sum(mult[g]*jz[g] for g in ds)==0
    assert jz[P]==-F(P,2**n)
    # Invert classes exactly and reconstruct.
    cz={d:-sum(mu(d//g)*jz[g] for g in ds if d%g==0) for d in ds}
    assert sum(cz[d]/d for d in ds)==0
    for g in ds:
        assert -sum(cz[d] for d in ds if g%d==0)==jz[g]
        checks+=1
    correction=lam**2*den
    assert correction==prod(F(r,2*(r+1)) for r in ps)
    checks+=5
    Z=pi*pi/6
    rows.append(dict(prime=p,primorial=P,abs_boundary_jump=abs(float(jz[P]))/Z,lower_bound_norm_squared=P/(4**(n+1)*Z**2),min_radial_error=1-1/(float(new[1])*Z)+float(correction)/Z))

# Exact frontier extension, discrete block formula and near-pair identity.
for q in [2,3,5,7,11,17,31,61]:
    C=sum(F(mu(d),d) for d in range(1,q))
    M=[0]
    for k in range(1,10*q+1): M.append(M[-1]+mu(k))
    for k in range(10*q):
        t=F(2*k+1,2)
        frac=lambda x: x-x.numerator//x.denominator
        val=-sum(mu(d)*frac(t/d) for d in range(1,q))+q*C*frac(t/q)
        if k<q: assert val==int(k>=1)
        else:
            B=sum(mu(d)*(k//d) for d in range(1,q))-1-q*C*(k//q)
            assert val-1==B
            assert B==(M[q-1]-q*C)*(k//q)-sum(M[k//j] for j in range(1,k//q+1))
        checks+=1
for a in range(2,50):
    if mu(a)==0: continue
    b=next(k for k in range(a+1,2*a+1) if mu(k))
    for k in range(b):
        t=F(2*k+1,2)
        v=frac(t/a)-F(b,a)*frac(t/b)
        assert v==(-1 if k>=a else 0)
        checks+=1
out={'status':'PASS','exact_checks':checks,'table_precision':'binary64 illustrative values from exact formulas','rows':rows}
Path(__file__).with_name('resultados_v1_6.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(f'PASS: {checks} exact rational checks; eight analytic table rows.')

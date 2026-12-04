"""First-return arithmetic (exact) and finite functional gains (mpmath, diagnostic).
Run: python verify_first_return.py. Requires mpmath for the second part.
Gram formula: Vasyunin, as in T.1-HC dossier, reference [11].
"""
from fractions import Fraction as F
from math import gcd, isqrt
import mpmath as m

def factors(n):
    s=[]; p=2
    while p*p<=n:
        if n%p==0:
            s.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:s.append(n)
    return s

def divs(s):
    d=[1]
    for p in s:d += [p*x for x in d]
    return sorted(d)

seen={2}; order=[2]
print('EXACT FIRST-RETURN CHECKS')
for k in range(1,13):
    fac=factors(2**k-1); new=sorted(set(fac)-seen); old=divs(seen); seen.update(new); order+=new
    assert all(pow(2,k,p)==1 and all(pow(2,j,p)!=1 for j in range(1,k)) and (p-1)%k==0 for p in new)
    assert all(p in seen for p in range(2,k+2) if factors(p)==[p])
    d=divs(seen); blocks={q*x for q in divs(new) if q>1 for x in old}
    assert blocks==set(d)-set(old) and len(d)==len(old)*2**len(new)
    # Exact child-weight bound and one-parent reconstruction, through stage 8 only.
    if k<=8:
        ix={p:i for i,p in enumerate(order)}; children={}
        for x in d[1:]:
            p=max(factors(x),key=ix.get); parent=x//p
            children[parent]=children.get(parent,F(0))+F(1,p*p-1)
        assert all(v<=F(3,4) for v in children.values())
    print(f'k={k:2d} M={2**k-1:4d} factors={fac} new={new}')
print('PASS: exact coverage, first returns, block partition, child bounds (k<=8).')

# The k=4 Mersenne step: old {2,3,7}, new {5}. 16x16 Gram.
def evaluate(dps):
    m.mp.dps=dps
    from functools import lru_cache
    @lru_cache(None)
    def V(h,k):
        if k==1:return m.mpf(0)
        return m.fsum(m.mpf(2*((j*h)%k)-k)/k*m.cot(m.pi*j/k) for j in range(1,(k-1)//2+1))
    @lru_cache(None)
    def gram(a,b):
        g=gcd(a,b); h,k=sorted((a//g,b//g)); h0=m.mpf(h); k0=m.mpf(k)
        return (((m.log(2*m.pi)-m.euler)/2)*(1/h0+1/k0)+(k-h)/(2*h0*k0)*m.log(h0/k0)-m.pi/(2*h0*k0)*(V(h%k,k)+V(k%h,h)))/g
    def ip(d):return (m.log(d)+1-m.euler)/d
    def q(D):
        G=m.matrix([[gram(a,b) for b in D] for a in D]); v=m.matrix([ip(a) for a in D]); return 1-(v.T*m.lu_solve(G,v))[0]
    old=divs([2,3,7]); new=[5*d for d in old]; q0=q(old); q1=q(old+new)
    rows=[(d,(q0-q(old+[d]))/q0) for d in new]
    def route(seq):
        D=old[:]; r=[]; prev=q0
        for d in seq:
            D.append(d); nxt=q(D); r.append((prev-nxt)/q0); prev=nxt
        return r,prev
    a,qa=route(new); b,qb=route([15,5]+[d for d in new if d not in (5,15)])
    assert abs(qa-q1)<m.mpf(10)**(-dps+8) and abs(qb-q1)<m.mpf(10)**(-dps+8)
    return [q0,q1]+[x[1] for x in rows]+a+b+[(q(old+[5])-q(old+[5,d]))/q0 for d in new if d!=5]
low=evaluate(45); high=evaluate(80)
assert max(abs(a-b) for a,b in zip(low,high))<m.mpf('1e-35')
q0,q1=high[:2]; print('\nFUNCTIONAL DIAGNOSTIC: k=4; old primes {2,3,7}, new prime 5')
print('Q_old=',m.nstr(q0,14),' Q_new=',m.nstr(q1,14))
print('Single-reference fractional recovery of Q_old:')
for d,v in zip([5*d for d in divs([2,3,7])],high[2:10]): print(d,m.nstr(v,12))
print('Total block recovery=',m.nstr((q0-q1)/q0,12))
print('Order A: 5,10,15,30,35,70,105,210; marginal fractions:',', '.join(m.nstr(v,10) for v in high[10:18]))
print('Order B: 15,5,10,30,35,70,105,210; marginal fractions:',', '.join(m.nstr(v,10) for v in high[18:26]))
print('After 5, additional recovery (fractions of Q_old), evaluated separately:')
for d,v in zip([10,15,30,35,70,105,210],high[26:]): print(d,m.nstr(v,12))
print('PASS: 45/80-digit agreement and telescoping to identical endpoint; not an interval certificate.')

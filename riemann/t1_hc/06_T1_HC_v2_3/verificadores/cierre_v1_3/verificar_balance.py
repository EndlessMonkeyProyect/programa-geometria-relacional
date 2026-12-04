"""Exact small cases and numerical checks for the collective balance, T.1-HC v1.3.
Python 3 + numpy. No asymptotic or interval certification is implied.
"""
from fractions import Fraction as F
import numpy as np

# For integer X the integral on [X,2X] is the sum over integer unit cells.
def exact(X):
    primes = [p for p in range(2,2*X+1) if all(p%d for d in range(2,int(p**.5)+1))]
    m = [F(0)] + [F(1)]*(2*X)
    total = F(0)
    for p in primes:
        A = sum(m[k]**2 for k in range(X,2*X))
        S = sum(m[k//p]**2 for k in range(X,2*X))
        B = sum(m[k]*m[k//p] for k in range(X,2*X))
        new = [m[k]-m[k//p]/p for k in range(2*X+1)]
        A1 = sum(new[k]**2 for k in range(X,2*X))
        assert A1 == A+S/p**2-2*B/p
        assert (A1 < A) == (2*B > S/p)
        total += (2*B-S/p)/p
        m = new
    # independently compute Mobius by divisor recursion
    mu = [0,1] + [0]*(2*X-1)
    for k in range(2,2*X+1):
        mu[k] = -sum(mu[d] for d in range(1,k) if k%d==0)
    direct = [F(0)]
    for k in range(1,2*X+1): direct.append(direct[-1]+F(mu[k],k))
    assert m==direct
    assert sum(m[k]**2 for k in range(X,2*X)) == X-total
    return len(primes)

count=sum(exact(X) for X in range(2,31))
print(f'Exact rational checks: {count} prime transitions over X=2..30; all passed.')

X=10000; N=2*X
isprime=np.ones(N+1,dtype=bool); isprime[:2]=False
for p in range(2,int(N**.5)+1):
    if isprime[p]: isprime[p*p::p]=False
primes=np.flatnonzero(isprime)
k=np.arange(N+1)
m=np.ones(N+1); m[0]=0
initial=float(X); balance=0.; max_error=0.; increases=0
for p in primes:
    before=m[X:N]; shifted=m[k[X:N]//p]
    A=float(before@before); S=float(shifted@shifted); B=float(before@shifted)
    change=S/p**2-2*B/p
    m1=m-m[k//p]/p
    A1=float(m1[X:N]@m1[X:N]); max_error=max(max_error,abs(A1-A-change))
    balance-=change; increases+=A1>A+1e-10
    if p==137:
        print(f'p=137: before={A:.12f}, after={A1:.12f}, change={A1-A:.12f}')
        print(f'  2B={2*B:.12f}; A_n(X/p)={S/p:.12f}')
        assert A1>A and 2*B<S/p
    m=m1
final=float(m[X:N]@m[X:N]); discrepancy=abs(final-(initial-balance))
assert max_error<1e-8 and discrepancy<1e-7
print(f'X={X}: transitions={len(primes)}, local increases (>1e-10)={increases}')
print(f'final={final:.15g}; X-balance={initial-balance:.15g}')
print(f'max step discrepancy={max_error:.3g}; telescoping discrepancy={discrepancy:.3g}')
print('Floating-point diagnostics, not rigorous interval bounds.')

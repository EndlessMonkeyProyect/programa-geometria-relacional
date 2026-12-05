"""Control finito de recurrencia y fronteras R–PG–04."""
from math import gcd, isqrt
from itertools import pairwise
from bisect import bisect_left


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

M, C = 1, [0]
print('p q M clases G H gemelos retorno')
for p, q in [(3,5),(5,7),(7,11),(11,13),(13,17),(17,19),(19,23)]:
    assert prime(p) and prime(q) and not any(map(prime, range(p+1,q)))
    if p > 3:
        old = len(C)
        C = sorted(t+h*M for h in range(p) for t in C if (6*(t+h*M)) % p not in (1,p-1))
        M *= p
        assert len(C) == old*(p-2)
    assert C[0] == 0 and all(gcd((6*t-1)*(6*t+1),M)==1 for t in C)
    G = max(b-a for a,b in pairwise(C+[C[0]+M]))
    a, b = (p*p+1)//6+1, (q*q-2)//6
    H = max(0,b-a+1)
    A = sum(gcd((6*t-1)*(6*t+1),M)==1 for t in range(a,b+1))
    T = sum(prime(6*t-1) and prime(6*t+1) for t in range(a,b+1))
    assert A == T
    z = a % M
    i = bisect_left(C,z)
    d = (C[i] if i<len(C) else C[0]+M)-z
    assert (d<H) == (T>0)
    assert H<G or T>0
    print(p,q,M,len(C),G,H,T,d)

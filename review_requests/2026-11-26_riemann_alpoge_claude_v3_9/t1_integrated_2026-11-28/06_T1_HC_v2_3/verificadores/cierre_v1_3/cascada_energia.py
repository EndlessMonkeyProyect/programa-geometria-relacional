"""Energía de la cascada del espejo en el bloque [X,2X].
A_n(X) = int_X^{2X} m_n(t)^2 dt, con m_n(x) = sum_{d|P_n, d<=x} mu(d)/d.
m_n es constante en cada [k,k+1), luego A_n(X) = sum_{k=X}^{2X-1} m_n(k)^2 (X entero).
Uso: python3 cascada_energia.py X [--mp]   (--mp: contraste con mpmath a 40 dígitos)"""
import sys, numpy as np
X=int(sys.argv[1]); N=2*X; MP='--mp' in sys.argv
mu=np.ones(N+1,dtype=np.int64); gpf=np.ones(N+1,dtype=np.int64)
isp=np.ones(N+1,bool); isp[:2]=False; primes=[]
for p in range(2,N+1):
    if isp[p]:
        primes.append(p); isp[2*p::p]=False
        mu[p::p]*=-1; mu[p*p::p*p]=0; gpf[p::p]=p      # gpf: mayor factor primo
mu[0]=0
d=np.arange(N+1)
def energia(pmax):
    sel=(mu!=0)&(gpf<=pmax); sel[0]=False
    w=np.where(sel, mu/np.maximum(d,1), 0.0)
    m=np.cumsum(w)
    return float(np.sum(m[X:2*X]**2)), sel
r2=int((2*X)**0.5); pr2=max(q for q in primes if q<=r2)
filas=[2,3,5,11,29,97,pr2,primes[-1]]
delta={}; dl=1.0
for q in primes:
    dl*=1-1/q; delta[q]=dl
print(f"X = {X}")
print(f"{'p_n':>8} {'A_n(X)':>14} {'X*delta_n^2':>14}")
for q in filas:
    a,sel=energia(q); print(f"{q:8d} {a:14.6f} {X*delta[q]**2:14.6f}")
if MP:
    import mpmath as mp; mp.mp.dps=40
    s=mp.mpf(0); tot=mp.mpf(0)
    for k in range(1,2*X):
        if mu[k]!=0: s+=mp.mpf(int(mu[k]))/k
        if k>=X: tot+=s*s
    print("contraste mpmath (40 dígitos), A(X) final =", mp.nstr(tot,15))

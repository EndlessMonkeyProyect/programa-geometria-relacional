#!/usr/bin/env python3
"""R-PG-02: exact integer certificate, Python standard library only."""
import argparse, csv, json, math
from pathlib import Path

def primes_upto(n):
    a=bytearray(b'\1')*(n+1); a[:2]=b'\0\0'
    for p in range(2,math.isqrt(n)+1):
        if a[p]: a[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]

def window(p,q,refs):
    lo=(p*p+1)//6+1; hi=(q*q-2)//6
    H=max(0,hi-lo+1); a=bytearray(b'\1')*H; A=H
    P=B=1; S=0; signed=0; adverse=0
    for r in refs:
        inv=pow(6,-1,r); L=0
        for residue in (inv,(-inv)%r):
            start=(residue-lo)%r
            if start<H:
                length=(H-1-start)//r+1
                L+=a[start::r].count(1)
                a[start::r]=b'\0'*length
        z=r*L-2*A; A-=L
        S=(r-2)*S+max(0,z)*P
        signed=(r-2)*signed+z*P
        adverse+=z>0
        P*=r; B*=r-2
    assert A*P==H*B-signed
    # Independent ordinary segmented sieve over the entire square interval.
    left=p*p+1; right=q*q-1
    b=bytearray(b'\1')*(right-left+1)
    for r in (2,3,*refs):
        start=max(r*r,((left+r-1)//r)*r)-left
        if start<len(b): b[start::r]=b'\0'*((len(b)-1-start)//r+1)
    actual=[m for m in range(left+1,right) if b[m-1-left] and b[m+1-left]]
    assert actual==[6*(lo+i) for i,x in enumerate(a) if x]
    return H,A,S,B,adverse

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--windows',type=int,default=1999); ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent); args=ap.parse_args()
    n=32
    while len(ps:=primes_upto(n))<args.windows+2: n*=2
    args.out.mkdir(parents=True,exist_ok=True)
    rows=[]; maxS=0; maxHB=1; worst=None; fails=zero=trans=total=0; first_adverse=None
    for i in range(1,args.windows+1):
        p,q=ps[i:i+2]; refs=ps[2:i+1]; H,A,S,B,adverse=window(p,q,refs)
        denom=H*B; passed=S<denom
        if S*maxHB>maxS*denom: maxS,maxHB,worst=S,denom,(p,q)
        fails+=not passed; zero+=A==0; trans+=len(refs); total+=A
        if adverse and first_adverse is None: first_adverse=(p,q)
        rows.append((p,q,H,A,len(refs),adverse,format(S/denom,'.12f'),int(passed)))
    with (args.out/'R_PG_02_ventanas.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['p','q','H','A','transiciones','excesos_positivos','Eplus_sobre_H_aprox','criterio_exacto']); w.writerows(rows)
    result=dict(windows=args.windows,first_p=ps[1],last_q=ps[args.windows+1],transitions=trans,twin_pairs=total,zero_windows=zero,criterion_failures=fails,worst_window=worst,worst_ratio=maxS/maxHB,first_adverse=first_adverse)
    (args.out/'R_PG_02_resultados.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8'); print(json.dumps(result,indent=2))
if __name__=='__main__': main()

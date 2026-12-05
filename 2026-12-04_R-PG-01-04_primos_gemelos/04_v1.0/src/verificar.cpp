// R-PG-04: exact cyclic gaps and local return in consecutive prime-square windows.
// Build: g++ -O3 -std=c++17 src/verificar.cpp -o verificar
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll=long long;
int inv6(int p){for(int i=1;i<p;i++) if(6*i%p==1)return i;abort();}
int main(){
 vector<bool> s(17400,true); s[0]=s[1]=false;
 for(int i=2;i*i<(int)s.size();i++)if(s[i])for(int j=i*i;j<(int)s.size();j+=i)s[j]=false;
 vector<int> ps;for(int i=3;i<(int)s.size();i++)if(s[i])ps.push_back(i);
 assert(ps[1999]==17393);
 ofstream f("datos/ciclos.csv"); f<<"p,M,clases,G,suma_g,reflexion\n";
 vector<int> C{0}; ll M=1;
 for(int p:ps){if(p>23)break;if(p>3){vector<int> N; N.reserve(C.size()*(p-2));int z=inv6(p);for(int h=0;h<p;h++)for(int t:C){ll u=t+h*M; if(u%p!=z&&u%p!=p-z)N.push_back((int)u);}assert(N.size()==C.size()*(p-2)); C.swap(N);M*=p;}
 ll G=0,sg=0; for(size_t i=0;i<C.size();i++){ll g=(i+1<C.size()?C[i+1]:M)-C[i];G=max(G,g);sg+=g;if(i>0)assert(C[i]+C[C.size()-i]==M);}assert(sg==M);
 f<<p<<','<<M<<','<<C.size()<<','<<G<<','<<sg<<",1\n";}
 ofstream w("datos/retornos.csv"); w<<"p,q,a,b,H,retorno,ultimo_retorno,gemelos,max_salto_interior\n";
 vector<int> inv(ps.size());for(size_t j=1;j<ps.size();j++)inv[j]=inv6(ps[j]);
 ll total=0, maxd=0; int maxp=0,zero=0;double maxratio=0;int maxrp=0;
 for(int i=0;i<1999;i++){
 ll p=ps[i],q=ps[i+1],a=(p*p+1)/6+1,b=(q*q-2)/6,H=b-a+1;assert(H>0);
 vector<uint8_t> ok(H,1);
 for(int j=1;j<=i;j++){int r=ps[j],z=inv[j]; for(int x:{z,r-z}){ll start=(x-a%r+r)%r;for(ll k=start;k<H;k+=r)ok[k]=0;}}
 ll first=-1,last=-1,n=0,g=0;for(ll k=0;k<H;k++)if(ok[k]){if(first<0)first=k;if(last>=0)g=max(g,k-last);last=k;n++;}
 if(first<0)zero++;else{if(first>maxd){maxd=first;maxp=p;}if(double(first)/H>maxratio){maxratio=double(first)/H;maxrp=p;}}total+=n;
 w<<p<<','<<q<<','<<a<<','<<b<<','<<H<<','<<first<<','<<(last<0?-1:H-1-last)<<','<<n<<','<<g<<'\n';}
 cout<<"Ventanas: 1999; total gemelos: "<<total<<"; sin retorno: "<<zero<<"; mayor retorno: "<<maxd<<" (p="<<maxp<<"); mayor fraccion: "<<maxratio<<" (p="<<maxrp<<")\n";
}

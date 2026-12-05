// C++17: factorizacion segmentada, umbral entero exacto.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
vector<int> primes(int n){vector<bool> s(n+1,true);s[0]=s[1]=false;for(int p=2;p<=n/p;++p)if(s[p])for(int k=p*p;k<=n;k+=p)s[k]=false;vector<int> a;for(int i=2;i<=n;++i)if(s[i])a.push_back(i);return a;}
// a^10 >= n, without overflow.
bool threshold(int64_t a,int64_t n){int64_t z=1;for(int i=0;i<10;++i){if(z>(n-1)/a)return true;z*=a;}return z>=n;}
int main(int argc,char** argv){int W=argc>1?stoi(argv[1]):1999;int lim=32;vector<int> ps;while((int)(ps=primes(lim)).size()<W+2)lim*=2;ofstream out(argc>2?argv[2]:"R_PG_03_chen_exacto.csv");if(!out||W<1)return 1;out<<"p,q,H,PP,PS,C10,firma\n";int64_t totals=0,totalc=0;for(int i=1;i<=W;++i){int p=ps[i],q=ps[i+1];int64_t lo=int64_t(p)*p+1,hi=int64_t(q)*q-1;vector<int> spf(hi-lo+1);vector<int64_t> rem(spf.size());vector<uint8_t> omega(spf.size());for(size_t j=0;j<rem.size();++j)rem[j]=lo+j;
for(int j=0;j<=i;++j){int64_t r=ps[j];for(int64_t v=((lo+r-1)/r)*r;v<=hi;v+=r){size_t k=v-lo;if(!spf[k])spf[k]=r;while(rem[k]%r==0){rem[k]/=r;++omega[k];}}}
for(size_t j=0;j<rem.size();++j)if(rem[j]>1)++omega[j];
auto side=[&](int64_t n){size_t k=n-lo;if(omega[k]==1)return 1;if(omega[k]==2&&spf[k]>0&&threshold(spf[k],n))return 2;return 0;};
int64_t H=0,T=0,S=0;for(int64_t t=(int64_t(p)*p+1)/6+1;6*t+1<int64_t(q)*q;++t){++H;int a=side(6*t-1),b=side(6*t+1);T+=a==1&&b==1;S+=(a==1&&b==2)||(a==2&&b==1);}out<<p<<','<<q<<','<<H<<','<<T<<','<<S<<','<<T+S<<','<<T-S<<'\n';totals+=T;totalc+=T+S;}cerr<<"windows="<<W<<" PP="<<totals<<" C10="<<totalc<<'\n';}

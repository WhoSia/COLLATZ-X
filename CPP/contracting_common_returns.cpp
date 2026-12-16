#include <array>
#include <cstdint>
#include <iostream>
#include <cassert>
using U=uint64_t;
int main(){constexpr int H=24;const U N=1ull<<H;std::array<U,H+1> ret3{},ret4{},exp3{},exp4{};std::array<U,H+1> p3{};p3[0]=1;for(int i=1;i<=H;i++)p3[i]=3*p3[i-1];
for(U q=1;q<2*N;q+=2){std::array<U,4> x{q,5*q,7*q,35*q};std::array<int,4> c{};bool done3=false,done4=false;for(int t=1;t<=H;t++){for(int j=0;j<4;j++){U p=x[j]&1;c[j]+=p;x[j]=(p?3*x[j]+1:x[j])>>1;}if(!(x[0]&1)||c[0]!=c[1]||c[0]!=c[2]||x[1]!=5*x[0]||x[2]!=7*x[0])continue;
if(!done3){++ret3[t];if(p3[c[0]]>(1ull<<t)){if(!exp3[t])std::cout<<"exp3 t="<<t<<" r="<<c[0]<<" q="<<q<<" y="<<x[0]<<"\n"; ++exp3[t];}done3=true;}
if(c[0]==c[3]&&x[3]==35*x[0]){++ret4[t];if(p3[c[0]]>(1ull<<t)){if(!exp4[t])std::cout<<"exp4 t="<<t<<" r="<<c[0]<<" q="<<q<<" y="<<x[0]<<"\n";++exp4[t];}done4=true;}if(done3&&done4)break;}}
for(int t=1;t<=H;t++)if(ret3[t]||ret4[t]){U d=1ull<<(H-t);assert(ret3[t]%d==0&&ret4[t]%d==0&&exp3[t]%d==0&&exp4[t]%d==0);std::cout<<t<<" "<<ret3[t]/d<<" "<<exp3[t]/d<<" "<<ret4[t]/d<<" "<<exp4[t]/d<<"\n";}}

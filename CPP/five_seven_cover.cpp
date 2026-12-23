#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <cassert>
// Each pair represents x + k*h for all k >= 0.
using I=unsigned __int128;
struct A {I x,h;};
A step(A a){assert(a.h%2==0);return a.x%2?A{(3*a.x+1)/2,3*a.h/2}:A{a.x/2,a.h/2};}
A mul(A a,int m){return {m*a.x,m*a.h};}
bool inv(A a,int e,A&b){
 if(a.h%9 || (a.x<<e)%3!=1)return false;
 b={((a.x<<e)-1)/3,(a.h<<e)/3};return b.x%3!=0;
}
bool below(A a,A n){return a.x<n.x && a.h<=n.h;}
bool down(A a,A n){
 for(;;){
 A b=a;
 do {if(below(b,n))return true;}while(inv(b,1,b));
 if(a.h%2)return false;
 a=step(a);
 }
}
// Bound search effort per root. Exhaustion leaves unresolved mass.
thread_local long left, covered;
bool extend(A a,A n,int budget,int links);
bool pairtest(A a,A n,int budget,int links){
 if(--left<0)return false;
 if(below(a,n)||(down(mul(a,7),n)&&down(mul(a,5),n)))return true;
 if(links && ((down(mul(a,5),n)&&extend(mul(a,7),n,8,links-1)) ||
               (down(mul(a,7),n)&&extend(mul(a,5),n,8,links-1))))return true;
 if(a.h%9==0)for(int e=1;e<=budget;e++){
 A b;if(inv(a,e,b)&&pairtest(b,n,budget-e,links))return true;
 }
 return false;
}
bool extend(A a,A n,int budget,int links){
 if(left<=0)return false;
 if(down(a,n))return true;
 for(;;){
 if(pairtest(a,n,budget,links))return true;
 if(a.h%2)return false;
 a=step(a);
 }
}
std::atomic<long> cnt[24][20],bad;
void visit(A n,int b,int t){
 if(left<=0)return;
 int l=8;
 if(extend(n,n,l,0) || (b>=8 && extend(n,n,7,1)) ||
    (b>=10 && extend(n,n,15,0)) ||
    (b>=11 && extend(n,n,12,1)) ||
    (b>=13 && extend(n,n,12,2)) ||
    (b==14 && (extend(n,n,20,1)||extend(n,n,13,3)))){cnt[b][t]++;covered+=8707129344L/n.h;return;}
 if(b==14&&t==12){++bad;printf("bad %ld\n",(long)n.x);return;}
 int r=(b<=t+1 || t==12)?2:3;
 for(int i=0;i<r;i++)visit({n.x+i*n.h,n.h*r},b+(r==2),t+(r==3));
}
int main(int argc,char** argv){
 const long limit=argc>1?std::atol(argv[1]):10000;
 if(limit<1)return 4;
 for(long x=1;x<1000;++x){
   I y=x;
   for(int i=0;i<1000 && y!=1;i++){
     if(y>1000000000)return 2;
     y=y%2?(3*y+1)/2:y/2;
   }
   if(y!=1)return 3;
 }
 A b;
 assert(!inv({5,3},1,b) && !inv({5,9},1,b));
 assert(!below({1,12},{7,6}));

#pragma omp parallel for schedule(dynamic)
 for(long x=1003;x<1000+64*243;x+=4)if(x%3){
   left=limit;
   covered=0;
   visit({I(x),64*243},6,5);
   printf("root %ld %ld\n",x,covered);
   fflush(stdout);
 }
 for(int i=0;i<24;i++)for(int j=0;j<20;j++)if(cnt[i][j])printf("%d %d %ld\n",i,j,cnt[i][j].load());
 long mass=0;
 for(int i=6;i<=14;i++)for(int j=5;j<=12;j++){
   long weight=1L<<(14-i);
   for(int k=j;k<12;k++)weight*=3;
   mass+=weight*cnt[i][j].load();
 }
 printf("mass=%ld bad=%ld\n",mass,bad.load());
 return bad.load()!=0 || mass!=8707129344L/6;
}

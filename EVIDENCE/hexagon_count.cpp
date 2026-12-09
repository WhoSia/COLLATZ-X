#include <boost/multiprecision/cpp_int.hpp>
#include <algorithm>
#include <iostream>
#include <vector>
using boost::multiprecision::cpp_int;
int main(){
 // Grid stores 8 times the rational V, so every grid value is integral.
 std::vector<long long> grid; for(int e=3;e<=23;e++) for(int h=64;h<=127;h++) grid.push_back((long long)h<<(e-3));
 int N=grid.size(), K=38; std::vector<int> odd(N+1,N),even(N+1,N);
 auto up=[&](long long x){return int(std::lower_bound(grid.begin(),grid.end(),x)-grid.begin());};
 for(int i=0;i<N;i++){odd[i]=up((3*(grid[i]+8)+1)/2);even[i]=grid[i]<128?-1:up((grid[i]+1)/2);}
 std::vector<cpp_int> a((N+1)*K),b(a.size());a[odd[0]*K]=1;cpp_int sum=0;
 for(int m=1;m<=1000;m++){
  cpp_int c=0;for(int i=0;i<=N;i++)c+=a[i*K+37];
  if(m>=61)sum+=(c<<(1000-m));
  if(m==61||m==62||m==100)std::cout<<m<<" "<<c<<"\n";
  if(m==1000)break;std::fill(b.begin(),b.end(),0);
  for(int i=0;i<=N;i++)for(int k=0;k<K;k++){auto &x=a[i*K+k];if(x==0)continue;if(even[i]>=0)b[even[i]*K+k]+=x;b[odd[i]*K+std::min(k+1,K-1)]+=x;}a.swap(b);
 }
 cpp_int cap=cpp_int(3)<<995;std::cout<<"numerator "<<sum<<"\ndenominator 2^1000\npasses "<<(sum<cap)<<"\n";return sum<cap?0:1;
}

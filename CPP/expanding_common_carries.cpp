// Exhaust exact proper-clock subsets for possible noncontracting forward common returns.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using U=std::uint64_t;
int main(){constexpr int H=24;std::array<U,H+1> p3{};p3[0]=1;for(int i=1;i<=H;++i)p3[i]=3*p3[i-1];
auto legal=[&](U B,int r,int t){int s=0;for(int k=r-1;k>0;--k){if(B<=p3[k])return false;U d=B-p3[k];if(d&1)return false;int e=__builtin_ctzll(d);s+=e;if(s>=t)return false;B=d>>e;}return B==1;};
U checked=0, all=0,common=0;for(int t=1;t<=H;++t){U tests=0, hits=0;for(U mask=0;mask<(1ull<<(t-1));++mask){++all;int r=1+__builtin_popcountll(mask);if(p3[r]<(1ull<<t))continue;++checked;++tests;U B=p3[r-1];int j=r-2;U bits=mask;while(bits){int k=__builtin_ctzll(bits);B+=p3[j--]*(1ull<<(k+1));bits&=bits-1;}assert(j==-1);assert(legal(B,r,t));if(legal(5*B,r,t)&&legal(7*B,r,t)){++hits;++common;std::cout<<"HIT t="<<t<<" r="<<r<<" B="<<B<<'\n';}}std::cout<<t<<" near-critical masks="<<tests<<" common="<<hits<<'\n';}std::cout<<"total="<<all<<" expanding masks="<<checked<<" common="<<common<<'\n';assert(common==0);}

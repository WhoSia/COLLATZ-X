#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using U = std::uint64_t;

int main() {
    constexpr unsigned H=22;
    const U N=U(1)<<H;
    const std::array<U,4> m{1,5,7,35};
    std::vector<U> counts(H+1);
    U survivors=0;
    for (U q=1;q<2*N;q+=2) {
        std::array<U,4> x{q,5*q,7*q,35*q};
        std::array<unsigned,4> k{};
        bool hit=false;
        for (unsigned t=1;t<=H;++t) {
            for (unsigned j=0;j<4;++j) {
                const U p=x[j]&1;
                k[j]+=p;
                x[j]=(p ? 3*x[j]+1 : x[j])>>1;
            }
            bool yes=(x[0]&1)!=0;
            for (unsigned j=1;j<4 && yes;++j)
                yes=k[j]==k[0] && x[j]==m[j]*x[0];
            if (yes) {++counts[t];hit=true;break;}
        }
        survivors+=!hit;
    }
    U total=0;
    for (unsigned t=1;t<=H;++t) {
        total+=counts[t];
        // The first-return event through t is a union of odd cylinders mod 2^(t+1).
        assert(counts[t]%(U(1)<<(H-t))==0);
        if(counts[t]) std::cout<<"t="<<t<<" new="<<counts[t]<<" cylinders="<<(counts[t]>>(H-t))<<"/"<<(U(1)<<t)<<" cumulative="<<total<<"/"<<N<<'\n';
    }
    assert(total+survivors==N);
    std::cout<<"first returns <= "<<H<<": "<<total<<"/"<<N<<"; survivors="<<survivors<<'\n';
    std::cout<<"Finite Haar cylinders only; no assertion of infinite nonreturn probability.\n";
}

// Second, independent 5/7 cover search with direct two-arm certificates
// (Claude, 2026-12-23). Same rules as PYTHON/five_seven_direct_cover.py,
// written from 343v1 §§1-2 and the Soundness section of
// RESEARCH/FIVE_SEVEN_ADAPTIVE_COVER.md, without reading CPP/five_seven_cover.cpp.
//
// Class: N = a + b k, k >= 0, a odd unit, 3 | b. Certificates
//   ORD  : forward prefix of N reaches a'+b'k with a'<a, b'<=b (b even before each step)
//   PAIR : inverse word e_1..e_r gives a unit q in N's component; 5q and 7q both
//          reach units below N. Uses the external 343v1 implication.
// Unresolved classes split by 2 or 3 up to modulus 2^P2 3^P3.
// Usage: dc lo hi [P2 P3 EMAX RMAX [certfile]] ; certfile gets a preorder tree
// (R root, S2/S3 split, O t ordinary, P e1,..,er t5 t7 pair, F unresolved); prints one line per root and a summary.
// Arithmetic: unsigned __int128 with an explicit overflow guard (fails closed).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
typedef unsigned __int128 u128;
static int P2 = 14, P3 = 12, EMAX = 8, RMAX = 5, ARMCAP = 160;
static const u128 LIM = ((u128)1) << 120;
static long long n_ord, n_pair, n_fail, n_ovf;
static FILE* out = nullptr;
static int wbuf[64], wlen, ct5, ct7;
static uint64_t digest = 1469598103934665603ULL;
static void mix(uint64_t x) { digest ^= x; digest *= 1099511628211ULL; }

// returns steps >=0 on descent, -2 parity block, -1 cap/overflow
static int fwd(u128 a, u128 b, u128 A, u128 B, int cap) {
    for (int t = 0; t <= cap; t++) {
        if (a < A && b <= B) return t;
        if (b & 1) return -2;
        if (a > LIM || b > LIM) { n_ovf++; return -1; }
        if (a & 1) { a = (3 * a + 1) / 2; b = 3 * b / 2; }
        else { a /= 2; b /= 2; }
    }
    return -1;
}

static int block;  // 2 or 3: first blocking precision seen
static bool pair(u128 A, u128 B, u128 qa, u128 qb, int depth, uint64_t word) {
    if (depth > 0) {
        int t5 = fwd(5 * qa, 5 * qb, A, B, ARMCAP);
        if (t5 == -2 && !block) block = 2;
        if (t5 >= 0) {
            int t7 = fwd(7 * qa, 7 * qb, A, B, ARMCAP);
            if (t7 == -2 && !block) block = 2;
            if (t7 >= 0) { mix(word); mix((uint64_t)t5 << 32 | (uint64_t)t7); wlen = depth; ct5 = t5; ct7 = t7; return true; }
        }
    }
    if (depth == RMAX) return false;
    if (qb % 9) { if (!block) block = 3; return false; }
    for (int e = 1; e <= EMAX; e++) {
        if (qa > LIM >> e || qb > LIM >> e) { n_ovf++; return false; }
        u128 na = (((u128)1) << e) * qa - 1;
        if (na % 3) continue;
        na /= 3;
        u128 nb = (((u128)1) << e) * qb / 3;
        if (!(na & 1) || (nb & 1) || na % 3 == 0) continue;
        wbuf[depth] = e;
        if (pair(A, B, na, nb, depth + 1, word * 16 + e)) return true;
    }
    return false;
}

static int v(u128 x, int p) { int c = 0; while (x % p == 0) { x /= p; c++; } return c; }

// returns covered mass in units of finest classes
static long long solve(u128 a, u128 b, long long mass) {
    int t = fwd(a, b, a, b, 600);
    if (t > 0) { n_ord++; mix((uint64_t)a); mix(t); if (out) fprintf(out, "O %d\n", t); return mass; }
    int pb = (t == -2) ? 2 : 0;
    block = 0;
    if (pair(a, b, a, b, 0, 0)) {
        n_pair++; mix((uint64_t)a);
        if (out) { fprintf(out, "P"); for (int i = 0; i < wlen; i++) fprintf(out, "%c%d", i ? ',' : ' ', wbuf[i]); fprintf(out, " %d %d\n", ct5, ct7); }
        return mass;
    }
    int want[4] = {block, pb, 2, 3};
    int v2 = v(b, 2), v3 = v(b, 3);
    for (int r : want) {
        if (r == 2 && v2 < P2) { if (out) fprintf(out, "S2\n"); }
        if (r == 2 && v2 < P2) return solve(a, 2 * b, mass / 2) + solve(a + b, 2 * b, mass / 2);
        if (r == 3 && v3 < P3) {
            if (out) fprintf(out, "S3\n");
            long long s = 0;
            for (int i = 0; i < 3; i++) s += solve(a + i * b, 3 * b, mass / 3);
            return s;
        }
    }
    n_fail++;
    if (out) fprintf(out, "F\n");
    return 0;
}

int main(int argc, char** argv) {
    int lo = argc > 1 ? atoi(argv[1]) : 0, hi = argc > 2 ? atoi(argv[2]) : 2592;
    if (argc > 7) out = fopen(argv[7], "w");
    if (argc > 6) { P2 = atoi(argv[3]); P3 = atoi(argv[4]); EMAX = atoi(argv[5]); RMAX = atoi(argv[6]); }
    const long long H = 64 * 243;
    long long per = 1;
    for (int i = 6; i < P2; i++) per *= 2;
    for (int i = 5; i < P3; i++) per *= 3;
    std::vector<long long> roots;
    for (long long x = 1000; x < 1000 + H; x++) if (x % 4 == 3 && x % 3) roots.push_back(x);
    if (roots.size() != 2592) return 3;
    long long cov = 0, full = 0;
    for (int i = lo; i < hi; i++) {
        long long o0 = n_ord, p0 = n_pair, f0 = n_fail;
        if (out) fprintf(out, "R %lld\n", roots[i]);
        long long c = solve(roots[i], H, per);
        cov += c; full += (c == per);
        printf("root %lld covered %lld/%lld ord %lld pair %lld fail %lld\n", roots[i], c, per,
               n_ord - o0, n_pair - p0, n_fail - f0);
        fflush(stdout);
    }
    printf("ROOTS %d COMPLETE %lld COVERED %lld OF %lld FRACTION %.6f OVERFLOW %lld DIGEST %016llx\n",
           hi - lo, full, cov, per * (hi - lo), (double)cov / (per * (double)(hi - lo)), n_ovf,
           (unsigned long long)digest);
    if (out) fclose(out);
    return 0;
}

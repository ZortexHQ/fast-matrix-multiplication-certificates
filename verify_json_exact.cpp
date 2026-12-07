// Ultra-fast exact __int128 rational/integer Brent equation verifier for any FMM JSON scheme (<m, n, p : R>)
// Supports BOTH plain `.json` and gzip-compressed `.json.gz` files directly in memory via zlib (`-lz`).
// Uses 128-bit integer LCD arithmetic across 100% of scalar Brent equations.
// verify_manifest.py checks schema, file hashes and conservative overflow bounds.
// Accumulate one U-coordinate slab at a time to avoid a multi-gigabyte dense tensor.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <zlib.h>

static std::string read_json_or_gz(const char *path) {
    std::string p(path);
    if (p.size() >= 3 && p.substr(p.size() - 3) == ".gz") {
        gzFile gz = gzopen(path, "rb");
        if (!gz) {
            std::cerr << "Cannot gzopen " << path << "\n";
            std::exit(2);
        }
        std::string out;
        char buf[65536];
        int nread = 0;
        while ((nread = gzread(gz, buf, sizeof(buf))) > 0) {
            out.append(buf, size_t(nread));
        }
        gzclose(gz);
        return out;
    }
    std::ifstream ifs(path, std::ios::binary);
    if (!ifs) {
        std::cerr << "Cannot open " << path << "\n";
        std::exit(2);
    }
    std::stringstream ss;
    ss << ifs.rdbuf();
    return ss.str();
}

static void skip_ws(const std::string &s, size_t &i) {
    while (i < s.size() && (s[i] == ' ' || s[i] == '\n' || s[i] == '\r' || s[i] == '\t')) i++;
}

static size_t find_key(const std::string &s, const std::string &key) {
    std::string pat = "\"" + key + "\"";
    size_t pos = s.find(pat);
    if (pos == std::string::npos) { std::cerr << "Missing key " << key << "\n"; std::exit(2); }
    pos = s.find(':', pos + pat.size());
    return pos + 1;
}

struct Frac { int64_t num, den; };

static Frac parse_frac(const std::string &s, size_t &i) {
    skip_ws(s, i);
    bool quoted = false;
    if (i < s.size() && s[i] == '"') { quoted = true; i++; skip_ws(s, i); }
    int64_t sign = 1;
    if (i < s.size() && s[i] == '-') { sign = -1; i++; }
    else if (i < s.size() && s[i] == '+') { i++; }
    int64_t num = 0;
    while (i < s.size() && s[i] >= '0' && s[i] <= '9') { num = num * 10 + (s[i] - '0'); i++; }
    num *= sign;
    int64_t den = 1;
    if (i < s.size() && s[i] == '/') {
        i++;
        den = 0;
        while (i < s.size() && s[i] >= '0' && s[i] <= '9') { den = den * 10 + (s[i] - '0'); i++; }
    }
    if (quoted) { skip_ws(s, i); if (i < s.size() && s[i] == '"') i++; }
    int64_t g = std::gcd(std::abs(num), den);
    return {num / g, den / g};
}

static std::vector<std::vector<Frac>> parse_mat(const std::string &s, size_t i) {
    std::vector<std::vector<Frac>> out;
    skip_ws(s, i);
    if (s[i] != '[') { std::cerr << "Expected [\n"; std::exit(2); }
    i++;
    while (i < s.size()) {
        skip_ws(s, i);
        if (s[i] == ']') { i++; break; }
        if (s[i] == ',') { i++; continue; }
        if (s[i] == '[') {
            i++;
            std::vector<Frac> row;
            while (i < s.size()) {
                skip_ws(s, i);
                if (s[i] == ']') { i++; break; }
                if (s[i] == ',') { i++; continue; }
                row.push_back(parse_frac(s, i));
            }
            out.push_back(std::move(row));
        }
    }
    return out;
}

int main(int argc, char **argv) {
    if (argc < 2) { std::cerr << "Usage: verify_json_exact <file.json[.gz]> [...]\n"; return 2; }
    for (int a = 1; a < argc; a++) {
        std::string s = read_json_or_gz(argv[a]);

        size_t in = find_key(s, "n");
        skip_ws(s, in);
        int n1, n2, n3;
        if (s[in] == '[') {
            in++;
            n1 = int(parse_frac(s, in).num);
            skip_ws(s, in); if (s[in] == ',') in++;
            n2 = int(parse_frac(s, in).num);
            skip_ws(s, in); if (s[in] == ',') in++;
            n3 = int(parse_frac(s, in).num);
        } else {
            n1 = n2 = n3 = int(parse_frac(s, in).num);
        }

        auto U = parse_mat(s, find_key(s, "u"));
        auto V = parse_mat(s, find_key(s, "v"));
        auto W = parse_mat(s, find_key(s, "w"));
        size_t R = U.size();
        if (V.size() != R || W.size() != R) { std::cerr << "Row mismatch\n"; return 1; }
        size_t nn0 = size_t(n1) * n2, nn1 = size_t(n2) * n3, nn2 = size_t(n3) * n1;

        bool is_zt = true, is_z = true;
        std::vector<__int128> row_scale(R, 1);
        std::vector<std::vector<std::pair<size_t, __int128>>> su(R), sv(R), sw(R);
        __int128 global_lcm = 1;

        auto lcm128 = [](__int128 x, __int128 y) {
            __int128 a1 = x < 0 ? -x : x, b1 = y < 0 ? -y : y;
            while (b1 != 0) { __int128 t = a1 % b1; a1 = b1; b1 = t; }
            return (x / a1) * y;
        };

        for (size_t r = 0; r < R; r++) {
            __int128 lu = 1, lv = 1, lw = 1;
            for (auto &f : U[r]) { if (f.den != 1) is_z = false; if (f.den != 1 || std::abs(f.num) > 1) is_zt = false; lu = lcm128(lu, f.den); }
            for (auto &f : V[r]) { if (f.den != 1) is_z = false; if (f.den != 1 || std::abs(f.num) > 1) is_zt = false; lv = lcm128(lv, f.den); }
            for (auto &f : W[r]) { if (f.den != 1) is_z = false; if (f.den != 1 || std::abs(f.num) > 1) is_zt = false; lw = lcm128(lw, f.den); }
            row_scale[r] = lu * lv * lw;
            global_lcm = lcm128(global_lcm, row_scale[r]);
            for (size_t i = 0; i < nn0; i++) if (U[r][i].num) su[r].push_back({i, __int128(U[r][i].num) * (lu / U[r][i].den)});
            for (size_t j = 0; j < nn1; j++) if (V[r][j].num) sv[r].push_back({j, __int128(V[r][j].num) * (lv / V[r][j].den)});
            for (size_t k = 0; k < nn2; k++) if (W[r][k].num) sw[r].push_back({k, __int128(W[r][k].num) * (lw / W[r][k].den)});
        }

        // Each scalar equation belongs to exactly one U-coordinate. Partitioning
        // by that coordinate preserves every term and exact residual while
        // reducing accumulator memory from nn0*nn1*nn2 to nn1*nn2 entries.
        std::vector<std::vector<std::pair<size_t, __int128>>> rows_by_u(nn0);
        for (size_t r = 0; r < R; r++) {
            for (auto &[i, vu] : su[r]) {
                rows_by_u[i].push_back({r, vu});
            }
        }
        std::vector<__int128> T(nn1 * nn2, 0);
        size_t errs = 0;
        for (size_t u = 0; u < nn0; u++) {
            std::fill(T.begin(), T.end(), 0);
            for (auto &[r, vu] : rows_by_u[u]) {
                __int128 mult = global_lcm / row_scale[r];
                __int128 m_vu = mult * vu;
                for (auto &[j, vv] : sv[r]) {
                    size_t bv = j * nn2;
                    __int128 m_uv = m_vu * vv;
                    for (auto &[k, vw] : sw[r]) {
                        T[bv + k] += m_uv * vw;
                    }
                }
            }
            size_t i1 = u / n2;
            size_t k = u % n2;
            for (int j2 = 0; j2 < n3; j2++) {
                size_t v = k * n3 + j2;
                size_t w = size_t(j2) * n1 + i1;
                T[v * nn2 + w] -= global_lcm;
            }
            for (auto &val : T) if (val != 0) errs++;
        }
        const char *ring = is_zt ? "ZT={-1,0,+1}" : (is_z ? "Z" : "Q");
        std::cout << "[" << (errs == 0 ? "PASS" : "FAIL") << "] " << argv[a]
                  << ": <" << n1 << "," << n2 << "," << n3 << "> rank=" << R
                  << " ring=" << ring << " exact_residual=" << errs
                  << " (" << (nn0 * nn1 * nn2) << " Brent eqs checked)\n";
        if (errs != 0) return 1;
    }
    return 0;
}

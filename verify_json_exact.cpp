// Ultra-fast exact __int128 rational/integer Brent equation verifier for any FMM JSON scheme (<m, n, p : R>)
// Supports BOTH plain `.json` and gzip-compressed `.json.gz` files directly in memory via zlib (`-lz`).
// Uses 128-bit integer LCD arithmetic across 100% of scalar Brent equations with standalone input validation,
// strict exact rational grammar checks, exact row-width/rank checks, and checked __int128 overflow proofs.
// Accumulate one U-coordinate slab at a time to avoid a multi-gigabyte dense tensor.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <zlib.h>

static constexpr __int128 kInt128Max =
    (__int128)((~(unsigned __int128)0) >> 1);

[[noreturn]] static void fail(const std::string &msg) {
    std::cerr << "Validation error: " << msg << "\n";
    std::exit(2);
}

static std::string read_json_or_gz(const char *path) {
    std::string p(path);
    if (p.size() >= 3 && p.substr(p.size() - 3) == ".gz") {
        gzFile gz = gzopen(path, "rb");
        if (!gz) fail(std::string("Cannot gzopen ") + path);
        std::string out;
        char buf[65536];
        int nread = 0;
        while ((nread = gzread(gz, buf, sizeof(buf))) > 0) {
            out.append(buf, size_t(nread));
        }
        int errnum = Z_OK;
        const char *errmsg = gzerror(gz, &errnum);
        int close_rc = gzclose(gz);
        if (nread < 0 || (errnum != Z_OK && errnum != Z_STREAM_END) || close_rc != Z_OK) {
            fail(std::string("Corrupt gzip stream in ") + path +
                 (errmsg && errmsg[0] ? std::string(": ") + errmsg : ""));
        }
        return out;
    }
    std::ifstream ifs(path, std::ios::binary);
    if (!ifs) fail(std::string("Cannot open ") + path);
    std::stringstream ss;
    ss << ifs.rdbuf();
    if (ifs.bad()) fail(std::string("Read error on ") + path);
    return ss.str();
}

static void skip_ws(const std::string &s, size_t &i) {
    while (i < s.size() && (s[i] == ' ' || s[i] == '\n' || s[i] == '\r' || s[i] == '\t')) i++;
}

// Find a top-level JSON object key at brace/bracket depth == 1, rejecting duplicates and missing colons.
static bool find_top_level_key(const std::string &s, const std::string &key, size_t &val_pos) {
    size_t i = 0;
    skip_ws(s, i);
    if (i >= s.size() || s[i] != '{') fail("Top-level JSON value must be an object");
    int depth = 0;
    bool found = false;
    while (i < s.size()) {
        char c = s[i];
        if (c == '"') {
            size_t start = i + 1;
            i++;
            while (i < s.size()) {
                if (s[i] == '\\') {
                    if (i + 1 >= s.size()) fail("Unterminated escape sequence in JSON string");
                    i += 2;
                    continue;
                }
                if (s[i] == '"') break;
                i++;
            }
            if (i >= s.size() || s[i] != '"') fail("Unterminated JSON string");
            std::string tok = s.substr(start, i - start);
            i++; // consume closing quote
            if (depth == 1) {
                size_t probe = i;
                skip_ws(s, probe);
                if (probe < s.size() && s[probe] == ':') {
                    if (tok == key) {
                        if (found) fail("Duplicate top-level key \"" + key + "\"");
                        found = true;
                        val_pos = probe + 1;
                    }
                    i = probe + 1;
                    continue;
                }
            }
            continue;
        }
        if (c == '{' || c == '[') {
            depth++;
        } else if (c == '}' || c == ']') {
            depth--;
            if (depth < 0) fail("Unbalanced closing bracket/brace in JSON");
        }
        i++;
    }
    if (depth != 0) fail("Unbalanced JSON brackets/braces");
    return found;
}

static size_t require_top_level_key(const std::string &s, const std::string &key) {
    size_t pos = 0;
    if (!find_top_level_key(s, key, pos)) fail("Missing required key \"" + key + "\"");
    return pos;
}

static int64_t parse_uint63_digits(const std::string &s, size_t &i, const char *what) {
    size_t start = i;
    uint64_t acc = 0;
    constexpr uint64_t limit = static_cast<uint64_t>(std::numeric_limits<int64_t>::max());
    while (i < s.size() && s[i] >= '0' && s[i] <= '9') {
        uint64_t d = static_cast<uint64_t>(s[i] - '0');
        if (acc > (limit - d) / 10) fail(std::string("int64 overflow parsing ") + what);
        acc = acc * 10 + d;
        i++;
    }
    if (i == start) fail(std::string("Expected digits for ") + what);
    return static_cast<int64_t>(acc);
}

struct Frac { int64_t num, den; };

static Frac parse_frac(const std::string &s, size_t &i) {
    skip_ws(s, i);
    if (i >= s.size()) fail("Unexpected EOF while parsing coefficient");
    bool quoted = false;
    if (s[i] == '"') {
        quoted = true;
        i++;
        if (i >= s.size()) fail("Unterminated quoted coefficient");
    }
    int64_t sign = 1;
    if (s[i] == '-') {
        sign = -1;
        i++;
    } else if (s[i] == '+') {
        if (!quoted) fail("Unquoted leading '+' is not valid JSON");
        i++;
    }
    int64_t mag = parse_uint63_digits(s, i, "numerator");
    int64_t num = sign * mag; // safe: |mag| <= INT64_MAX so -mag != INT64_MIN
    int64_t den = 1;
    if (i < s.size() && s[i] == '/') {
        if (!quoted) fail("Unquoted rational '/' is not valid JSON");
        i++;
        den = parse_uint63_digits(s, i, "denominator");
        if (den <= 0) fail("Denominator must be strictly positive");
    }
    if (quoted) {
        if (i >= s.size() || s[i] != '"') fail("Trailing garbage or missing closing quote in coefficient");
        i++;
    } else {
        if (i < s.size() && (s[i] == '.' || s[i] == 'e' || s[i] == 'E' || s[i] == '/')) {
            fail("Non-exact floating-point or malformed coefficient");
        }
    }
    int64_t g = std::gcd(mag, den);
    return {num / g, den / g};
}

static std::vector<std::vector<Frac>> parse_mat(const std::string &s, size_t i, const char *name) {
    std::vector<std::vector<Frac>> out;
    skip_ws(s, i);
    if (i >= s.size() || s[i] != '[') fail(std::string("Expected '[' for matrix ") + name);
    i++;
    bool expect_elem_or_end = true;
    bool closed = false;
    while (i < s.size()) {
        skip_ws(s, i);
        if (i >= s.size()) break;
        if (s[i] == ']') {
            if (!expect_elem_or_end && out.empty()) fail(std::string("Malformed empty matrix ") + name);
            i++;
            closed = true;
            break;
        }
        if (!expect_elem_or_end) {
            if (s[i] != ',') fail(std::string("Expected ',' or ']' between rows in ") + name);
            i++;
            expect_elem_or_end = true;
            skip_ws(s, i);
            if (i < s.size() && s[i] == ']') fail(std::string("Trailing comma in matrix ") + name);
            continue;
        }
        if (s[i] != '[') fail(std::string("Expected row '[' in matrix ") + name);
        i++;
        std::vector<Frac> row;
        bool row_expect = true;
        bool row_closed = false;
        while (i < s.size()) {
            skip_ws(s, i);
            if (i >= s.size()) break;
            if (s[i] == ']') {
                i++;
                row_closed = true;
                break;
            }
            if (!row_expect) {
                if (s[i] != ',') fail(std::string("Expected ',' or ']' in row of ") + name);
                i++;
                row_expect = true;
                skip_ws(s, i);
                if (i < s.size() && s[i] == ']') fail(std::string("Trailing comma in row of ") + name);
                continue;
            }
            row.push_back(parse_frac(s, i));
            row_expect = false;
        }
        if (!row_closed) fail(std::string("Unterminated row array in matrix ") + name);
        out.push_back(std::move(row));
        expect_elem_or_end = false;
    }
    if (!closed) fail(std::string("Unterminated matrix ") + name);
    return out;
}

static __int128 checked_mul128(__int128 a, __int128 b, const char *ctx) {
    if (a == 0 || b == 0) return 0;
    unsigned __int128 ua = a < 0 ? (unsigned __int128)(-(a + 1)) + 1 : (unsigned __int128)a;
    unsigned __int128 ub = b < 0 ? (unsigned __int128)(-(b + 1)) + 1 : (unsigned __int128)b;
    if (ua > static_cast<unsigned __int128>(kInt128Max) / ub) {
        fail(std::string("__int128 multiplication overflow in ") + ctx);
    }
    __int128 prod = static_cast<__int128>(ua * ub);
    return ((a < 0) ^ (b < 0)) ? -prod : prod;
}

static __int128 checked_add128_nonneg(__int128 a, __int128 b, const char *ctx) {
    if (a < 0 || b < 0 || a > kInt128Max - b) {
        fail(std::string("__int128 addition overflow in ") + ctx);
    }
    return a + b;
}

static __int128 checked_lcm128(__int128 x, __int128 y, const char *ctx) {
    if (x <= 0 || y <= 0) fail(std::string("Non-positive lcm input in ") + ctx);
    __int128 a1 = x, b1 = y;
    while (b1 != 0) { __int128 t = a1 % b1; a1 = b1; b1 = t; }
    return checked_mul128(x / a1, y, ctx);
}

static int parse_positive_dim(const std::string &s, size_t &i) {
    Frac f = parse_frac(s, i);
    if (f.den != 1 || f.num <= 0 || f.num > 10000) fail("Matrix dimension must be a positive integer <= 10000");
    return static_cast<int>(f.num);
}

int main(int argc, char **argv) {
    if (argc < 2) { std::cerr << "Usage: verify_json_exact <file.json[.gz]> [...]\n"; return 2; }
    for (int a = 1; a < argc; a++) {
        std::string s = read_json_or_gz(argv[a]);

        size_t in = require_top_level_key(s, "n");
        skip_ws(s, in);
        if (in >= s.size()) fail("Unexpected EOF parsing \"n\"");
        int n1 = 0, n2 = 0, n3 = 0;
        if (s[in] == '[') {
            in++;
            n1 = parse_positive_dim(s, in);
            skip_ws(s, in); if (in >= s.size() || s[in] != ',') fail("Expected ',' in \"n\""); in++;
            n2 = parse_positive_dim(s, in);
            skip_ws(s, in); if (in >= s.size() || s[in] != ',') fail("Expected ',' in \"n\""); in++;
            n3 = parse_positive_dim(s, in);
            skip_ws(s, in); if (in >= s.size() || s[in] != ']') fail("Expected ']' closing \"n\"");
        } else {
            n1 = n2 = n3 = parse_positive_dim(s, in);
        }

        auto U = parse_mat(s, require_top_level_key(s, "u"), "u");
        auto V = parse_mat(s, require_top_level_key(s, "v"), "v");
        auto W = parse_mat(s, require_top_level_key(s, "w"), "w");
        size_t R = U.size();
        if (R == 0) fail("Rank R must be >= 1");
        if (V.size() != R || W.size() != R) fail("Matrix row count mismatch between u, v, w");

        size_t im = 0;
        if (find_top_level_key(s, "m", im)) {
            Frac fm = parse_frac(s, im);
            if (fm.den != 1 || fm.num <= 0 || static_cast<size_t>(fm.num) != R) {
                fail("Declared rank \"m\" does not match len(u)");
            }
        }

        size_t nn0 = size_t(n1) * size_t(n2);
        size_t nn1 = size_t(n2) * size_t(n3);
        size_t nn2 = size_t(n3) * size_t(n1);
        for (size_t r = 0; r < R; r++) {
            if (U[r].size() != nn0) fail("Row width mismatch in u at row " + std::to_string(r));
            if (V[r].size() != nn1) fail("Row width mismatch in v at row " + std::to_string(r));
            if (W[r].size() != nn2) fail("Row width mismatch in w at row " + std::to_string(r));
        }

        bool is_zt = true, is_z = true;
        std::vector<__int128> row_scale(R, 1);
        std::vector<__int128> row_max_u(R, 0), row_max_v(R, 0), row_max_w(R, 0);
        std::vector<std::vector<std::pair<size_t, __int128>>> su(R), sv(R), sw(R);
        __int128 global_lcm = 1;

        for (size_t r = 0; r < R; r++) {
            __int128 lu = 1, lv = 1, lw = 1;
            for (const auto &f : U[r]) {
                if (f.den != 1) is_z = false;
                if (f.den != 1 || f.num < -1 || f.num > 1) is_zt = false;
                lu = checked_lcm128(lu, f.den, "row lu");
            }
            for (const auto &f : V[r]) {
                if (f.den != 1) is_z = false;
                if (f.den != 1 || f.num < -1 || f.num > 1) is_zt = false;
                lv = checked_lcm128(lv, f.den, "row lv");
            }
            for (const auto &f : W[r]) {
                if (f.den != 1) is_z = false;
                if (f.den != 1 || f.num < -1 || f.num > 1) is_zt = false;
                lw = checked_lcm128(lw, f.den, "row lw");
            }
            row_scale[r] = checked_mul128(checked_mul128(lu, lv, "lu*lv"), lw, "row_scale");
            global_lcm = checked_lcm128(global_lcm, row_scale[r], "global_lcm");
            for (size_t i = 0; i < nn0; i++) {
                if (U[r][i].num) {
                    __int128 v = checked_mul128(U[r][i].num, lu / U[r][i].den, "u scaled");
                    __int128 av = v < 0 ? -v : v;
                    if (av > row_max_u[r]) row_max_u[r] = av;
                    su[r].push_back({i, v});
                }
            }
            for (size_t j = 0; j < nn1; j++) {
                if (V[r][j].num) {
                    __int128 v = checked_mul128(V[r][j].num, lv / V[r][j].den, "v scaled");
                    __int128 av = v < 0 ? -v : v;
                    if (av > row_max_v[r]) row_max_v[r] = av;
                    sv[r].push_back({j, v});
                }
            }
            for (size_t k = 0; k < nn2; k++) {
                if (W[r][k].num) {
                    __int128 v = checked_mul128(W[r][k].num, lw / W[r][k].den, "w scaled");
                    __int128 av = v < 0 ? -v : v;
                    if (av > row_max_w[r]) row_max_w[r] = av;
                    sw[r].push_back({k, v});
                }
            }
        }

        // Conservative standalone __int128 overflow proof for all intermediate products and accumulators.
        __int128 acc_bound = global_lcm;
        for (size_t r = 0; r < R; r++) {
            __int128 mult = global_lcm / row_scale[r];
            __int128 t = checked_mul128(mult, row_max_u[r], "term_bound u");
            t = checked_mul128(t, row_max_v[r], "term_bound uv");
            t = checked_mul128(t, row_max_w[r], "term_bound uvw");
            acc_bound = checked_add128_nonneg(acc_bound, t, "accumulator_bound");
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

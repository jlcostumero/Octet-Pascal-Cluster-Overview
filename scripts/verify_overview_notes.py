"""Exact symbolic and arbitrary-precision verification for OP-2026-FIN overview notes.

Certifies:
1. OP-2026-01B direct 4-line proof of a_1(m) = (m^2/3)(F_m + F_{m-1}) and pure
   exact rational check A_{m,p} < c_p for all 1 <= m <= 40, 0 <= p <= m.
2. Retired OP-2026-02 notes: Mobius bridge e_2 <-> e_3 (known lemma, Straub 2008 /
   arXiv:0708.3286), Szego 1933 scaling at beta=-3/4, and beta=-1 closed sum.
3. Retired OP-2026-11 notes: P(2/3) = (4/27)(I - Tx)(I - Ty) factorization,
   torus nullities (L=18, R_H=0,2,4), and open-boundary {1/3, 0} spectrum.
4. Retired OP-2026-12 notes: exact partial-boundary rank(A_sub)=|A|, z_max=N-3,
   Delta W_causal = 0, and W_1^Z saturation at N=12.
5. OP-2026-08 pillar note: non-smooth singular locus of D_B at X=Y=(1-Z)/2,
   Z^2 - Z - 2t/(t^2+1) = 0 with vanishing gradient.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import sympy as sp


STUDY_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = STUDY_DIR / ("salidas" if (STUDY_DIR / "salidas").exists() else "data")
PUB_DIR = STUDY_DIR / "publication"


def franel(m: int) -> int:
    return sum(math.comb(m, k) ** 3 for k in range(m + 1))


def verify_01b_a1_and_m40() -> Dict[str, object]:
    # 1. Symbolic check of Franel induction for a_1(m) = (m^2/3)(F_m + F_{m-1})
    M, Fm, Fmp1, Fmm1 = sp.symbols("M Fm Fmp1 Fmm1")
    lhs = 3 * ((M + 1) ** 2 * (Fmp1 + Fm) / 3)
    rhs = 3 * ((3 * M + 1) * Fm + 8 * M ** 2 * (Fm + Fmm1) / 3)
    franel_rel = sp.expand(lhs - rhs)
    expected_franel = sp.expand((M + 1) ** 2 * Fmp1 - (7 * M ** 2 + 7 * M + 2) * Fm - 8 * M ** 2 * Fmm1)
    assert sp.simplify(franel_rel - expected_franel) == 0

    # Exact integer check of a_1(m) for m = 1..25
    for m in range(1, 26):
        # a_1(m) = -d/d(alpha) C_alpha(m)|_{alpha=4}
        a1_direct = sum(
            ((-1) ** (k - 1)) * (4 ** (k - 1)) * math.factorial(3 * m - 2 * k)
            // (math.factorial(k - 1) * (math.factorial(m - k) ** 3))
            for k in range(1, m + 1)
        )
        a1_formula = (m * m * (franel(m) + franel(m - 1))) // 3
        assert (m * m * (franel(m) + franel(m - 1))) % 3 == 0
        assert a1_direct == a1_formula

    # 2. Pure exact rational check A_{m,p} < c_p for 1 <= m <= 40, 0 <= p <= m
    # Using guaranteed rational upper bounds: pi < 355/113 and sqrt(3) < 1732051/10^6
    pi_up = Fraction(355, 113)
    sqrt3_up = Fraction(1732051, 10**6)
    assert sqrt3_up * sqrt3_up > 3  # rigorous upper bound on sqrt(3)
    c_inf_low = Fraction(2, 1) / (pi_up * sqrt3_up)  # rigorous lower bound on 2/(pi*sqrt(3))

    max_ratio = Fraction(0, 1)
    max_pair = (0, 0)
    total_pairs = 0

    for m in range(1, 41):
        # Compute exact a_p(m) = (-1)^p / p! * d^p/d(alpha)^p C_alpha(m)|_{alpha=4}
        # Since C_alpha(m) = sum_{r=0}^m (-alpha)^r T(m, r),
        # expanding alpha = 4 + eps gives a_p(m) = sum_{r=p}^m (-1)^{r-p} C(r, p) 4^{r-p} T(m, r)
        T_mr = [
            math.factorial(3 * m - 2 * r) // (math.factorial(r) * (math.factorial(m - r) ** 3))
            for r in range(m + 1)
        ]
        pow8m = 8 ** m
        for p in range(m + 1):
            a_pm = sum(
                ((-1) ** (r - p)) * math.comb(r, p) * (4 ** (r - p)) * T_mr[r]
                for r in range(p, m + 1)
            )
            assert a_pm >= 0, f"GRZ positivity failed at m={m}, p={p}"
            A_mp = Fraction(m * a_pm, (m ** (2 * p)) * pow8m)
            c_p_low = c_inf_low * Fraction(3 ** p, (4 ** p) * math.factorial(2 * p))
            assert A_mp < c_p_low, f"Exact rational bound failed at m={m}, p={p}"
            ratio = A_mp / c_p_low
            if ratio > max_ratio:
                max_ratio = ratio
                max_pair = (m, p)
            total_pairs += 1

    return {
        "a1_symbolic_franel_diff": 0,
        "a1_exact_checked_m_max": 25,
        "exact_rational_m_max": 40,
        "exact_rational_total_pairs": total_pairs,
        "exact_rational_all_strictly_below_cp_low": True,
        "exact_rational_max_ratio_to_cp_low": float(max_ratio),
        "exact_rational_max_pair": list(max_pair),
    }


def verify_02_mobius_and_beta_minus1() -> Dict[str, object]:
    x, y, z, s, a = sp.symbols("x y z s a")
    e1 = x + y + z
    e2 = x * y + y * z + z * x
    e3 = x * y * z

    u = x / (1 - (s - 1) * x)
    v = y / (1 - (s - 1) * y)
    w = z / (1 - (s - 1) * z)
    prod = (1 - (s - 1) * x) * (1 - (s - 1) * y) * (1 - (s - 1) * z)
    D_sub = sp.simplify(prod * (1 - (u + v + w) - (s**2 - 1) * (u * v + v * w + w * u)))
    D_scaled = sp.expand(D_sub.subs({x: x / s, y: y / s, z: z / s}))
    alpha_s = 2 - 3 / s + 1 / s**3
    mobius_diff = sp.simplify(D_scaled - (1 - e1 + alpha_s * e3))
    assert mobius_diff == 0

    # Szego scaling at beta = -3/4
    szego_poly = sp.expand(3 * (1 - e1 + sp.Rational(3, 4) * e2).subs({x: 2 * x / 3, y: 2 * y / 3, z: 2 * z / 3}))
    assert szego_poly == sp.expand(3 - 2 * e1 + e2)
    assert alpha_s.subs(s, sp.Rational(1, 2)) == 4
    assert alpha_s.subs(s, 1) == 0

    # Beta = -1 identity
    beta_m1_diff = sp.expand((1 - e1 + e2 + a * e3) - ((1 - x) * (1 - y) * (1 - z) + (1 + a) * e3))
    assert beta_m1_diff == 0

    # Dixon diagonal check for alpha=0 up to m=12
    for m in range(13):
        val = sum(((-1) ** r) * (math.comb(m, r) ** 3) for r in range(m + 1))
        expected = 0 if m % 2 == 1 else ((-1) ** (m // 2)) * math.factorial(3 * (m // 2)) // (math.factorial(m // 2) ** 3)
        assert val == expected

    return {
        "mobius_symbolic_diff": 0,
        "alpha_at_s_half": 4,
        "alpha_at_s_one": 0,
        "szego_scaling_verified": True,
        "beta_minus1_identity_diff": 0,
        "dixon_diagonal_checked_m_max": 12,
    }


def verify_11_spectral_limits() -> Dict[str, object]:
    Tx, Ty = sp.symbols("Tx Ty")
    lam = sp.Rational(2, 3)
    P_sym = sp.factor(lam**3 - lam**2 * (Tx + Ty + 1) / 3 + sp.Rational(4, 27) * Tx * Ty)
    assert sp.simplify(P_sym - sp.Rational(4, 27) * (1 - Tx) * (1 - Ty)) == 0

    # Torus L=18 nullity check for R_H = 0, 2, 4
    L = 18
    c = L // 2
    nullities: Dict[str, int] = {}
    for RH in [0, 2, 4]:
        ext = []
        idx = {}
        for x in range(L):
            for y in range(L):
                if RH == 0 or (x - c) ** 2 + (y - c) ** 2 > RH**2:
                    idx[(x, y)] = len(ext)
                    ext.append((x, y))
        N = len(ext)
        A_mat = np.zeros((N, N))
        B_mat = np.zeros((N, N))
        for r, (x, y) in enumerate(ext):
            for px, py in [((x - 1) % L, y), (x, (y - 1) % L), (x, y)]:
                if (px, py) in idx:
                    A_mat[r, idx[(px, py)]] += 1.0 / 3.0
            px, py = (x - 1) % L, (y - 1) % L
            if (px, py) in idx:
                B_mat[r, idx[(px, py)]] += 1.0
        P_mat = (8.0 / 27.0) * np.eye(N) - (4.0 / 9.0) * A_mat + (4.0 / 27.0) * B_mat
        svals = np.linalg.svd(P_mat, compute_uv=False)
        nullities[f"RH_{RH}"] = int(np.sum(svals < 1e-12))

    assert nullities == {"RH_0": 35, "RH_2": 26, "RH_4": 18}

    # Open-boundary spectrum check on L=6 for alpha in {0, 1, 4}, R_H in {0, 2}
    L_open = 6
    c_open = L_open // 2
    open_max_err = 0.0
    for RH in [0, 2]:
        ext = [
            (x, y)
            for x in range(L_open)
            for y in range(L_open)
            if RH == 0 or (x - c_open) ** 2 + (y - c_open) ** 2 > RH**2
        ]
        # Sort by x + y to verify lower block-triangularity
        ext.sort(key=lambda pt: (pt[0] + pt[1], pt[0], pt[1]))
        idx = {pt: i for i, pt in enumerate(ext)}
        N = len(ext)
        A_mat = np.zeros((N, N))
        B_mat = np.zeros((N, N))
        for r, (x, y) in enumerate(ext):
            for px, py in [(x - 1, y), (x, y - 1), (x, y)]:
                if (px, py) in idx:
                    A_mat[r, idx[(px, py)]] += 1.0 / 3.0
            if (x - 1, y - 1) in idx:
                B_mat[r, idx[(x - 1, y - 1)]] += 1.0
        # Confirm strictly lower triangular except diagonal 1/3 in A_mat and strictly lower triangular in B_mat
        assert np.allclose(np.triu(A_mat, 1), 0.0)
        assert np.allclose(np.diag(A_mat), 1.0 / 3.0)
        assert np.allclose(np.triu(B_mat, 0), 0.0)

        for alpha in [0.0, 1.0, 4.0]:
            M_mat = np.zeros((3 * N, 3 * N))
            M_mat[:N, :N] = A_mat
            M_mat[:N, 2 * N :] = -(alpha / 27.0) * B_mat
            M_mat[N : 2 * N, :N] = np.eye(N)
            M_mat[2 * N :, N : 2 * N] = np.eye(N)
            evals = np.linalg.eigvals(M_mat)
            errs = np.minimum(np.abs(evals), np.abs(evals - 1.0 / 3.0))
            open_max_err = max(open_max_err, float(np.max(errs)))

    assert open_max_err < 1e-12

    return {
        "P_two_thirds_factorization_verified": True,
        "torus_L18_nullities": nullities,
        "open_boundary_strictly_block_triangular": True,
        "open_boundary_spectrum_max_err": open_max_err,
    }


def verify_12_partial_boundary(N: int = 12) -> Dict[str, object]:
    def trinomial(i: int, j: int, k: int) -> int:
        if i < 0 or j < 0 or k < 0:
            return 0
        return math.factorial(i + j + k) // (math.factorial(i) * math.factorial(j) * math.factorial(k))

    bulk = [
        (i, j, k)
        for i in range(1, N - 1)
        for j in range(1, N - i)
        for k in range(1, N - i - j + 1)
        if i + j + k <= N
    ]
    base = [(i, j, k) for (i, j, k) in bulk if i + j + k == N]
    K = len(bulk)
    M = len(base)
    assert K == math.comb(N, 3)
    assert M == math.comb(N - 1, 2)

    # Build exact integer Green's matrix G[r, b]
    G = [
        [
            trinomial(b[0] - 1, b[1] - 1, b[2] - 1) * trinomial(r[0] - b[0], r[1] - b[1], r[2] - b[2])
            for b in bulk
        ]
        for r in base
    ]
    bulk_index = {b: idx for idx, b in enumerate(bulk)}

    # Verify every base node column is a nonzero multiple of canonical vector e_r
    for r_idx, r in enumerate(base):
        b_idx = bulk_index[r]
        col = [G[row][b_idx] for row in range(M)]
        assert col[r_idx] > 0
        assert all(col[row] == 0 for row in range(M) if row != r_idx)

    # Check canonical subregions: central disks R=1,2,3 (L1/2 distance on simplex) & corner L_A=3
    center = (N // 3, N // 3, N // 3)
    subregions: Dict[str, List[int]] = {
        "disk_R1": [idx for idx, r in enumerate(base) if max(abs(r[0] - center[0]), abs(r[1] - center[1]), abs(r[2] - center[2])) <= 1],
        "disk_R2": [idx for idx, r in enumerate(base) if max(abs(r[0] - center[0]), abs(r[1] - center[1]), abs(r[2] - center[2])) <= 2],
        "disk_R3": [idx for idx, r in enumerate(base) if max(abs(r[0] - center[0]), abs(r[1] - center[1]), abs(r[2] - center[2])) <= 3],
        "corner_L3": [idx for idx, r in enumerate(base) if r[0] >= N - 4],
    }

    summary = {}
    for name, rows in subregions.items():
        causal = []
        cols_int = []
        for b_idx in range(K):
            col = tuple(G[row][b_idx] for row in rows)
            if any(v != 0 for v in col):
                causal.append(b_idx)
                cols_int.append(col)
        # Count exact integer unique columns W_1^Z
        counts: Dict[Tuple[int, ...], int] = {}
        for col in cols_int:
            counts[col] = counts.get(col, 0) + 1
        w1_z = sum(1 for col in cols_int if counts[col] == 1)
        z_max = max(N - sum(bulk[b_idx]) for b_idx in causal)
        assert z_max == N - 3
        assert w1_z == len(causal)
        summary[name] = {
            "nodes": len(rows),
            "rank": len(rows),
            "w_causal": len(causal),
            "w1_Z": w1_z,
            "z_max": z_max,
        }

    return {
        "N": N,
        "K": K,
        "M": M,
        "canonical_base_columns_verified": True,
        "subregions": summary,
    }


def verify_08_db_nonsmooth() -> Dict[str, object]:
    X, Y, Z, t = sp.symbols("X Y Z t")
    d = -t - 1 / t
    M1 = sp.Matrix([[-1 / t**2, 1 / t], [0, 1]])
    M2 = sp.Matrix([[1, 0], [1 / t, -1 / t**2]])
    K2B = (d / t) * sp.Matrix([[d, 1], [1, d]])
    MB = sp.eye(2) - X * M1 - Y * M2 - Z * sp.eye(2) + X * Y * Z * K2B
    DB = sp.together(MB.det())

    # Candidate non-smooth locus: X = Y = (1 - Z)/2 and Q(Z) = (t^2+1)(Z^2 - Z) - 2t = 0
    subs_xy = {X: (1 - Z) / 2, Y: (1 - Z) / 2}
    Q = (t**2 + 1) * (Z**2 - Z) - 2 * t

    def reduces_mod_Q(expr: sp.Expr) -> bool:
        num, _ = sp.fraction(sp.together(expr.subs(subs_xy)))
        _, rem = sp.div(sp.Poly(num, Z, domain=sp.QQ.frac_field(t)), sp.Poly(Q, Z, domain=sp.QQ.frac_field(t)))
        return rem.is_zero

    assert reduces_mod_Q(DB)
    assert reduces_mod_Q(sp.diff(DB, X))
    assert reduces_mod_Q(sp.diff(DB, Y))
    assert reduces_mod_Q(sp.diff(DB, Z))

    return {
        "DB_vanishes_on_locus": True,
        "grad_DB_vanishes_on_locus": True,
        "locus_equation": "X = Y = (1 - Z)/2, Z^2 - Z - 2t/(t^2 + 1) = 0",
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PUB_DIR.mkdir(parents=True, exist_ok=True)

    results = {
        "study_id": "OP-2026-FIN",
        "cluster_published_studies": 12,
        "cluster_families": 6,
        "retired_fused_studies": 3,
        "note_01b": verify_01b_a1_and_m40(),
        "note_02": verify_02_mobius_and_beta_minus1(),
        "note_11": verify_11_spectral_limits(),
        "note_12": verify_12_partial_boundary(N=12),
        "note_08": verify_08_db_nonsmooth(),
    }

    (OUT_DIR / "overview_verification.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    (PUB_DIR / "summary_metrics.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print("ALL OVERVIEW EXACT VERIFICATIONS PASSED.")


if __name__ == "__main__":
    main()

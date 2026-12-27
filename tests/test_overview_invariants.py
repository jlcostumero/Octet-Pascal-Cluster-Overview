"""Unit tests for OP-2026-FIN exact overview verifications."""

from __future__ import annotations

import sys
from pathlib import Path

STUDY_SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
if str(STUDY_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(STUDY_SCRIPTS))

import verify_overview_notes as von


def test_01b_a1_direct_proof_and_exact_rational_m40():
    res = von.verify_01b_a1_and_m40()
    assert res["a1_symbolic_franel_diff"] == 0
    assert res["exact_rational_all_strictly_below_cp_low"] is True
    assert res["exact_rational_total_pairs"] == 40 * 41 // 2 + 40
    assert res["exact_rational_max_ratio_to_cp_low"] < 1.0


def test_02_mobius_szego_and_beta_minus1():
    res = von.verify_02_mobius_and_beta_minus1()
    assert res["mobius_symbolic_diff"] == 0
    assert res["alpha_at_s_half"] == 4
    assert res["szego_scaling_verified"] is True
    assert res["beta_minus1_identity_diff"] == 0


def test_11_spectral_limits_and_P_factorization():
    res = von.verify_11_spectral_limits()
    assert res["P_two_thirds_factorization_verified"] is True
    assert res["torus_L18_nullities"] == {"RH_0": 35, "RH_2": 26, "RH_4": 18}
    assert res["open_boundary_strictly_block_triangular"] is True
    assert res["open_boundary_spectrum_max_err"] < 1e-12


def test_12_partial_boundary_exact_limits():
    res = von.verify_12_partial_boundary(N=12)
    assert res["K"] == 220
    assert res["M"] == 55
    assert res["canonical_base_columns_verified"] is True
    for sub in res["subregions"].values():
        assert sub["rank"] == sub["nodes"]
        assert sub["z_max"] == 9
        assert sub["w1_Z"] == sub["w_causal"]


def test_08_db_nonsmooth_singular_locus():
    res = von.verify_08_db_nonsmooth()
    assert res["DB_vanishes_on_locus"] is True
    assert res["grad_DB_vanishes_on_locus"] is True

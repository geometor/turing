"""Comprehensive exact symbolic, manifest, and SVG test suite for ``geometor.turing``."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import sympy as sp

from geometor.turing import (
    MATRIX_L,
    MATRIX_Q,
    MATRIX_R,
    PHI,
    PHI_INV,
    CatalogEntrySpec,
    __version__,
    analyze_two_cell_system,
    assert_no_floats,
    bravais_parastichy_matrix,
    fibonacci_parastichy_chain,
    generate_all_figures,
    get_platonic_harmonic_catalog,
    get_platonic_harmonic_mode,
    get_six_turing_regimes,
    icosahedral_harmonic_l6,
    laplacian_3d,
    load_catalog_manifest,
    prove_stern_brocot_isomorphism,
    prove_triple_wave_resonance,
    reciprocal_flow_vectors,
    render_medallion_svg,
    render_parastichy_lattice_svg,
    render_platonic_harmonic_solid_svg,
    render_ring_20_spectrum_svg,
    render_spherical_harmonics_svg,
    render_two_cell_eigenmodes_svg,
    ring_dispersion_eigenvalues,
    ring_laplacian_spread,
    run,
    twenty_cell_ring_spectrum,
    verify_icosahedral_invariance,
    verify_turing_two_cell_example,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
RESOURCES_DIR = REPO_ROOT / "resources"
DOCSRC_DIR = REPO_ROOT / "docsrc"


def test_version_and_cli() -> None:
    """Verify semantic version and clean CLI argument handling."""
    assert __version__ == "0.1.0"
    assert run([]) == 0
    with pytest.raises(SystemExit) as exc_info:
        run(["--help"])
    assert exc_info.value.code == 0


def test_strict_zero_float_guard() -> None:
    """Verify ``assert_no_floats`` rejects Python floats and SymPy Float atoms."""
    assert_no_floats(42)
    assert_no_floats(sp.Rational(49, 25))
    assert_no_floats(PHI)
    with pytest.raises(TypeError):
        assert_no_floats(1.618)
    with pytest.raises(TypeError):
        assert_no_floats(sp.Float("1.618"))
    with pytest.raises(TypeError):
        assert_no_floats(sp.Symbol("x") + sp.Float("0.5"))


def test_two_cell_turing_instability_exact() -> None:
    """Verify Turing's § 4 two-cell instability, critical ratio, and dispersion peak."""
    tc = verify_turing_two_cell_example()
    assert tc.is_turing_unstable is True
    assert tc.homogeneous_trace == sp.Integer(-2)
    assert tc.homogeneous_det == sp.Integer(1)
    assert tc.homogeneous_eigenvalues == (sp.Integer(-1), sp.Integer(-1))
    assert tc.critical_ratio == sp.Rational(49, 25)
    assert tc.coupled_trace == sp.Integer(-12)
    assert tc.coupled_det == sp.Integer(-28)
    assert tc.coupled_eigenvalues == (sp.Integer(2), sp.Integer(-14))
    assert tc.unstable_eigenvector == sp.Matrix([3, 1])

    # Confirm exact zero-float purity across all symbolic outputs
    for expr in (
        tc.homogeneous_trace,
        tc.homogeneous_det,
        tc.critical_ratio,
        tc.coupled_trace,
        tc.coupled_det,
        *tc.homogeneous_eigenvalues,
        *tc.coupled_eigenvalues,
        *tc.unstable_eigenvector,
    ):
        assert_no_floats(expr)

    # Confirm Nyquist mode U = 4 gives exact -11 +/- 4*sqrt(10)
    lam_p4, lam_m4 = ring_dispersion_eigenvalues(
        sp.Integer(5),
        sp.Integer(-6),
        sp.Integer(6),
        sp.Integer(-7),
        sp.Rational(1, 2),
        sp.Rational(9, 2),
        sp.Integer(4),
    )
    assert sp.simplify(lam_p4 - (-11 + 4 * sp.sqrt(10))) == 0
    assert sp.simplify(lam_m4 - (-11 - 4 * sp.sqrt(10))) == 0

    # Confirm global dispersion maximum occurs exactly at (U=2, lambda=2)
    u_sym = sp.Symbol("U", positive=True)
    lam_u, _ = ring_dispersion_eigenvalues(
        sp.Integer(5),
        sp.Integer(-6),
        sp.Integer(6),
        sp.Integer(-7),
        sp.Rational(1, 2),
        sp.Rational(9, 2),
        u_sym,
    )
    assert sp.simplify(sp.diff(lam_u, u_sym).subs(u_sym, 2)) == 0

    # Equal diffusion cannot trigger Turing instability
    stable = analyze_two_cell_system(
        sp.Integer(5),
        sp.Integer(-6),
        sp.Integer(6),
        sp.Integer(-7),
        sp.Integer(1),
        sp.Integer(1),
    )
    assert stable.is_turing_unstable is False


def test_twenty_cell_ring_golden_spread_spectrum() -> None:
    """Verify exact N=20 ring Laplacian spreads and golden-field membership."""
    modes = twenty_cell_ring_spectrum()
    assert len(modes) == 11

    expected_golden = {
        0: sp.Integer(0),
        2: sp.simplify(PHI_INV**2),
        4: sp.simplify(3 - PHI),
        5: sp.Integer(2),
        6: sp.simplify(PHI**2),
        8: sp.simplify(2 + PHI),
        10: sp.Integer(4),
    }
    for m in modes:
        assert_no_floats(m.spread)
        assert_no_floats(m.laplacian_u)
        assert sp.simplify(m.laplacian_u - 4 * m.spread) == 0
        if m.mode_s in expected_golden:
            assert m.in_golden_field is True
            assert sp.simplify(m.laplacian_u - expected_golden[m.mode_s]) == 0
        else:
            assert m.in_golden_field is False
            assert m.field_label == "Q(phi, sqrt(phi+2))"

    # Symmetry U_s + U_{N/2 - s} = 4 on N = 20 ring
    for s in range(11):
        assert sp.simplify(modes[s].laplacian_u + modes[10 - s].laplacian_u - 4) == 0

    # Invalid ring size rejected
    with pytest.raises(ValueError):
        ring_laplacian_spread(1, 0)


def test_six_turing_regimes_classification() -> None:
    """Verify Turing's six dynamical regimes (a)-(f) are completely cataloged."""
    regimes = get_six_turing_regimes()
    assert len(regimes) == 6
    assert [r.code for r in regimes] == ["a", "b", "c", "d", "e", "f"]
    assert sum(1 for r in regimes if r.oscillatory) == 3
    assert sum(1 for r in regimes if not r.oscillatory) == 3
    regime_d = next(r for r in regimes if r.code == "d")
    assert regime_d.oscillatory is False


def test_sl2z_parastichy_and_triple_wave_resonance() -> None:
    """Verify SL(2, Z) Stern-Brocot isomorphism, Q-matrix chain, and resonance proof."""
    assert MATRIX_L.det() == 1
    assert MATRIX_R.det() == 1
    assert MATRIX_Q.det() == -1
    assert prove_stern_brocot_isomorphism() is True

    # Arbitrary Stern-Brocot word stays unimodular
    word_mat = bravais_parastichy_matrix("RLLRRL")
    assert word_mat.det() == 1
    with pytest.raises(ValueError):
        bravais_parastichy_matrix("LRX")

    # Fibonacci parastichy chain matches exact Fibonacci pairs and Cassini signs
    chain = fibonacci_parastichy_chain(8)
    assert len(chain) == 8
    for idx, state in enumerate(chain, start=1):
        assert state.m == int(sp.fibonacci(idx + 1))
        assert state.n == int(sp.fibonacci(idx + 2))
        assert state.determinant == sp.Integer((-1) ** idx)
        assert state.golden_error_sign == (1 if idx % 2 == 1 else -1)
        assert_no_floats(state.determinant)
        assert_no_floats(state.divergence_convergent)

    # Reciprocal flow vectors satisfy B^T A = I_2
    k1, k2 = reciprocal_flow_vectors(word_mat)
    b_mat = sp.Matrix.hstack(k1, k2)
    assert (b_mat.T * word_mat).applyfunc(sp.simplify) == sp.eye(2)

    # Triple-wave critical-circle resonance theorem
    proof = prove_triple_wave_resonance()
    assert proof.proved is True
    assert proof.wavevector_sum == sp.Matrix([0, 0])
    assert sp.simplify(proof.p_expr - (proof.m_sym + proof.n_sym)) == 0
    assert proof.equal_quadrance_condition == 0


def test_platonic_spherical_harmonics_and_icosahedral_invariance() -> None:
    """Verify exact harmonicity for l=1,2,3,4,6 and full I_h invariance of H_6."""
    catalog = get_platonic_harmonic_catalog()
    assert len(catalog) == 5
    assert [m.degree_l for m in catalog] == [1, 2, 3, 4, 6]
    assert [m.schoenflies for m in catalog] == ["C_inf_v", "D_inf_h", "T_d", "O_h", "I_h"]

    for mode in catalog:
        assert_no_floats(mode.polynomial)
        assert mode.laplacian_is_zero is True
        assert laplacian_3d(mode.polynomial) == 0

    h6 = icosahedral_harmonic_l6()
    assert_no_floats(h6)
    assert laplacian_3d(h6) == 0
    assert verify_icosahedral_invariance(h6) is True

    # Verify exact Z[phi] canonical expansion of H_6
    x, y, z = sp.symbols("x y z", real=True)
    expected_h6 = sp.expand(
        (x**6 + y**6 + z**6)
        + 90 * x**2 * y**2 * z**2
        + (21 * PHI - 18) * (x**4 * y**2 + y**4 * z**2 + z**4 * x**2)
        + (3 - 21 * PHI) * (x**2 * y**4 + y**2 * z**4 + z**2 * x**4)
    )
    assert sp.expand(h6 - expected_h6) == 0

    # Lookup by key
    ico = get_platonic_harmonic_mode("icosahedral_l6")
    assert ico.degree_l == 6
    with pytest.raises(KeyError):
        get_platonic_harmonic_mode("nonexistent_mode")


def test_manifest_registries_and_eight_entry_pages() -> None:
    """Verify all JSON registries and all 8 catalog entry pages are complete."""
    entries = load_catalog_manifest()
    assert len(entries) == 8
    for item in entries:
        assert isinstance(item, CatalogEntrySpec)
        assert item.status == "verified"

    manifest = json.loads((RESOURCES_DIR / "catalog_manifest.json").read_text(encoding="utf-8"))
    for raw in manifest["entries"]:
        entry_rst = DOCSRC_DIR / "catalog" / raw["slug"] / "index.rst"
        assert entry_rst.is_file(), f"Missing catalog entry page: {entry_rst}"

    concordance = json.loads((RESOURCES_DIR / "concordance.json").read_text(encoding="utf-8"))
    assert len(concordance["mappings"]) == 8
    expected_sisters = (
        "haeckel",
        "thompson",
        "phyllotaxis",
        "trees",
        "wildberger",
        "polyhedra",
        "euclid",
    )
    for repo in expected_sisters:
        assert repo in concordance["sister_repositories"]

    persons = json.loads((RESOURCES_DIR / "persons.json").read_text(encoding="utf-8"))
    assert len(persons["persons"]) == 10

    citations = json.loads((RESOURCES_DIR / "citations.json").read_text(encoding="utf-8"))
    assert len(citations["citations"]) >= 6

    glossary = json.loads((RESOURCES_DIR / "glossary.json").read_text(encoding="utf-8"))
    assert len(glossary["terms"]) >= 10


def test_svg_generators_and_zero_script_compliance(tmp_path: Path) -> None:
    """Verify every SVG renderer produces valid zero-script ``.euclid-graphic`` XML."""
    svgs = {
        "medallion": render_medallion_svg(),
        "two_cell": render_two_cell_eigenmodes_svg(),
        "ring_20": render_ring_20_spectrum_svg(),
        "parastichy": render_parastichy_lattice_svg(),
        "icosahedral": render_spherical_harmonics_svg(),
        "octahedral": render_platonic_harmonic_solid_svg("octahedron"),
        "tetrahedral": render_platonic_harmonic_solid_svg("tetrahedron"),
    }
    for name, content in svgs.items():
        root = ET.fromstring(content)
        assert root.tag.endswith("svg"), f"{name} root is not <svg>"
        assert "<script" not in content.lower(), f"Forbidden <script> tag in {name}"
        assert "euclid-graphic" in root.attrib.get("class", ""), f"Missing class in {name}"

    # Verify 5-layer paint order on custom analytic SVGs and medallion
    for key in ("medallion", "two_cell", "ring_20", "parastichy"):
        root = ET.fromstring(svgs[key])
        layers = [el.attrib.get("data-layer") for el in root if el.attrib.get("data-layer")]
        assert layers == ["graphics", "highlights", "elements", "points", "labels"]

    # Verify batch generation into temporary directory
    written = generate_all_figures(tmp_path)
    assert len(written) == 8
    for path in written.values():
        assert path.is_file()
        assert path.stat().st_size > 1000

    # Verify committed SVGs exist in docsrc/
    for rel in (
        "_static/medallion.svg",
        "catalog/01_two_cell_instability/turing_two_cell_eigenmodes.svg",
        "catalog/02_ring_spread_spectrum/turing_ring_20_spectrum.svg",
        "catalog/04_parastichy_matrices/turing_parastichy_lattice.svg",
        "catalog/05_triple_wave_resonance/turing_parastichy_lattice.svg",
        "catalog/06_spherical_gastrulation/turing_octahedral_mode.svg",
        "catalog/06_spherical_gastrulation/turing_tetrahedral_mode.svg",
        "catalog/07_icosahedral_radiolaria/turing_spherical_harmonics.svg",
    ):
        disk = DOCSRC_DIR / rel
        assert disk.is_file(), f"Missing committed SVG: {disk}"

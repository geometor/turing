"""Executable exact symbolic demonstration for ``geometor.turing``."""

from __future__ import annotations

from geometor.turing import (
    __version__,
    fibonacci_parastichy_chain,
    icosahedral_harmonic_l6,
    laplacian_3d,
    prove_stern_brocot_isomorphism,
    prove_triple_wave_resonance,
    twenty_cell_ring_spectrum,
    verify_icosahedral_invariance,
    verify_turing_two_cell_example,
)


def main() -> int:
    """Run exact symbolic verification highlights across Turing's late work.

    Returns:
        Exit status code (``0`` on success).
    """
    print(f"geometor.turing v{__version__} — Morphogenesis and Phyllotaxis")

    two_cell = verify_turing_two_cell_example()
    print(
        f"  [§ 4] Two-cell critical ratio r_c = {two_cell.critical_ratio}, "
        f"coupled eigenvalues = {two_cell.coupled_eigenvalues}"
    )

    ring = twenty_cell_ring_spectrum()
    golden_modes = [m.mode_s for m in ring if m.in_golden_field]
    print(f"  [§ 10] N=20 golden/rational modes: s = {golden_modes}")

    sb_ok = prove_stern_brocot_isomorphism()
    res = prove_triple_wave_resonance()
    chain = fibonacci_parastichy_chain(6)
    pairs = [(st.m, st.n) for st in chain]
    print(f"  [Phyllotaxis] Stern-Brocot={sb_ok}, Resonance={res.proved}, pairs={pairs}")

    h6 = icosahedral_harmonic_l6()
    print(
        f"  [Radiolaria l=6] laplacian={laplacian_3d(h6)}, "
        f"I_h invariant={verify_icosahedral_invariance(h6)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

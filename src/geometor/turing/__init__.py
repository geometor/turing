"""Public package interface for ``geometor.turing``.

Exact symbolic reaction-diffusion eigenmodes, ``SL(2, Z)`` cylindrical
phyllotaxis lattices, Platonic spherical harmonics, and theme-adaptive
``.euclid-graphic`` SVG figure generators honoring Alan Mathison Turing's late
morphogenesis work (1950–1954).
"""

from __future__ import annotations

from .app import main, run
from .catalog import CatalogEntrySpec, assert_no_floats, load_catalog_manifest
from .figures import (
    generate_all_figures,
    render_medallion_svg,
    render_parastichy_lattice_svg,
    render_platonic_harmonic_solid_svg,
    render_ring_20_spectrum_svg,
    render_spherical_harmonics_svg,
    render_two_cell_eigenmodes_svg,
)
from .morphogenesis import (
    PHI,
    PHI_INV,
    RingMode,
    TuringRegime,
    TwoCellInstability,
    analyze_two_cell_system,
    get_six_turing_regimes,
    ring_dispersion_eigenvalues,
    ring_laplacian_spread,
    twenty_cell_ring_spectrum,
    verify_turing_two_cell_example,
)
from .phyllotaxis_lattice import (
    MATRIX_L,
    MATRIX_Q,
    MATRIX_R,
    ParastichyState,
    TripleWaveResonanceProof,
    bravais_parastichy_matrix,
    fibonacci_parastichy_chain,
    prove_stern_brocot_isomorphism,
    prove_triple_wave_resonance,
    reciprocal_flow_vectors,
)
from .spherical_modes import (
    SphericalHarmonicMode,
    get_platonic_harmonic_catalog,
    get_platonic_harmonic_mode,
    icosahedral_harmonic_l6,
    laplacian_3d,
    verify_icosahedral_invariance,
)

__version__ = "0.1.0"

__all__ = [
    "MATRIX_L",
    "MATRIX_Q",
    "MATRIX_R",
    "PHI",
    "PHI_INV",
    "CatalogEntrySpec",
    "ParastichyState",
    "RingMode",
    "SphericalHarmonicMode",
    "TripleWaveResonanceProof",
    "TuringRegime",
    "TwoCellInstability",
    "__version__",
    "analyze_two_cell_system",
    "assert_no_floats",
    "bravais_parastichy_matrix",
    "fibonacci_parastichy_chain",
    "generate_all_figures",
    "get_platonic_harmonic_catalog",
    "get_platonic_harmonic_mode",
    "get_six_turing_regimes",
    "icosahedral_harmonic_l6",
    "laplacian_3d",
    "load_catalog_manifest",
    "main",
    "prove_stern_brocot_isomorphism",
    "prove_triple_wave_resonance",
    "reciprocal_flow_vectors",
    "render_medallion_svg",
    "render_parastichy_lattice_svg",
    "render_platonic_harmonic_solid_svg",
    "render_ring_20_spectrum_svg",
    "render_spherical_harmonics_svg",
    "render_two_cell_eigenmodes_svg",
    "ring_dispersion_eigenvalues",
    "ring_laplacian_spread",
    "run",
    "twenty_cell_ring_spectrum",
    "verify_icosahedral_invariance",
    "verify_turing_two_cell_example",
]

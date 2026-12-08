:navigation: footer
:order: 60
:nav_title: Modules

=======
Modules
=======

Exact symbolic Python API for ``geometor.turing`` (Python 3.13, zero floating-point
approximations in all mathematical invariants):

- :mod:`geometor.turing` — Public package interface exporting ``__version__``, symbolic
  validators, harmonic builders, and SVG renderers.
- :mod:`geometor.turing.morphogenesis` — Exact two-cell diffusion-driven instability
  (:func:`~geometor.turing.morphogenesis.analyze_two_cell_system`,
  :func:`~geometor.turing.morphogenesis.verify_turing_two_cell_example`), discrete ring
  Laplacian spreads (:func:`~geometor.turing.morphogenesis.ring_laplacian_spread`,
  :func:`~geometor.turing.morphogenesis.twenty_cell_ring_spectrum`,
  :func:`~geometor.turing.morphogenesis.ring_dispersion_eigenvalues`), and Turing's six
  asymptotic regimes (:func:`~geometor.turing.morphogenesis.get_six_turing_regimes`).
- :mod:`geometor.turing.phyllotaxis_lattice` — Unimodular :math:`SL(2, \mathbb{Z})`
  parastichy generators (:data:`~geometor.turing.phyllotaxis_lattice.MATRIX_L`,
  :data:`~geometor.turing.phyllotaxis_lattice.MATRIX_R`,
  :data:`~geometor.turing.phyllotaxis_lattice.MATRIX_Q`), Fibonacci parastichy chains
  (:func:`~geometor.turing.phyllotaxis_lattice.fibonacci_parastichy_chain`), reciprocal
  flow vectors (:func:`~geometor.turing.phyllotaxis_lattice.reciprocal_flow_vectors`),
  Stern–Brocot isomorphism (:func:`~geometor.turing.phyllotaxis_lattice.prove_stern_brocot_isomorphism`),
  and critical-circle triple-wave resonance
  (:func:`~geometor.turing.phyllotaxis_lattice.prove_triple_wave_resonance`).
- :mod:`geometor.turing.spherical_modes` — Exact 3D symbolic Laplacian
  (:func:`~geometor.turing.spherical_modes.laplacian_3d`), canonical Platonic spherical
  harmonics (:func:`~geometor.turing.spherical_modes.get_platonic_harmonic_catalog`), and
  the unique :math:`\ell = 6` icosahedral harmonic
  (:func:`~geometor.turing.spherical_modes.icosahedral_harmonic_l6`,
  :func:`~geometor.turing.spherical_modes.verify_icosahedral_invariance`).
- :mod:`geometor.turing.figures` — Theme-adaptive 5-layer ``.euclid-graphic`` SVG figure
  generators and Pantheon medallion renderer
  (:func:`~geometor.turing.figures.generate_all_figures`).
- :mod:`geometor.turing.catalog` — Typed manifest loader
  (:class:`~geometor.turing.catalog.CatalogEntrySpec`,
  :func:`~geometor.turing.catalog.load_catalog_manifest`) and strict float guard
  (:func:`~geometor.turing.catalog.assert_no_floats`).
- :mod:`geometor.turing.app` — Command-line parser
  (:func:`~geometor.turing.app.build_parser`) and entry point
  (:func:`~geometor.turing.app.main`).

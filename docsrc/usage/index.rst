:navigation: footer
:order: 10
:nav_title: Usage

=====
Usage
=====

Run the symbolic verification suite, regenerate the calibrated ``.euclid-graphic`` SVG
figures, and build the Sphinx codex locally on Python 3.13:

Command-Line Verification
-------------------------

.. code-block:: bash

   turing --help
   uv run --no-sync pytest
   ruff check --no-cache src tests demos
   publish build --clean
   publish audit-book

Interactive Python Verification
-------------------------------

.. code-block:: python

   from pathlib import Path
   from geometor.turing import (
       generate_all_figures,
       icosahedral_harmonic_l6,
       prove_stern_brocot_isomorphism,
       prove_triple_wave_resonance,
       twenty_cell_ring_spectrum,
       verify_icosahedral_invariance,
       verify_turing_two_cell_example,
   )

   two_cell = verify_turing_two_cell_example()
   assert two_cell.critical_ratio == 49 / 25  # exact sp.Rational(49, 25)
   assert prove_stern_brocot_isomorphism()
   assert prove_triple_wave_resonance().proved

   h6 = icosahedral_harmonic_l6()
   assert verify_icosahedral_invariance(h6)

   ring_modes = twenty_cell_ring_spectrum()
   print([(m.mode_s, m.laplacian_u, m.field_label) for m in ring_modes])

   # Regenerate all SVGs + medallion into docsrc/
   generate_all_figures(Path("docsrc"))

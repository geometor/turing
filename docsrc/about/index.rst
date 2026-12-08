:navigation: header
:order: 20
:nav_title: About

=====
About
=====

.. rubric:: Exact Symbolic Morphogenesis, Phyllotaxis & Copyright-Clean Scholarship

About This Catalog
------------------

``geometor/turing`` is an eight-entry mathematical catalog and symbolic verification suite
honoring **Alan Mathison Turing**'s late theoretical biology work at the University of
Manchester (1950–1954). It unifies three mathematical pillars:

1. **Reaction-Diffusion Morphogenesis** (:mod:`geometor.turing.morphogenesis`):
   Exact rational analysis of the two-cell instability (§ 4), discrete :math:`N = 20` ring
   spread spectrum over :math:`\mathbb{Q}(\phi)` (§§ 6, 10), and the six asymptotic linear
   instability regimes (§§ 7–9).
2. **Unimodular Phyllotaxis & Triple-Wave Resonance** (:mod:`geometor.turing.phyllotaxis_lattice`):
   Exact :math:`SL(2, \mathbb{Z})` Bravais lattice transitions, isomorphism with the
   Stern–Brocot / Farey tree, Fibonacci :math:`Q`-matrix convergents, and reciprocal
   critical-circle resonance enforcing :math:`m + n = p`.
3. **Platonic Spherical Harmonics** (:mod:`geometor.turing.spherical_modes`):
   Exact homogeneous harmonic polynomials :math:`H_\ell(x, y, z)` (:math:`\ell = 1, 2, 3, 4, 6`)
   satisfying :math:`\nabla^2 H_\ell \equiv 0` and full point-group invariance
   (:math:`C_{\infty v}, D_{\infty h}, T_d, O_h, I_h`), paired with vacuated polyhedral
   radiolarian cages rendered through ``geometor.polyhedra``.

Copyright-Clean Editorial Mandate
---------------------------------

Alan Turing's 1952 Royal Society memoir (:ref:`cite-turing-1952`) remains protected under
US URAA copyright restoration through 2047, his unpublished King's College manuscripts
(:ref:`cite-turing-archive-kings`) through 2039, and co-author :ref:`person-richards`'s
writings (d. 2024) through 2094. Accordingly:

- This repository contains **zero verbatim quotations**, **zero copied prose**, and
  **zero scanned pages** from Turing (1952), Richards (1954), Wardlaw, or Saunders (1992).
- Every theorem, derivation, table, and ``.euclid-graphic`` diagram is an original
  mathematical synthesis backed by executable ``SymPy`` proofs and persistent external
  links to the Royal Society DOI and the King's College Turing Digital Archive
  (:ref:`sources`).

Repository Architecture
-----------------------

- **Exact Symbolic Engine**: ``src/geometor/turing/`` (Python 3.13, zero ``float`` / ``sp.Float`` invariants)
- **Mathematical Catalog**: ``docsrc/catalog/`` (8 standalone ``:layout: book`` entries)
- **Structured Registries**: ``resources/catalog_manifest.json``, ``resources/concordance.json``, ``resources/persons.json``, ``resources/citations.json``, ``resources/glossary.json``
- **Verification Gates**: ``pytest``, ``ruff``, ``publish build``, and ``publish audit-book``

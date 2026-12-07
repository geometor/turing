GEOMETOR • turing
=================

**Visit the Online Archive:** https://geometor.github.io/turing/

**Exact symbolic reaction-diffusion eigenmodes, SL(2, Z) phyllotaxis lattices, and Platonic spherical harmonics honoring Alan Mathison Turing's late morphogenesis work (1950–1954).**

Mission & Copyright Discipline
------------------------------

``geometor/turing`` is an eight-entry mathematical catalog in the `GEOMETOR Digital Library <https://geometor.com>`_. Because Alan Turing's 1952 Royal Society memoir (*Phil. Trans. R. Soc. Lond. B* 237) remains under US URAA copyright through 2047, his unpublished King's College manuscripts through 2039, and co-author Bernard Richards's writings through 2094, this repository is **100% copyright-clean**:

- **Zero verbatim quotations**, **zero copied prose**, and **zero scanned pages** from Turing (1952), Richards (1954), Wardlaw, or Saunders (1992).
- **100% original mathematical synthesis** verified in exact ``SymPy`` algebra over :math:`\mathbb{Q}`, :math:`\mathbb{Q}(\phi)`, :math:`\mathbb{Q}(\sqrt{3})`, and :math:`\mathbb{Q}(\phi, \sqrt{\phi+2})`, paired with persistent external provenance links to the Royal Society DOI (`10.1098/rstb.1952.0012 <https://doi.org/10.1098/rstb.1952.0012>`_) and the `King's College Turing Digital Archive <https://turingarchive.kings.cam.ac.uk/>`_.

Eight-Entry Mathematical Catalog
--------------------------------

1. **Two-Cell Diffusion-Driven Instability** (``TURING-01``) — Exact rational eigenvalues :math:`\lambda_0 = -1`, critical ratio :math:`r_c = 49/25`, coupled eigenvalues :math:`(+2, -14)`, and unstable eigenvector :math:`(3, 1)^T`.
2. **Discrete Ring Spectrum and Golden Spreads** (``TURING-02``) — Exact Rational Trigonometry spreads :math:`U_s = 4\operatorname{spread}(\pi s / 20)` proving every even mode on Turing's :math:`N = 20` ring lies in :math:`\mathbb{Q}(\phi)`.
3. **Six Asymptotic Dynamical Regimes** (``TURING-03``) — Routh–Hurwitz classification of Cases ``(a)``–``(f)`` and the two-morphogen travelling-wave obstruction.
4. **Unimodular Parastichy Matrices** (``TURING-04``) — Exact :math:`SL(2, \mathbb{Z})` Bravais transitions, Stern–Brocot tree isomorphism (:math:`J Q^2 J = R L`), and reciprocal flow vectors.
5. **Critical-Circle Triple-Wave Resonance** (``TURING-05``) — Symbolic proof that :math:`\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{0}` on :math:`|\mathbf{k}_j|^2 = k_c^2` has spread :math:`3/4` and enforces :math:`m + n = p`.
6. **Spherical Gastrulation and Lower Platonic Harmonics** (``TURING-06``) — Exact homogeneous harmonic polynomials :math:`H_\ell(x, y, z)` for :math:`\ell = 1, 2, 3, 4` (:math:`C_{\infty v}, D_{\infty h}, T_d, O_h`).
7. **Icosahedral Spherical Harmonic and Radiolarian Morphogenesis** (``TURING-07``) — Unique :math:`\ell = 6` :math:`I_h`-invariant harmonic :math:`H_6` over :math:`\mathbb{Z}[\phi]` linked to Ernst Haeckel's *Circogonia icosahedra* and *Circorrhegma dodecahedra*.
8. **Ferranti Mark I Nonlinear Computation** (``TURING-08``) — Manchester computing heritage (1951–1954), exact Nyquist Euler stability bound, and modern empirical sunflower censuses (Swinton & Ochu 2016).

Repository Contents
-------------------

- ``src/geometor/turing/`` — Exact ``SymPy`` symbolic engines (``morphogenesis``, ``phyllotaxis_lattice``, ``spherical_modes``, ``figures``, ``catalog``).
- ``docsrc/`` — Eight standalone ``:layout: book`` catalog entries, scholarly apparatus (``persons``, ``bibliography``, ``sources``, ``glossary``), and theme-adaptive ``.euclid-graphic`` SVGs compiled by `PHOTON publish <https://github.com/photon-platform/publish>`_.
- ``resources/`` — ``catalog_manifest.json``, ``concordance.json``, ``persons.json``, ``citations.json``, and ``glossary.json``.
- ``tests/`` — Comprehensive symbolic theorem, float-prohibition, manifest, and SVG validation suite.

Local Build & Verification
--------------------------

.. code-block:: bash

   uv run --no-sync pytest
   ruff check --no-cache src tests demos
   publish build --clean
   publish audit-book

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.

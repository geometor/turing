:layout: book
:type: catalog_entry
:order: 7
:title: Icosahedral Spherical Harmonic and Radiolarian Morphogenesis
:breadcrumb_title: VII. Icosahedral Radiolaria
:excerpt: Exact construction over Q(phi) of the unique degree-6 icosahedral spherical harmonic H_6(x, y, z), verified under nabla^2 H_6 = 0 and I_h generators, deriving Haeckel's Circogonia icosahedra and Circorrhegma dodecahedra.

.. _turing-07:

============================================================
Icosahedral Spherical Harmonic and Radiolarian Morphogenesis
============================================================

.. enunciation::

   Because the icosahedral point group I_h admits no nontrivial invariant spherical
   harmonic of degrees 1 through 5, degree ℓ = 6 hosts the unique lowest-order
   icosahedral harmonic H_6(x, y, z) over Z[φ] (dim H_6^{I_h} = 1). Summing homogenized
   Legendre zonal harmonics P_6 across the six golden icosahedral vertex axes yields an
   exact harmonic polynomial invariant under all 120 symmetries of I_h—reproducing Ernst
   Haeckel's Circogonia icosahedra and Circorrhegma dodecahedra from spherical
   reaction-diffusion.

.. picture:: turing_spherical_harmonics.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-07``
   * - **External Witness**
     - :ref:`cite-turing-archive-kings` (``AMT/C/27``) & :ref:`cite-richards-1954` (*The Morphogenesis of Radiolaria*)
   * - **Algebraic Field**
     - :math:`\mathbb{Q}(\phi)` (exact coefficients in :math:`\mathbb{Z}[\phi]`)
   * - **Exact SymPy Validators**
     - :func:`geometor.turing.spherical_modes.icosahedral_harmonic_l6`,
       :func:`geometor.turing.spherical_modes.verify_icosahedral_invariance`
   * - **GEOMETOR Concordance**
     - `geometor/haeckel <https://geometor.github.io/haeckel/>`_, `geometor/polyhedra <https://geometor.github.io/polyhedra/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_, `geometor/euclid <https://geometor.github.io/euclid/>`_

Why Degree Six Is the First Icosahedral Mode
--------------------------------------------

In his 1954 Manchester M.Sc. thesis (:ref:`cite-richards-1954`), supervised by
:ref:`person-turing`, :ref:`person-richards` sought to explain how microscopic floating
marine protists—specifically the Phaeodaria illustrated in :ref:`person-haeckel`'s
*Challenger* Plate 117 (:ref:`cite-haeckel-1887`) and *Kunstformen der Natur* Tafel 1
(:ref:`cite-haeckel-1899`)—precipitate siliceous skeletons with exact icosahedral and
dodecahedral symmetry (:math:`I_h`, order 120), a five-fold symmetry strictly forbidden
to periodic mineral crystals.

By representation theory of :math:`SO(3)` restricted to the icosahedral subgroup :math:`I_h`,
the invariant polynomial ring of :math:`I_h` is generated in degrees :math:`2, 6, 10, 15`.
Since degree :math:`2` yields only the trivial radial sphere :math:`r^2 = x^2 + y^2 + z^2`,
the space of :math:`I_h`-invariant harmonic polynomials vanishes for :math:`\ell = 1, 2, 3, 4, 5`
and first becomes one-dimensional at :math:`\ell = 6` (:math:`\dim \mathcal{H}_6^{I_h} = 1`),
with Laplace–Beltrami eigenvalue :math:`-\ell(\ell + 1) = -42`.

Exact Symbolic Construction Over the Golden Ring
------------------------------------------------

Let :math:`\phi = \frac{1 + \sqrt{5}}{2}` and consider the six antipodal vertex axes of
the regular icosahedron inscribed in the sphere:

.. math::

   \mathbf{v}_{1,2} = (0, \pm 1, \phi), \qquad
   \mathbf{v}_{3,4} = (\pm 1, \phi, 0), \qquad
   \mathbf{v}_{5,6} = (\phi, 0, \pm 1), \qquad
   |\mathbf{v}_j|^2 = 1 + \phi^2 = \phi + 2.

Summing the homogenized degree-6 Legendre zonal polynomial
:math:`16 r^6 P_6(t / r) = 231 t^6 - 315 t^4 r^2 + 105 t^2 r^4 - 5 r^6` along all six axes
automatically preserves both harmonicity and :math:`I_h` invariance. Clearing common golden
factors and normalizing the leading :math:`x^6` coefficient to :math:`1` produces the
exact canonical :term:`Icosahedral Harmonic` in :math:`\mathbb{Z}[\phi][x, y, z]`:

.. math::

   H_6(x, y, z)
   = (x^6 + y^6 + z^6)
   + 90\, x^2 y^2 z^2
   + (21\phi - 18)\bigl(x^4 y^2 + y^4 z^2 + z^4 x^2\bigr)
   + (3 - 21\phi)\bigl(x^2 y^4 + y^2 z^4 + z^2 x^4\bigr).

In explicit radical form (:math:`21\phi - 18 = \frac{-15 + 21\sqrt{5}}{2}` and
:math:`3 - 21\phi = \frac{-15 - 21\sqrt{5}}{2}`), both fundamental invariants hold
identically without floating-point approximation:

1. **Exact Harmonicity**: Because :math:`(21\phi - 18) + (3 - 21\phi) = -15`, the golden
   radicals cancel out of the Laplacian identically:

   .. math::

      \nabla^2 H_6
      = \bigl(30 + 2(-15)\bigr)(x^4 + y^4 + z^4)
      + \bigl(180 + 12(-15)\bigr)(x^2 y^2 + y^2 z^2 + z^2 x^2)
      \equiv 0.

2. **Exact Point-Group Invariance**: :func:`geometor.turing.spherical_modes.verify_icosahedral_invariance`
   substitutes the exact :math:`3 \times 3` symbolic generators of :math:`I_h`—the
   5-fold golden rotation :math:`R_5 \in SO(3, \mathbb{Q}(\phi))`, the 3-fold cyclic
   permutation :math:`C_3`, and central inversion :math:`-I_3`—proving
   :math:`H_6(g \mathbf{x}) - H_6(\mathbf{x}) \equiv 0` for all :math:`g \in I_h`.

Dual Radiolarian Realizations
-----------------------------

Evaluating :math:`H_6` on the unit sphere :math:`S^2` separates positive and negative
extremal basins into polar dual Platonic structures:

- **12 Positive Maxima (Icosahedral Vertices)**: Twelve radial spines / apertures at the
  vertices of the regular icosahedron—matching *Circogonia icosahedra* (:ref:`cite-haeckel-1899`,
  Tafel 1).
- **20 Negative Minima (Dodecahedral Vertices)**: Twenty dual basins centered on the
  icosahedral face normals—matching the dual pentagonal cage *Circorrhegma dodecahedra*
  (:ref:`cite-haeckel-1887`, Pl. 117), completing :ref:`person-thompson`'s Chapter IX
  mechanical analysis (:ref:`cite-thompson-1917`) with an active morphogenetic mechanism.

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Invariant
     - Exact Symbolic Value (``geometor.turing.spherical_modes``)
   * - Harmonic degree & eigenvalue
     - :math:`\ell = 6`, :math:`-\ell(\ell + 1) = -42`
   * - Invariant subspace dimension
     - :math:`\dim \mathcal{H}_6^{I_h} = 1` (unique up to scale)
   * - Coefficient ring
     - :math:`\mathbb{Z}[\phi]` (:math:`1,\; 90,\; 21\phi - 18,\; 3 - 21\phi`)
   * - Exact 3D Laplacian :math:`\nabla^2 H_6`
     - :math:`0` (verified symbolically)
   * - Exact :math:`I_h` invariance (:math:`R_5, C_3, -I_3`)
     - ``True`` (zero residual polynomial)
   * - Rendered 3D cage model
     - ``vacuate(build_catalog_solid("icosahedron"))`` (144 vertices, 180 faces)

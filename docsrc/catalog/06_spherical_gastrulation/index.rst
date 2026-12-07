:layout: book
:type: catalog_entry
:order: 6
:title: Spherical Gastrulation and Lower Platonic Harmonics
:breadcrumb_title: VI. Spherical Gastrulation
:excerpt: Exact homogeneous harmonic polynomials of degrees l = 1, 2, 3, 4 on the sphere S^2, formalizing Turing's Section 12 blastula gastrulation axis alongside tetrahedral (T_d) and octahedral (O_h) radiolarian symmetries.

.. _turing-06:

===================================================
Spherical Gastrulation and Lower Platonic Harmonics
===================================================

.. enunciation::

   On a spherical shell of radius R, the Laplace–Beltrami operator diagonalizes in exact
   homogeneous harmonic polynomials H_ℓ(x, y, z) with eigenvalue -ℓ(ℓ + 1)/R² and
   multiplicity 2ℓ + 1. Degree ℓ = 1 breaks spherical symmetry along a unique gastrulation
   axis (C_∞v); ℓ = 2 produces bipolar axial elongation (D_∞h); ℓ = 3 yields the unique
   tetrahedral mode xyz (T_d); and ℓ = 4 yields the unique octahedral mode
   x⁴ + y⁴ + z⁴ − 3(x²y² + y²z² + z²x²) (O_h).

.. picture:: turing_octahedral_mode.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-06``
   * - **External Witness**
     - :ref:`cite-turing-1952`, § 12 (`DOI: 10.1098/rstb.1952.0012 <https://doi.org/10.1098/rstb.1952.0012>`_) & :ref:`cite-richards-1954`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (exact integer polynomial coefficients)
   * - **Exact SymPy Validator**
     - :func:`geometor.turing.spherical_modes.get_platonic_harmonic_catalog`
   * - **GEOMETOR Concordance**
     - `geometor/haeckel <https://geometor.github.io/haeckel/>`_, `geometor/polyhedra <https://geometor.github.io/polyhedra/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_

Laplace–Beltrami Eigenmodes on the Sphere
-----------------------------------------

In Section 12 of :ref:`cite-turing-1952`, :ref:`person-turing` lifted reaction-diffusion
theory from a 1D ring to a 2D spherical shell :math:`S^2` of radius :math:`R`, modeling
the earliest symmetry-breaking step of animal embryology—the transition of a hollow
spherical blastula into an axially polarized gastrula. Replacing the discrete ring
Laplacian :math:`-U_s` (:ref:`turing-02`) by the spherical Laplace–Beltrami operator
:math:`\nabla_{S^2}^2`, every spatial eigenmode is the restriction to :math:`x^2 + y^2 + z^2 = R^2`
of a homogeneous polynomial :math:`H_\ell(x, y, z)` of degree :math:`\ell` satisfying
Laplace's equation (:term:`Spherical Harmonic`):

.. math::

   \nabla^2 H_\ell
   = \frac{\partial^2 H_\ell}{\partial x^2}
   + \frac{\partial^2 H_\ell}{\partial y^2}
   + \frac{\partial^2 H_\ell}{\partial z^2} \equiv 0,
   \qquad
   \nabla_{S^2}^2 \bigl(H_\ell|_{S^2}\bigr) = -\frac{\ell(\ell + 1)}{R^2} H_\ell|_{S^2}.

Thus the coupled :math:`2 \times 2` growth matrix for angular degree :math:`\ell` takes the
identical algebraic form :math:`M_\ell = J_0 - \frac{\ell(\ell + 1)}{R^2} \operatorname{diag}(\mu, \nu)`.
When a spherical embryo grows steadily in radius :math:`R`, the effective spectral
abscissa :math:`U_\ell = \ell(\ell + 1)/R^2` sweeps past the Turing instability peak
:math:`U^*` in exact integer order :math:`\ell = 1, 2, 3, 4, \dots`.

Exact Harmonic Polynomials for Degrees 1 through 4
--------------------------------------------------

Each of the first four nontrivial degrees defines a canonical morphological symmetry
class verified symbolically by :func:`geometor.turing.spherical_modes.laplacian_3d`:

1. **Dipole Gastrulation Mode** (:math:`\ell = 1`, :math:`C_{\infty v}`):

   .. math::

      H_1(x, y, z) = z, \qquad \nabla^2 H_1 = 0.

   Breaks :math:`SO(3)` rotational symmetry into a single polar axis distinguishing animal
   and vegetal poles (corresponding to :ref:`person-haeckel`'s *Gastraea* and
   *Monaxonia allopola*).

2. **Quadrupole Axial Elongation** (:math:`\ell = 2`, :math:`D_{\infty h}`):

   .. math::

      H_2(x, y, z) = 2 z^2 - x^2 - y^2, \qquad \nabla^2 H_2 = 4 - 2 - 2 = 0.

   Produces symmetric prolate or oblate spindle polarization (*Monaxonia isopola*).

3. **Tetrahedral Harmonic** (:math:`\ell = 3`, :math:`T_d`):

   .. math::

      H_3(x, y, z) = x y z, \qquad \nabla^2 H_3 = 0.

   Realizes four symmetrically placed maxima at the vertices of a regular tetrahedron
   :math:`(\pm 1, \pm 1, \pm 1)` with even sign product—directly matching :ref:`person-haeckel`'s
   *Callimitra carolotae* (*Kunstformen der Natur*, Tafel 31; *Challenger* Pl. 63,
   :ref:`cite-haeckel-1887`).

   .. picture:: turing_tetrahedral_mode.svg

4. **Octahedral / Cubic Harmonic** (:math:`\ell = 4`, :math:`O_h`):

   .. math::

      H_4(x, y, z) = x^4 + y^4 + z^4 - 3\bigl(x^2 y^2 + y^2 z^2 + z^2 x^2\bigr).

   Its exact Laplacian vanishes identically:

   .. math::

      \nabla^2 H_4
      = 12(x^2 + y^2 + z^2) - 3 \cdot 2\bigl((y^2 + z^2) + (z^2 + x^2) + (x^2 + y^2)\bigr)
      = 0.

   Its six positive maxima on :math:`S^2` lie precisely on the coordinate axes
   :math:`(\pm 1, 0, 0), (0, \pm 1, 0), (0, 0, \pm 1)`—reproducing the octahedral
   radiolarian *Circoporus octahedrus* and *Hexacontium* documented in :ref:`cite-haeckel-1887`
   and :ref:`cite-haeckel-1899` and modeled by :ref:`person-richards` (:ref:`cite-richards-1954`).

Machine-Verified Lower Spherical Harmonics
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 10 14 26 20 30

   * - Degree :math:`\ell`
     - Group
     - Exact Polynomial :math:`H_\ell(x, y, z)`
     - Eigenvalue :math:`-\ell(\ell+1)`
     - Morphological Correlate
   * - ``1``
     - :math:`C_{\infty v}`
     - :math:`z`
     - :math:`-2`
     - Gastrulation blastopore axis
   * - ``2``
     - :math:`D_{\infty h}`
     - :math:`2z^2 - x^2 - y^2`
     - :math:`-6`
     - Bipolar spindle (*Monaxonia isopola*)
   * - ``3``
     - :math:`T_d`
     - :math:`xyz`
     - :math:`-12`
     - *Callimitra carolotae* (Tafel 31)
   * - ``4``
     - :math:`O_h`
     - :math:`x^4 + y^4 + z^4 - 3(x^2 y^2 + y^2 z^2 + z^2 x^2)`
     - :math:`-20`
     - *Circoporus octahedrus* (*Challenger* Pl. 117)

:layout: book
:type: catalog_entry
:order: 3
:title: Six Asymptotic Dynamical Regimes
:breadcrumb_title: III. Six Dynamical Regimes
:excerpt: Algebraic classification of Turing's six linear instability regimes (a)-(f) across stationary vs. oscillatory onset and long, short, and finite characteristic wavelengths.

.. _turing-03:

================================
Six Asymptotic Dynamical Regimes
================================

.. enunciation::

   Varying the chemical reaction Jacobian and diffusion tensor of a ring of cells yields
   exactly six qualitative onset classes (a)–(f), partitioned by two independent algebraic
   invariants: whether the dominant eigenvalue crosses the imaginary axis as a real root
   (stationary) or complex conjugate pair (oscillatory), and whether the maximizing
   Laplacian parameter U* occurs at U* = 0, U* = 4, or an interior wavelength 0 < U* < 4.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-03``
   * - **External Witness**
     - :ref:`cite-turing-1952`, §§ 7–9 (`DOI: 10.1098/rstb.1952.0012 <https://doi.org/10.1098/rstb.1952.0012>`_) · :ref:`source-royal-society-1952`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (Routh–Hurwitz trace, determinant, and discriminant criteria)
   * - **Exact SymPy Validator**
     - :func:`geometor.turing.morphogenesis.get_six_turing_regimes`
   * - **GEOMETOR Concordance**
     - `geometor/haeckel <https://geometor.github.io/haeckel/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_

Spectral Classification of Linear Onset
---------------------------------------

For a general system of :math:`m \ge 2` morphogens on a discrete ring with Laplacian
spectrum :math:`U \in [0, 4]`, the temporal growth exponent :math:`\lambda(U)` satisfies
the characteristic equation

.. math::

   \det\!\bigl(J_0 - U D - \lambda I_m\bigr) = 0,
   \qquad D = \operatorname{diag}(d_1, d_2, \dots, d_m), \quad d_j \ge 0.

As a physiological control parameter slowly drifts across the stability threshold, the
first mode :math:`U^* \in [0, 4]` for which :math:`\operatorname{Re}\lambda(U^*)` turns
positive determines the macroscopic pattern that emerges from microscopic noise. Two
structural dichotomies exhaust the generic possibilities:

1. **Temporal Character**:

   - **Stationary** (:math:`\operatorname{Im}\lambda(U^*) = 0`): a single real eigenvalue
     passes through zero, freezing a static chemical wave into the tissue.
   - **Oscillatory** (:math:`\operatorname{Im}\lambda(U^*) = \pm \omega \ne 0`): a complex
     conjugate pair crosses the imaginary axis (Hopf / wave bifurcation), driving periodic
     temporal cycling or propagating waves.

2. **Spatial Wavelength Character**:

   - **Extreme long wavelength** (:math:`U^* = 0`, :math:`s = 0`): spatially uniform drift
     or synchronized oscillation across all cells simultaneously.
   - **Extreme short wavelength** (:math:`U^* = 4`, :math:`s = N/2`): maximum-frequency
     alternation between immediate neighboring cells (checkerboard / salt-and-pepper).
   - **Finite characteristic wavelength** (:math:`0 < U^* < 4`): an intrinsic chemical
     length scale emerges independent of overall organ size.

Two-Morphogen Obstruction for Travelling Waves
----------------------------------------------

When only :math:`m = 2` morphogens interact, the trace of :math:`M(U) = J_0 - U\operatorname{diag}(\mu, \nu)`
is strictly decreasing in :math:`U`:

.. math::

   \operatorname{tr} M(U) = \operatorname{tr} J_0 - (\mu + \nu) U < \operatorname{tr} J_0 < 0
   \qquad (\forall\, U > 0).

Because a complex conjugate pair has real part :math:`\operatorname{Re}\lambda(U) = \tfrac{1}{2}\operatorname{tr} M(U)`,
no two-morphogen system that is homogeneously stable can ever undergo an oscillatory
instability at :math:`U > 0` (Cases ``e`` and ``f``). Consequently, Turing proved that
**travelling finite-wavelength waves (Case f)** require at least **three** coupled
morphogens (:math:`m \ge 3`), where the Routh–Hurwitz cubic criterion permits a conjugate
pair to cross the imaginary axis at :math:`U^* > 0` while remaining stable at :math:`U = 0`.

Taxonomy of Turing's Six Regimes (a)–(f)
----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 8 24 14 26 28

   * - Code
     - Regime Name
     - Temporal Type
     - Algebraic Onset Condition
     - Morphological Phenomenon
   * - ``(a)``
     - Stationary Long-Wavelength Drift
     - Stationary
     - Real root crosses :math:`0` at :math:`U^* = 0` (:math:`\det J_0 = 0`).
     - Uniform global shift in cell concentration across the tissue.
   * - ``(b)``
     - Oscillatory Long-Wavelength Synchronization
     - Oscillatory
     - Conjugate pair crosses at :math:`U^* = 0` (:math:`\operatorname{tr} J_0 = 0`, :math:`\det J_0 > 0`).
     - Spatially synchronous biochemical clock / uniform pulsing.
   * - ``(c)``
     - Stationary Short-Wavelength Alternation
     - Stationary
     - Real root peaks at Nyquist limit :math:`U^* = 4`.
     - Neighbor-to-neighbor checkerboard differentiation.
   * - ``(d)``
     - **Stationary Finite-Wavelength Pattern**
     - Stationary
     - Real root peaks at interior :math:`0 < U^* < 4` with :math:`\nu / \mu > r_c`.
     - *Hydra* tentacle whorls, woodruff leaves, dappled pigmentation, radiolarian pores.
   * - ``(e)``
     - Oscillatory Short-Wavelength Alternation
     - Oscillatory
     - Conjugate pair crosses at :math:`U^* = 4` (requires :math:`m \ge 3`).
     - Anti-phase oscillation between adjacent cells.
   * - ``(f)``
     - Oscillatory Finite-Wavelength Travelling Waves
     - Oscillatory
     - Conjugate pair crosses at interior :math:`0 < U^* < 4` (requires :math:`m \ge 3`).
     - Propagating periodic waves encircling a ring or flagellum.

Regime ``(d)`` provides the core morphogenetic engine for Turing's subsequent phyllotaxis
(:ref:`turing-04`, :ref:`turing-05`) and spherical radiolarian models (:ref:`turing-06`,
:ref:`turing-07`), connecting directly to the periodic organic symmetries cataloged by
:ref:`person-haeckel` and :ref:`person-thompson`.

:layout: book
:type: catalog_entry
:order: 8
:title: Ferranti Mark I Nonlinear Computation and Modern Verification
:breadcrumb_title: VIII. Ferranti Mark I Computation
:excerpt: Historical and mathematical bridge from Alan Turing and Bernard Richards's Manchester Ferranti Mark I morphogenesis simulations (1951-1954) to modern empirical sunflower censuses and exact symbolic verification.

.. _turing-08:

=============================================================
Ferranti Mark I Nonlinear Computation and Modern Verification
=============================================================

.. enunciation::

   While linear dispersion theory predicts onset wavelength and symmetry class, final
   biological pattern selection—amplitude saturation, phase locking, and defect annealing—
   requires nonlinear integration. Between 1951 and 1954, Alan Turing and Bernard Richards
   pioneered electronic computational biology on the Manchester Ferranti Mark I, a program
   extended in the twenty-first century by large-scale sunflower parastichy censuses and
   exact computer-algebra verification.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-08``
   * - **External Witnesses**
     - :ref:`cite-turing-1952` (§ 10), :ref:`cite-turing-archive-kings` (``AMT/B/22``, ``AMT/C/28``, ``AMT/K/3``), & :ref:`cite-swinton-ochu-2016`
   * - **Algebraic & Empirical Scope**
     - Exact finite-difference spectral validation + empirical Fibonacci/Lucas parastichy statistics
   * - **Exact SymPy Validators**
     - :func:`geometor.turing.morphogenesis.ring_dispersion_eigenvalues`,
       :func:`geometor.turing.phyllotaxis_lattice.bravais_parastichy_matrix`
   * - **GEOMETOR Concordance**
     - `geometor/phyllotaxis <https://geometor.github.io/phyllotaxis/>`_, `geometor/trees <https://geometor.github.io/trees/>`_, `geometor/knott <https://geometor.github.io/knott/>`_

Pioneering Computational Biology at Manchester (1951–1954)
----------------------------------------------------------

Linearized reaction-diffusion models (:ref:`turing-01`–:ref:`turing-03`) describe the
initial exponential departure from uniformity, but biological concentrations must remain
non-negative (:math:`X, Y \ge 0`) and saturate at bounded physiological levels. Recognizing
that nonlinear partial differential equations on rings, planar patches, and spheres admit
no general closed-form analytic trajectory, :ref:`person-turing` turned directly to the
newly installed :term:`Ferranti Mark I` at the University of Manchester.

Across the archival folders preserved by :ref:`person-gandy` (``AMT/B/22``, ``AMT/C/28``,
and ``AMT/K/3`` in :ref:`source-kings-college-turing-archive`), Turing and
:ref:`person-richards` implemented some of the earliest numerical PDE simulations in
scientific computing history:

1. **Nonlinear 20-Cell Ring Integration**: Advancing finite-difference time steps on
   the :math:`N = 20` discrete ring (:ref:`turing-02`) with quadratic autocatalysis and
   zero-floor concentration clamping, verifying that stationary multi-lobed patterns
   stabilize near the linearly predicted wavelength.
2. **Two-Dimensional Dappled-Pattern Grids**: Evolving discrete planar lattices to model
   animal coat mottling (such as dappling on cattle) from noisy initial conditions—an
   early direct simulation of 2D Turing pattern formation.
3. **Spherical Harmonic Summation for Radiolaria**: Evaluating degree-:math:`\ell`
   spherical harmonic superpositions (:ref:`turing-06`, :ref:`turing-07`) on spherical
   grids to chart contour lobes matching :ref:`person-haeckel`'s *Challenger* specimens.

Discrete Spectral Stability Criterion
-------------------------------------

For an explicit forward-Euler finite-difference scheme with time step :math:`\Delta t` on
the :math:`N`-cell ring, the discrete update operator for Fourier mode :math:`s` is
:math:`I_2 + \Delta t M_s`, where :math:`M_s = J_0 - U_s \operatorname{diag}(\mu, \nu)`.
Exact spectral stability of high-frequency Nyquist modes (:math:`U_{N/2} = 4`) requires
every eigenvalue :math:`\lambda_{\pm}(U_s)` to satisfy

.. math::

   \bigl|1 + \Delta t\,\lambda_{\pm}(U_s)\bigr| < 1
   \quad \text{for all stable modes, i.e.,} \quad
   \Delta t < \frac{2}{\max_s \bigl|\lambda_-(U_s)\bigr|}.

Using Turing's § 4 parameters (:math:`a = 5, b = -6, c = 6, d = -7, \mu = \tfrac{1}{2}, \nu = \tfrac{9}{2}`),
at the Nyquist limit :math:`U = 4`, :math:`\operatorname{tr} M(4) = -22` and
:math:`\det M(4) = -39`, giving the exact contracting eigenvalue

.. math::

   \lambda_-(4) = -11 - 4\sqrt{10} \approx -23.649,

which strictly bounds the explicit Euler step size at
:math:`\Delta t < \frac{2}{11 + 4\sqrt{10}} = \frac{8\sqrt{10} - 22}{39}`
(exact algebraic rationalization in :math:`\mathbb{Q}(\sqrt{10})`).

Empirical Legacy: Turing's Sunflowers (2016)
--------------------------------------------

Turing's late Manchester correspondence with :ref:`person-wardlaw` also proposed testing
whether real sunflower (*Helianthus annuus*) capitula exhibit not only canonical Fibonacci
parastichy pairs (:math:`(21, 34), (34, 55), (55, 89)`) but also Lucas numbers
(:math:`(18, 29), (29, 47), (47, 76)`) and anomalous transitions predicted by competing
Stern–Brocot lattice paths (:ref:`turing-04`). Six decades later, Jonathan Swinton,
Erinma Ochu, and the Manchester Museum of Science and Industry Turing's Sunflowers
Consortium (:ref:`cite-swinton-ochu-2016`) analyzed 657 empirical capitula grown by
citizen scientists, documenting predominant Fibonacci structure alongside genuine Lucas,
double-Fibonacci, and transitional parastichy architectures—directly confirming the
richness of Turing's unimodular lattice framework.

Exact Symbolic Verification Summary
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Verification Layer
     - Exact Guarantee in ``geometor.turing``
   * - Zero-float algebraic guard
     - Every mathematical input and invariant passes :func:`geometor.turing.catalog.assert_no_floats`.
   * - Ring Nyquist dispersion at :math:`U = 4`
     - :math:`\lambda_{\pm}(4) = -11 \pm 4\sqrt{10}` (exact in :math:`\mathbb{Q}(\sqrt{10})`).
   * - Explicit Euler step-size bound
     - :math:`\Delta t_{\max} = \dfrac{8\sqrt{10} - 22}{39}` (rationalized denominator).
   * - Stern–Brocot & non-Fibonacci paths
     - Arbitrary words in :math:`\{L, R\}^*` verified unimodular (:math:`\det = +1`) via :func:`geometor.turing.phyllotaxis_lattice.bravais_parastichy_matrix`.
   * - Copyright cleanliness
     - 100% original symbolic exposition; zero copied prose or scans from 1952–1992 copyrighted sources.

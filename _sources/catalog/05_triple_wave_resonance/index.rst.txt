:layout: book
:type: catalog_entry
:order: 5
:title: Critical-Circle Triple-Wave Resonance
:breadcrumb_title: V. Triple-Wave Resonance
:excerpt: Exact symbolic proof that quadratic nonlinear coupling of three morphogen plane waves on the Turing instability circle forms an equilateral triangle of spread 3/4 and enforces the Fibonacci transition law m + n = p.

.. _turing-05:

=====================================
Critical-Circle Triple-Wave Resonance
=====================================

.. enunciation::

   On a cylindrical shoot apex, three morphogen plane waves with wavevectors k₁, k₂, k₃
   lying on the Turing critical instability circle ‖k_j‖² = k_c² satisfy quadratic
   nonlinear resonance k₁ + k₂ + k₃ = 0 if and only if they form an equilateral triangle
   (k₁ · k₂ = -½ k_c², Rational Trigonometry spread s = 3/4) whose integer azimuthal
   wavenumbers obey the Fibonacci parastichy addition rule p = m + n.

.. picture:: turing_parastichy_lattice.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-05``
   * - **External Witness**
     - :ref:`cite-turing-archive-kings`, ``AMT/C/26`` (*Phyllotaxis, Part II*) & ``AMT/C/24`` (*Outline of the Development of the Daisy*) · :ref:`source-kings-college-turing-archive`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}(\sqrt{3})` and exact symbolic integer ring :math:`\mathbb{Z}[m, n]`
   * - **Exact SymPy Validator**
     - :func:`geometor.turing.phyllotaxis_lattice.prove_triple_wave_resonance`
   * - **GEOMETOR Concordance**
     - `geometor/phyllotaxis <https://geometor.github.io/phyllotaxis/>`_, `geometor/wildberger <https://geometor.github.io/wildberger/>`_, `geometor/trees <https://geometor.github.io/trees/>`_

From Linear Instability Circle to Nonlinear Pattern Selection
-------------------------------------------------------------

In Part II of his unfinished phyllotaxis treatise (``AMT/C/26``) and his joint outline
with :ref:`person-wardlaw` (``AMT/C/24``), :ref:`person-turing` asked how a chemical
reaction-diffusion system operating in stationary finite-wavelength Regime ``(d)``
(:ref:`turing-03`) dynamically selects hexagonal lattices and successive Fibonacci
parastichy pairs as a botanical shoot apex grows in circumference.

Near linear instability onset on an isotropic cylindrical surface, the dispersion
relation depends only on the squared wavenumber (quadrance) :math:`|\mathbf{k}|^2 = k_c^2`.
Every :term:`Flow Vector` :math:`\mathbf{k}_j = (m_j, \kappa_j)^T` on the critical circle
of radius :math:`k_c` grows at the same maximal linear rate. The degeneracy is broken by
the leading **quadratic nonlinearity** of the chemical kinetics: the product of two plane
waves :math:`e^{i \mathbf{k}_1 \cdot \mathbf{x}}` and :math:`e^{i \mathbf{k}_2 \cdot \mathbf{x}}`
drives the sum wavevector :math:`\mathbf{k}_1 + \mathbf{k}_2`. This nonlinear forcing is
itself resonant on the critical circle if and only if there exists a third critical mode
:math:`\mathbf{k}_3` satisfying the :term:`Triple-Wave Resonance` closure condition:

.. math::

   \mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{0},
   \qquad
   |\mathbf{k}_1|^2 = |\mathbf{k}_2|^2 = |\mathbf{k}_3|^2 = k_c^2.

Exact Equilateral Spread and Parastichy Addition Proof
------------------------------------------------------

Writing the azimuthal integer components as :math:`(m, n, -p)` and axial wavenumbers as
:math:`(\kappa_1, \kappa_2, \kappa_3)`, componentwise closure immediately enforces:

.. math::

   m + n - p = 0 \implies p = m + n,
   \qquad
   \kappa_3 = -(\kappa_1 + \kappa_2).

Next, expand the equal-quadrance identity :math:`|\mathbf{k}_3|^2 = |\mathbf{k}_1 + \mathbf{k}_2|^2`:

.. math::

   k_c^2 = |\mathbf{k}_1|^2 + 2\,\mathbf{k}_1 \cdot \mathbf{k}_2 + |\mathbf{k}_2|^2
         = 2 k_c^2 + 2\,\mathbf{k}_1 \cdot \mathbf{k}_2
   \implies
   \mathbf{k}_1 \cdot \mathbf{k}_2 = -\frac{1}{2} k_c^2.

By Rational Trigonometry, the exact :term:`Spread` between any pair of resonant flow
vectors is therefore

.. math::

   s(\mathbf{k}_1, \mathbf{k}_2)
   = 1 - \frac{(\mathbf{k}_1 \cdot \mathbf{k}_2)^2}{|\mathbf{k}_1|^2 |\mathbf{k}_2|^2}
   = 1 - \left(-\frac{1}{2}\right)^2
   = \frac{3}{4},

corresponding to an exact :math:`120^\circ` equilateral triad in reciprocal space and an
exact hexagonal peak array in real space.

Dynamic Fibonacci Rising Transitions
------------------------------------

On a growing shoot apex of slowly increasing circumference :math:`C(t)`, the allowed
azimuthal wavenumbers lie on quantized vertical lines :math:`m / C(t)`. When an active
parastichy pair :math:`(m, n)` drifts across the critical circle, quadratic triple-wave
resonance feeds energy directly into the third mode :math:`p = m + n`. Once the apex
widens sufficiently that the smallest wavenumber :math:`m` exits the unstable annulus,
the surviving resonant pair locks into :math:`(n, m + n)`—generating an unbroken dynamical
cascade along the unimodular Fibonacci chain of :ref:`turing-04`:

.. math::

   (1, 2) \longrightarrow (2, 3) \longrightarrow (3, 5) \longrightarrow (5, 8)
   \longrightarrow (8, 13) \longrightarrow (13, 21) \longrightarrow (21, 34) \longrightarrow \cdots

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Invariant
     - Exact Symbolic Value (``geometor.turing.phyllotaxis_lattice``)
   * - Closure identity :math:`\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3`
     - :math:`(0,\; 0)^T`
   * - Forced third azimuthal index :math:`p`
     - :math:`m + n`
   * - Inner product on critical circle :math:`\mathbf{k}_1 \cdot \mathbf{k}_2`
     - :math:`-\dfrac{1}{2} k_c^2`
   * - Rational Trigonometry pairwise spread
     - :math:`\dfrac{3}{4}` (exact equilateral triangle, :math:`120^\circ`)
   * - Real-space superposed peak geometry
     - Hexagonal primordium lattice with continuous :math:`(m, n) \to (n, m+n)` transitions

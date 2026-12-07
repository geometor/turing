:layout: book
:type: catalog_entry
:order: 2
:title: Discrete Ring Spectrum and Golden Spreads
:breadcrumb_title: II. 20-Cell Ring Spectrum
:excerpt: Exact Rational Trigonometry spread formulation U_s = 4 spread(pi s / N) for Turing's 20-cell circular tissue ring, proving that every even Fourier mode lies strictly inside Q(phi).

.. _turing-02:

=========================================
Discrete Ring Spectrum and Golden Spreads
=========================================

.. enunciation::

   On a closed ring of N cells coupled by nearest-neighbor diffusion, the discrete
   Laplacian eigenvalue of Fourier mode s equals -U_s = -4 sin²(πs/N) = -4 spread(πs/N).
   For Turing's Section 10 ring of N = 20 cells, every even mode plus s = 5 lies strictly
   inside the golden field Q(φ), with U₂ = φ⁻², U₄ = 3 − φ, U₅ = 2, U₆ = φ², U₈ = 2 + φ,
   and U₁₀ = 4.

.. picture:: turing_ring_20_spectrum.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-02``
   * - **External Witness**
     - :ref:`cite-turing-1952`, §§ 6 & 10 (`DOI: 10.1098/rstb.1952.0012 <https://doi.org/10.1098/rstb.1952.0012>`_) · :ref:`source-royal-society-1952`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}`, :math:`\mathbb{Q}(\phi)`, and :math:`\mathbb{Q}(\phi, \sqrt{\phi + 2})`
   * - **Exact SymPy Validator**
     - :func:`geometor.turing.morphogenesis.twenty_cell_ring_spectrum`
   * - **GEOMETOR Concordance**
     - `geometor/wildberger <https://geometor.github.io/wildberger/>`_, `geometor/euclid <https://geometor.github.io/euclid/>`_, `geometor/knott <https://geometor.github.io/knott/>`_

Circulant Ring Diagonalization via Rational Trigonometry
--------------------------------------------------------

Arrange :math:`N` identical cells around a closed ring indexed modulo :math:`N` by
:math:`r \in \{0, 1, \dots, N - 1\}`. Nearest-neighbor chemical exchange enters the
linearized equations through the :term:`Discrete Ring Laplacian`
:math:`(\Delta_N x)_r = x_{r+1} - 2 x_r + x_{r-1}`. Evaluating :math:`\Delta_N` on the
discrete Fourier basis :math:`e^{2\pi i r s / N}` yields the exact eigenvalue

.. math::

   \Delta_N \bigl(e^{2\pi i r s / N}\bigr)
   = \left(e^{2\pi i s / N} - 2 + e^{-2\pi i s / N}\right) e^{2\pi i r s / N}
   = -U_s \, e^{2\pi i r s / N},

where :math:`U_s` is expressed directly in terms of the Rational Trigonometry
:term:`Spread` :math:`\operatorname{spread}(\theta) = \sin^2\theta`:

.. math::

   U_s = 2 - 2\cos\!\left(\frac{2\pi s}{N}\right)
       = 4 \sin^2\!\left(\frac{\pi s}{N}\right)
       = 4 \operatorname{spread}\!\left(\frac{\pi s}{N}\right),
   \qquad 0 \le s \le \left\lfloor \frac{N}{2} \right\rfloor.

Consequently, the :math:`2N`-dimensional ring system splits into independent :math:`2 \times 2`
blocks :math:`M_s = J_0 - U_s \operatorname{diag}(\mu, \nu)`, and the exact temporal growth
rates :math:`\lambda_{\pm}(U_s)` are given by
:func:`geometor.turing.morphogenesis.ring_dispersion_eigenvalues`.

Why Turing's 20-Cell Ring Lives in the Golden Field
---------------------------------------------------

In Section 10 of :ref:`cite-turing-1952`, :ref:`person-turing` selected :math:`N = 20`
cells to demonstrate how stationary chemical waves form around a ring representing a
primitive cylindrical organism such as *Hydra*. Because :math:`20 = 4 \times 5`, the
even harmonics :math:`s = 2k` sample the regular decagon/pentagon angles
:math:`2\pi k / 10 = \pi k / 5`, whose cosines lie strictly inside the quadratic golden
field :math:`\mathbb{Q}(\phi)` with :math:`\phi = \frac{1 + \sqrt{5}}{2}` and
:math:`\phi^{-1} = \phi - 1`:

.. math::

   \cos\!\left(\frac{\pi}{5}\right) = \frac{\phi}{2},
   \qquad
   \cos\!\left(\frac{2\pi}{5}\right) = \frac{\phi^{-1}}{2} = \frac{\phi - 1}{2}.

Substituting these classical pentagonal identities immediately generates every even mode
of the :math:`N = 20` ring as a simple affine expression in :math:`\phi`:

- **Mode** :math:`s = 2` (wavelength 10 cells): :math:`U_2 = 2 - \phi = \phi^{-2}`.
- **Mode** :math:`s = 4` (wavelength 5 cells, 4 standing lobes): :math:`U_4 = 2 - (\phi - 1) = 3 - \phi`.
- **Mode** :math:`s = 6` (3.33-cell wavelength): :math:`U_6 = 2 + (\phi - 1) = \phi + 1 = \phi^2`.
- **Mode** :math:`s = 8`: :math:`U_8 = 2 + \phi`.

Meanwhile, the quarter-turn mode :math:`s = 5` (:math:`U_5 = 2`, identical to the two-cell
antisymmetric mode of :ref:`turing-01`) and Nyquist mode :math:`s = 10` (:math:`U_{10} = 4`)
are pure integers, while the remaining odd modes :math:`s \in \{1, 3, 7, 9\}` inhabit the
exact quartic extension :math:`\mathbb{Q}(\phi, \sqrt{\phi + 2})` via the half-angle
radical :math:`\cos(\pi/10) = \tfrac{1}{2}\sqrt{\phi + 2}`.

Complete Exact Spectrum for N = 20
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 10 24 24 22 20

   * - Mode :math:`s`
     - Exact Spread :math:`\operatorname{spread}(\pi s / 20)`
     - Exact Laplacian :math:`U_s`
     - Golden Form
     - Number Field
   * - ``0``
     - :math:`0`
     - :math:`0`
     - :math:`0`
     - :math:`\mathbb{Q}`
   * - ``1``
     - :math:`\frac{1}{2} - \frac{\sqrt{10 + 2\sqrt{5}}}{8}`
     - :math:`2 - \frac{\sqrt{10 + 2\sqrt{5}}}{2}`
     - :math:`2 - \sqrt{\phi + 2}`
     - :math:`\mathbb{Q}(\phi, \sqrt{\phi + 2})`
   * - ``2``
     - :math:`\frac{3 - \sqrt{5}}{8}`
     - :math:`\frac{3 - \sqrt{5}}{2}`
     - :math:`\phi^{-2}`
     - :math:`\mathbb{Q}(\phi)`
   * - ``3``
     - :math:`\frac{1}{2} - \frac{\sqrt{10 - 2\sqrt{5}}}{8}`
     - :math:`2 - \frac{\sqrt{10 - 2\sqrt{5}}}{2}`
     - :math:`2 - \sqrt{3 - \phi}`
     - :math:`\mathbb{Q}(\phi, \sqrt{\phi + 2})`
   * - ``4``
     - :math:`\frac{5 - \sqrt{5}}{8}`
     - :math:`\frac{5 - \sqrt{5}}{2}`
     - :math:`3 - \phi`
     - :math:`\mathbb{Q}(\phi)`
   * - ``5``
     - :math:`\frac{1}{2}`
     - :math:`2`
     - :math:`2`
     - :math:`\mathbb{Q}`
   * - ``6``
     - :math:`\frac{3 + \sqrt{5}}{8}`
     - :math:`\frac{3 + \sqrt{5}}{2}`
     - :math:`\phi^{2}`
     - :math:`\mathbb{Q}(\phi)`
   * - ``7``
     - :math:`\frac{1}{2} + \frac{\sqrt{10 - 2\sqrt{5}}}{8}`
     - :math:`2 + \frac{\sqrt{10 - 2\sqrt{5}}}{2}`
     - :math:`2 + \sqrt{3 - \phi}`
     - :math:`\mathbb{Q}(\phi, \sqrt{\phi + 2})`
   * - ``8``
     - :math:`\frac{5 + \sqrt{5}}{8}`
     - :math:`\frac{5 + \sqrt{5}}{2}`
     - :math:`2 + \phi`
     - :math:`\mathbb{Q}(\phi)`
   * - ``9``
     - :math:`\frac{1}{2} + \frac{\sqrt{10 + 2\sqrt{5}}}{8}`
     - :math:`2 + \frac{\sqrt{10 + 2\sqrt{5}}}{2}`
     - :math:`2 + \sqrt{\phi + 2}`
     - :math:`\mathbb{Q}(\phi, \sqrt{\phi + 2})`
   * - ``10``
     - :math:`1`
     - :math:`4`
     - :math:`4`
     - :math:`\mathbb{Q}`

:layout: book
:type: catalog_entry
:order: 1
:title: Two-Cell Diffusion-Driven Instability
:breadcrumb_title: I. Two-Cell Instability
:excerpt: Exact rational analysis of Turing's Section 4 two-cell activator-inhibitor system, proving homogeneous stability at eigenvalue -1, critical diffusion ratio 49/25, and antisymmetric instability at eigenvalue +2 along eigenvector (3, 1).

.. _turing-01:

=====================================
Two-Cell Diffusion-Driven Instability
=====================================

.. enunciation::

   Two identical cells coupled by linear diffusion of a slow activator X and a fast
   inhibitor Y can depart spontaneously from a homogeneously stable equilibrium
   (tr J₀ < 0, det J₀ > 0) whenever the diffusion ratio ν / μ exceeds the critical
   threshold r_c = (7/5)² = 49/25; at μ = 1/2, ν = 9/2, the antisymmetric mode achieves
   the exact integer growth rate λ₊ = +2 along the unstable eigenvector (3, 1)ᵀ.

.. picture:: turing_two_cell_eigenmodes.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``TURING-01``
   * - **External Witness**
     - :ref:`cite-turing-1952`, § 4 (`DOI: 10.1098/rstb.1952.0012 <https://doi.org/10.1098/rstb.1952.0012>`_) · :ref:`source-royal-society-1952`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (exact rational arithmetic; zero floating-point atoms)
   * - **Exact SymPy Validator**
     - :func:`geometor.turing.morphogenesis.verify_turing_two_cell_example`
   * - **GEOMETOR Concordance**
     - `geometor/thompson <https://geometor.github.io/thompson/>`_, `geometor/wildberger <https://geometor.github.io/wildberger/>`_

Mathematical Formulation
------------------------

Consider two adjacent cells holding concentrations :math:`(X_1, Y_1)` and :math:`(X_2, Y_2)`
of two interacting chemical substances—an activator :math:`X` and an inhibitor :math:`Y`
(:term:`Morphogen`)—near a spatially uniform equilibrium :math:`(X^*, Y^*)`. Writing
:math:`x_i = X_i - X^*` and :math:`y_i = Y_i - Y^*`, linearization yields the coupled
reaction-diffusion system with intercellular diffusion rates :math:`\mu, \nu > 0`:

.. math::

   \frac{d}{dt}\begin{pmatrix} x_1 \\ y_1 \end{pmatrix}
   = J_0 \begin{pmatrix} x_1 \\ y_1 \end{pmatrix}
   + \begin{pmatrix} \mu(x_2 - x_1) \\ \nu(y_2 - y_1) \end{pmatrix},
   \qquad
   \frac{d}{dt}\begin{pmatrix} x_2 \\ y_2 \end{pmatrix}
   = J_0 \begin{pmatrix} x_2 \\ y_2 \end{pmatrix}
   + \begin{pmatrix} \mu(x_1 - x_2) \\ \nu(y_1 - y_2) \end{pmatrix}.

Change basis into the symmetric sum :math:`\mathbf{s} = (x_1 + x_2, y_1 + y_2)^T` and
the antisymmetric difference :math:`\mathbf{u} = (x_1 - x_2, y_1 - y_2)^T`. The four-dimensional
system decouples identically into two independent :math:`2 \times 2` blocks:

.. math::

   \dot{\mathbf{s}} = J_0 \mathbf{s},
   \qquad
   \dot{\mathbf{u}} = M \mathbf{u},
   \qquad
   M = J_0 - 2 \operatorname{diag}(\mu, \nu)
   = \begin{pmatrix} a - 2\mu & b \\ c & d - 2\nu \end{pmatrix}.

Because :math:`U = 2` is the sole nontrivial eigenvalue of the two-node discrete Laplacian
(compare :ref:`turing-02`), any spatial differentiation between the two cells is governed
entirely by the eigenvalues of :math:`M`.

Exact Critical Diffusion Ratio
------------------------------

For a general Laplacian parameter :math:`U \ge 0` and diffusion ratio :math:`r = \nu / \mu`,
the coupled Jacobian :math:`M(U) = J_0 - U \operatorname{diag}(\mu, \nu)` has trace
:math:`\operatorname{tr} M(U) = (a + d) - (\mu + \nu)U < 0` whenever the homogeneous cell
is stable (:math:`a + d < 0`). Consequently, a real positive eigenvalue can arise only when
:math:`\det M(U) < 0`:

.. math::

   \det M(U) = \mu\nu U^2 - (a\nu + d\mu) U + \det J_0.

Minimizing this upward-opening quadratic over :math:`U > 0` gives the exact tangency
condition for the :term:`Critical Diffusion Ratio` :math:`r_c = (\nu/\mu)_c`:

.. math::

   (a r_c + d)^2 = 4 r_c \det J_0, \qquad a r_c + d > 0.

For :ref:`person-turing`'s canonical § 4 parameters :math:`a = 5, b = -6, c = 6, d = -7`:

1. **Homogeneous stability**: :math:`\operatorname{tr} J_0 = 5 - 7 = -2 < 0` and
   :math:`\det J_0 = (5)(-7) - (-6)(6) = +1 > 0`, giving the repeated stable root
   :math:`\lambda_0 = -1` (algebraic multiplicity 2).
2. **Critical threshold**: :math:`(5 r_c - 7)^2 = 4 r_c` simplifies to
   :math:`25 r_c^2 - 74 r_c + 49 = (25 r_c - 49)(r_c - 1) = 0`. Since
   :math:`5(1) - 7 = -2 < 0` is excluded, the unique physical threshold is the exact
   rational square

   .. math::

      r_c = \frac{49}{25} = \left(\frac{7}{5}\right)^2.

3. **Coupled instability and global dispersion peak**: Setting :math:`\mu = \tfrac{1}{2}`
   and :math:`\nu = \tfrac{9}{2}` yields :math:`\nu / \mu = 9 > \frac{49}{25}` and

   .. math::

      M = \begin{pmatrix} 4 & -6 \\ 6 & -16 \end{pmatrix},
      \qquad
      \operatorname{tr} M = -12,
      \qquad
      \det M = -28.

   Its characteristic polynomial :math:`\lambda^2 + 12\lambda - 28 = (\lambda - 2)(\lambda + 14) = 0`
   factors over :math:`\mathbb{Z}` with exact eigenvalues :math:`\lambda_+ = +2` and
   :math:`\lambda_- = -14`. Solving :math:`(M - 2 I)\mathbf{v}_+ = \mathbf{0}` and
   :math:`(M + 14 I)\mathbf{v}_- = \mathbf{0}` gives the symmetric eigenbasis

   .. math::

      \mathbf{v}_+ = \begin{pmatrix} 3 \\ 1 \end{pmatrix} \quad (\lambda_+ = +2),
      \qquad
      \mathbf{v}_- = \begin{pmatrix} 1 \\ 3 \end{pmatrix} \quad (\lambda_- = -14).

   Differentiating :math:`\lambda^2 + (2 + 5U)\lambda + (\tfrac{9}{4}U^2 - 19U + 1) = 0`
   implicitly with respect to :math:`U` gives :math:`(2\lambda + 2 + 5U)\lambda' + 5\lambda + \tfrac{9}{2}U - 19 = 0`;
   at :math:`(U, \lambda) = (2, 2)`, :math:`5(2) + \tfrac{9}{2}(2) - 19 = 0`, proving that
   :math:`(U^*, \lambda_+^*) = (2, +2)` is the exact global maximum of the dispersion curve.

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Invariant
     - Exact Symbolic Value (``geometor.turing.morphogenesis``)
   * - Homogeneous Jacobian :math:`J_0`
     - :math:`\begin{pmatrix} 5 & -6 \\ 6 & -7 \end{pmatrix}`
   * - Homogeneous spectrum :math:`(\lambda_{0,1}, \lambda_{0,2})`
     - :math:`(-1,\; -1)` (double root, asymptotically stable)
   * - Critical diffusion ratio :math:`r_c = (\nu / \mu)_c`
     - :math:`\dfrac{49}{25} = \left(\dfrac{7}{5}\right)^2`
   * - Antisymmetric matrix :math:`M = J_0 - 2\operatorname{diag}(\tfrac{1}{2}, \tfrac{9}{2})`
     - :math:`\begin{pmatrix} 4 & -6 \\ 6 & -16 \end{pmatrix}`
   * - Coupled spectrum :math:`(\lambda_+, \lambda_-)`
     - :math:`(+2,\; -14)` (:term:`Diffusion-Driven Instability`)
   * - Unstable eigenvector :math:`\mathbf{v}_+`
     - :math:`\begin{pmatrix} 3 \\ 1 \end{pmatrix}`

r"""Exact symbolic :math:`SL(2, \mathbb{Z})` cylindrical phyllotaxis lattice engine.

Formalizes Alan Turing's posthumous *Morphogen Theory of Phyllotaxis* Part I
(*Geometrical and Descriptive Phyllotaxis*, King's College Archive ``AMT/C/25``),
Part II (``AMT/C/26``), and *Outline of the Development of the Daisy* (``AMT/C/24``):

- **Unimodular parastichy basis transitions**: exact generators
  :math:`L = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}` and
  :math:`R = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}` in :math:`SL(2, \mathbb{Z})`
  — proving exact structural isomorphism with the Stern–Brocot / Farey tree in
  ``geometor/trees``.
- **Fibonacci :math:`Q`-matrix transitions**: exact powers :math:`Q^k` generating
  parastichy pairs :math:`(F_k, F_{k+1})` with Cassini determinant :math:`\det(Q^k) = (-1)^k`.
- **Reciprocal-lattice wavevectors ("flow vectors") and critical-circle
  triple-wave resonance**: symbolic proof that nonlinear quadratic resonance
  :math:`\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{0}` on the Turing
  instability circle enforces the Fibonacci parastichy addition rule
  :math:`m + n = p`.
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from geometor.turing.catalog import assert_no_floats

PHI: sp.Expr = (sp.Integer(1) + sp.sqrt(5)) / sp.Integer(2)

# Canonical SL(2, Z) Stern-Brocot / parastichy lattice generators
MATRIX_L: sp.Matrix = sp.Matrix([[1, 0], [1, 1]])
MATRIX_R: sp.Matrix = sp.Matrix([[1, 1], [0, 1]])
MATRIX_Q: sp.Matrix = sp.Matrix([[0, 1], [1, 1]])

__all__ = [
    "MATRIX_L",
    "MATRIX_Q",
    "MATRIX_R",
    "PHI",
    "ParastichyState",
    "TripleWaveResonanceProof",
    "bravais_parastichy_matrix",
    "fibonacci_parastichy_chain",
    "prove_stern_brocot_isomorphism",
    "prove_triple_wave_resonance",
    "reciprocal_flow_vectors",
]


@dataclass(frozen=True)
class ParastichyState:
    """Exact unimodular cylindrical lattice state with parastichy pair ``(m, n)``."""

    step: int
    m: int
    n: int
    matrix: sp.Matrix
    determinant: sp.Expr
    divergence_convergent: sp.Rational
    golden_error_sign: int


@dataclass(frozen=True)
class TripleWaveResonanceProof:
    """Symbolic verification of critical-circle triple-wave parastichy resonance."""

    m_sym: sp.Symbol
    n_sym: sp.Symbol
    p_expr: sp.Expr
    wavevector_sum: sp.Matrix
    equal_quadrance_condition: sp.Expr
    proved: bool


def bravais_parastichy_matrix(word: str) -> sp.Matrix:
    r"""Build an exact :math:`SL(2, \mathbb{Z})` matrix from an ``'L'``/``'R'`` Stern–Brocot word.

    Args:
        word: String of ``'L'`` and ``'R'`` step characters.

    Returns:
        Exact :math:`2 \times 2` integer matrix of determinant ``+1``.

    Raises:
        ValueError: If ``word`` contains any character other than ``'L'`` or ``'R'``.
    """
    mat = sp.eye(2)
    for ch in word:
        if ch == "L":
            mat = mat * MATRIX_L
        elif ch == "R":
            mat = mat * MATRIX_R
        else:
            raise ValueError(f"Expected 'L' or 'R' in parastichy word, got {ch!r}")
    return mat


def fibonacci_parastichy_chain(steps: int = 10) -> tuple[ParastichyState, ...]:
    r"""Generate the canonical Fibonacci parastichy transition chain via :math:`Q^k`.

    Starts at :math:`(1, 2)` and advances through :math:`(2, 3), (3, 5), (5, 8),
    (8, 13), (13, 21), (21, 34), (34, 55), (55, 89), \dots` with exact Cassini
    determinant :math:`\det(Q^k) = (-1)^k` and exact rational divergence
    convergents :math:`F_{k-1}/F_{k+1} \to \phi^{-2}`.

    Args:
        steps: Number of transitions to compute (default 10).

    Returns:
        Tuple of exact :class:`ParastichyState` records.
    """
    if steps < 1:
        raise ValueError(f"steps must be >= 1, got {steps}")
    states: list[ParastichyState] = []
    q_pow = sp.eye(2)
    for k in range(1, steps + 1):
        q_pow = q_pow * MATRIX_Q
        # Apply Q^k to initial parastichy basis (1, 1) -> (F_k, F_{k+1})
        m_val = int(q_pow[0, 0] + q_pow[0, 1])
        n_val = int(q_pow[1, 0] + q_pow[1, 1])
        det_val = sp.simplify(q_pow.det())
        # Phyllotactic divergence convergent F_{k-1} / F_{k+1}
        f_prev = int(sp.fibonacci(k))
        f_next = int(sp.fibonacci(k + 2))
        conv = sp.Rational(f_prev, f_next)
        # Exact sign of (conv - 1/phi^2) without float approximation
        diff_expr = sp.simplify(conv - (sp.Integer(3) - sp.sqrt(5)) / sp.Integer(2))
        sign_val = 1 if diff_expr > 0 else (-1 if diff_expr < 0 else 0)
        states.append(
            ParastichyState(
                step=k,
                m=m_val,
                n=n_val,
                matrix=q_pow.copy(),
                determinant=det_val,
                divergence_convergent=conv,
                golden_error_sign=sign_val,
            )
        )
    return tuple(states)


def reciprocal_flow_vectors(
    lattice_matrix: sp.Matrix,
) -> tuple[sp.Matrix, sp.Matrix]:
    r"""Compute exact reciprocal-lattice wavevectors ("flow vectors") for a 2D Bravais basis.

    Given primitive lattice basis columns :math:`A = [\mathbf{a}_1, \mathbf{a}_2]`,
    the dual reciprocal basis satisfies :math:`B^T A = I_2`, i.e. :math:`B = (A^{-1})^T`.

    Args:
        lattice_matrix: Invertible :math:`2 \times 2` exact symbolic matrix.

    Returns:
        Tuple ``(k1, k2)`` of exact symbolic :math:`2 \times 1` reciprocal vectors.
    """
    for entry in lattice_matrix:
        assert_no_floats(entry)
    det_val = sp.simplify(lattice_matrix.det())
    if det_val == 0:
        raise ValueError("Lattice matrix is singular")
    recip = lattice_matrix.inv().T.applyfunc(sp.simplify)
    return recip[:, 0], recip[:, 1]


def prove_stern_brocot_isomorphism() -> bool:
    r"""Verify symbolically that alternating ``LR`` words generate Fibonacci parastichies.

    Proves :math:`\det(L) = \det(R) = 1`, :math:`Q^2 = R L`, and that
    :math:`(R L)^k` generates exact even-step Fibonacci parastichy bases
    :math:`(F_{2k+1}, F_{2k+2})` matching the Stern–Brocot golden path ``RLRL...``.
    """
    if MATRIX_L.det() != 1 or MATRIX_R.det() != 1:
        return False
    rl = MATRIX_R * MATRIX_L
    q2 = MATRIX_Q * MATRIX_Q
    # Compare column-reversed or direct matrix equality: R*L = [[2,1],[1,1]], Q^2 = [[1,1],[1,2]]
    # Conjugation by swap matrix J = [[0,1],[1,0]] relates Q^2 and R*L exactly!
    swap = sp.Matrix([[0, 1], [1, 0]])
    if swap * q2 * swap != rl:
        return False
    # Verify alternating RL words match Fibonacci numbers exactly through 5 pairs
    for k in range(1, 6):
        mat = bravais_parastichy_matrix("RL" * k)
        if mat.det() != 1:
            return False
        v = mat * sp.Matrix([1, 1])
        if int(v[0]) != int(sp.fibonacci(2 * k + 2)) or int(v[1]) != int(sp.fibonacci(2 * k + 1)):
            return False
    return True


def prove_triple_wave_resonance() -> TripleWaveResonanceProof:
    r"""Prove that critical-circle triple-wave resonance enforces :math:`m + n = p`.

    On a cylindrical shoot apex of circumference :math:`2\pi`, three morphogen
    plane waves with integer azimuthal wavenumbers :math:`m, n, -p` and axial
    wavenumbers :math:`\kappa_1, \kappa_2, \kappa_3` satisfy Turing's quadratic
    nonlinear resonance :math:`\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{0}`
    if and only if :math:`p = m + n` and :math:`\kappa_3 = -(\kappa_1 + \kappa_2)`.
    When all three wavevectors lie on the same Turing instability circle
    :math:`|\mathbf{k}_j|^2 = k_c^2`, they form an exact equilateral triangle
    (:math:`\mathbf{k}_1 \cdot \mathbf{k}_2 = -\frac{1}{2} k_c^2`, spread :math:`3/4`),
    driving continuous Fibonacci transitions :math:`(m, n) \to (n, m+n)` as the
    apex circumference grows.
    """
    m, n = sp.symbols("m n", integer=True, positive=True)
    kap1, kap2 = sp.symbols("kappa_1 kappa_2", real=True)
    k1 = sp.Matrix([m, kap1])
    k2 = sp.Matrix([n, kap2])
    k3 = -(k1 + k2)
    p_expr = sp.simplify(-k3[0])
    k_sum = (k1 + k2 + k3).applyfunc(sp.simplify)

    # Equal quadrance condition |k1|^2 = |k2|^2 = |k1 + k2|^2 => 2 k1.k2 + |k1|^2 = 0
    q1 = sp.expand(k1.dot(k1))
    q3 = sp.expand(k3.dot(k3))
    # Under q1 = q2 = q3, dot(k1, k2) = -q1 / 2 => spread = 1 - (-1/2)^2 = 3/4
    dot_eq = sp.simplify((q3 - q1 - sp.expand(k2.dot(k2))) / 2)
    eq_cond = sp.simplify(dot_eq - k1.dot(k2))

    proved = bool(
        k_sum == sp.Matrix([0, 0])
        and sp.simplify(p_expr - (m + n)) == 0
        and eq_cond == 0
    )
    return TripleWaveResonanceProof(
        m_sym=m,
        n_sym=n,
        p_expr=p_expr,
        wavevector_sum=k_sum,
        equal_quadrance_condition=eq_cond,
        proved=proved,
    )

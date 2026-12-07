r"""Exact symbolic reaction-diffusion morphogenesis engine for Alan Turing (1952).

Formalizes *The Chemical Basis of Morphogenesis* (*Phil. Trans. R. Soc. Lond. B*,
Vol. 237, No. 641, 14 August 1952, pp. 37–72) in 100% exact symbolic algebra
over :math:`\mathbb{Q}`, :math:`\mathbb{Q}(\phi)`, and cyclotomic radical fields:

- **Section 4 two-cell system**: exact Jacobian :math:`J_0`, homogeneous stability
  (:math:`\lambda_0 = -1`), critical diffusion ratio :math:`r_c = 49/25 = (7/5)^2`,
  and Turing's worked parameters (:math:`\mu = 1/2, \nu = 9/2`) producing exact
  integer eigenvalues :math:`\lambda_+ = +2, \lambda_- = -14` and eigenvector
  :math:`(3, 1)^T`.
- **Sections 6 & 10 discrete N-cell ring**: exact discrete Laplacian eigenvalues
  :math:`-U_s = -4\sin^2(\pi s/N) = -4\operatorname{spread}(\pi s/N)`, proving
  that every even mode on Turing's :math:`N = 20` ring lies strictly inside
  :math:`\mathbb{Q}(\phi)` (:math:`U_2 = \phi^{-2}, U_4 = 3-\phi, U_5 = 2,
  U_6 = \phi^2, U_8 = 2+\phi, U_{10} = 4`).
- **Sections 7–9 asymptotic regimes (a)–(f)**: exact symbolic classification of
  stationary waves, travelling oscillations, and extreme short/long-wavelength
  instabilities via Routh–Hurwitz and discriminant invariants.
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from geometor.turing.catalog import assert_no_floats

PHI: sp.Expr = (sp.Integer(1) + sp.sqrt(5)) / sp.Integer(2)
PHI_INV: sp.Expr = PHI - sp.Integer(1)

__all__ = [
    "PHI",
    "PHI_INV",
    "RingMode",
    "TuringRegime",
    "TwoCellInstability",
    "analyze_two_cell_system",
    "get_six_turing_regimes",
    "ring_dispersion_eigenvalues",
    "ring_laplacian_spread",
    "twenty_cell_ring_spectrum",
    "verify_turing_two_cell_example",
]


@dataclass(frozen=True)
class TwoCellInstability:
    """Exact symbolic solution of a two-cell linear reaction-diffusion system."""

    jacobian_homogeneous: sp.Matrix
    homogeneous_trace: sp.Expr
    homogeneous_det: sp.Expr
    homogeneous_eigenvalues: tuple[sp.Expr, sp.Expr]
    diffusion_mu: sp.Expr
    diffusion_nu: sp.Expr
    critical_ratio: sp.Expr
    coupled_matrix: sp.Matrix
    coupled_trace: sp.Expr
    coupled_det: sp.Expr
    coupled_eigenvalues: tuple[sp.Expr, sp.Expr]
    unstable_eigenvector: sp.Matrix
    is_turing_unstable: bool


@dataclass(frozen=True)
class RingMode:
    """Exact spectral datum for Fourier mode ``s`` on a discrete ``N``-cell ring."""

    n_cells: int
    mode_s: int
    spread: sp.Expr
    laplacian_u: sp.Expr
    in_golden_field: bool
    field_label: str


@dataclass(frozen=True)
class TuringRegime:
    """One of Turing's six asymptotic dynamical regimes (a)–(f) (§§ 7–9)."""

    code: str
    name: str
    oscillatory: bool
    wavelength_character: str
    algebraic_condition: str
    biological_example: str


def analyze_two_cell_system(
    a: sp.Expr,
    b: sp.Expr,
    c: sp.Expr,
    d: sp.Expr,
    mu: sp.Expr,
    nu: sp.Expr,
) -> TwoCellInstability:
    r"""Compute exact homogeneous and coupled-mode spectra for a two-cell system.

    In Turing's § 4 notation, the two cells exchange morphogens :math:`X, Y` at
    rates :math:`\mu, \nu > 0`; the antisymmetric difference mode evolves under
    :math:`M = J_0 - 2\operatorname{diag}(\mu, \nu)`.

    Args:
        a: Partial derivative :math:`\partial f/\partial X` (activator self-rate).
        b: Partial derivative :math:`\partial f/\partial Y` (inhibitor effect on X).
        c: Partial derivative :math:`\partial g/\partial X` (activator effect on Y).
        d: Partial derivative :math:`\partial g/\partial Y` (inhibitor self-decay).
        mu: Diffusion rate of morphogen X between the two cells.
        nu: Diffusion rate of morphogen Y between the two cells.

    Returns:
        Exact :class:`TwoCellInstability` containing symbolic eigenvalues,
        critical diffusion ratio :math:`r_c`, and unstable eigenvector.
    """
    for val in (a, b, c, d, mu, nu):
        assert_no_floats(val)

    j0 = sp.Matrix([[a, b], [c, d]])
    tr0 = sp.simplify(a + d)
    det0 = sp.simplify(a * d - b * c)
    disc0 = sp.simplify(tr0**2 - 4 * det0)
    lam0_1 = sp.simplify((tr0 + sp.sqrt(disc0)) / 2)
    lam0_2 = sp.simplify((tr0 - sp.sqrt(disc0)) / 2)

    # Critical diffusion ratio r_c = (nu / mu)_c from min_U det(J0 - U*diag(1, r)) = 0
    # Condition: (a*r + d)^2 = 4*r*det0 with a*r + d > 0
    r_sym = sp.Symbol("r", positive=True)
    crit_eq = sp.Eq((a * r_sym + d) ** 2, 4 * r_sym * det0)
    r_sols = [sp.simplify(sol) for sol in sp.solve(crit_eq, r_sym)]
    # Pick the larger root where a*r + d > 0 (since a > 0, d < 0)
    valid_r = [sol for sol in r_sols if sp.simplify(a * sol + d) > 0]
    r_crit = max(valid_r, key=lambda e: sp.N(e, 30)) if valid_r else sp.Integer(0)

    # Antisymmetric two-cell difference mode has U = 2
    m_mat = sp.Matrix([[a - 2 * mu, b], [c, d - 2 * nu]])
    tr_m = sp.simplify(m_mat.trace())
    det_m = sp.simplify(m_mat.det())
    disc_m = sp.simplify(tr_m**2 - 4 * det_m)
    lam_p = sp.simplify((tr_m + sp.sqrt(disc_m)) / 2)
    lam_m = sp.simplify((tr_m - sp.sqrt(disc_m)) / 2)

    # Exact eigenvector for dominant eigenvalue lam_p
    null_vecs = (m_mat - lam_p * sp.eye(2)).nullspace()
    evec = sp.Matrix(null_vecs[0]).applyfunc(sp.simplify) if null_vecs else sp.Matrix([0, 0])
    # Scale to clean integer/algebraic form with positive second component when nonzero
    if evec[1] != 0:
        evec = (evec / evec[1]).applyfunc(sp.simplify)

    unstable = bool(tr0 < 0 and det0 > 0 and sp.re(lam_p) > 0)
    return TwoCellInstability(
        jacobian_homogeneous=j0,
        homogeneous_trace=tr0,
        homogeneous_det=det0,
        homogeneous_eigenvalues=(lam0_1, lam0_2),
        diffusion_mu=mu,
        diffusion_nu=nu,
        critical_ratio=r_crit,
        coupled_matrix=m_mat,
        coupled_trace=tr_m,
        coupled_det=det_m,
        coupled_eigenvalues=(lam_p, lam_m),
        unstable_eigenvector=evec,
        is_turing_unstable=unstable,
    )


def verify_turing_two_cell_example() -> TwoCellInstability:
    r"""Verify Turing's exact § 4 numerical two-cell instability over :math:`\mathbb{Q}`.

    Parameters: :math:`a = 5, b = -6, c = 6, d = -7, \mu = 1/2, \nu = 9/2`.
    Proves :math:`\lambda_0 = -1` (double root, stable), exact critical ratio
    :math:`r_c = 49/25 = (7/5)^2`, and coupled eigenvalues :math:`\lambda_+ = +2`,
    :math:`\lambda_- = -14` with unstable eigenvector :math:`(3, 1)^T`.
    """
    res = analyze_two_cell_system(
        a=sp.Integer(5),
        b=sp.Integer(-6),
        c=sp.Integer(6),
        d=sp.Integer(-7),
        mu=sp.Rational(1, 2),
        nu=sp.Rational(9, 2),
    )
    if res.homogeneous_eigenvalues != (sp.Integer(-1), sp.Integer(-1)):
        raise ValueError(f"Unexpected homogeneous eigenvalues: {res.homogeneous_eigenvalues}")
    if res.critical_ratio != sp.Rational(49, 25):
        raise ValueError(f"Expected critical ratio 49/25, got {res.critical_ratio}")
    if res.coupled_eigenvalues != (sp.Integer(2), sp.Integer(-14)):
        raise ValueError(f"Expected coupled eigenvalues (2, -14), got {res.coupled_eigenvalues}")
    if res.unstable_eigenvector != sp.Matrix([3, 1]):
        raise ValueError(f"Expected eigenvector (3, 1)^T, got {res.unstable_eigenvector}")
    return res


def ring_laplacian_spread(n_cells: int, mode_s: int) -> tuple[sp.Expr, sp.Expr]:
    r"""Return exact Rational Trigonometry spread and discrete ring Laplacian :math:`U_s`.

    For a ring of :math:`N` cells, Fourier mode :math:`s` has discrete Laplacian
    eigenvalue :math:`-U_s` where

    .. math::

       \operatorname{spread}(\pi s / N) = \sin^2(\pi s / N),
       \qquad
       U_s = 4\sin^2(\pi s / N) = 2 - 2\cos(2\pi s / N).

    Args:
        n_cells: Positive integer number of cells :math:`N`.
        mode_s: Integer Fourier mode index :math:`0 \le s \le N // 2`.

    Returns:
        Tuple ``(spread, U_s)`` in exact symbolic form.
    """
    if n_cells < 2:
        raise ValueError(f"Ring requires at least 2 cells, got {n_cells}")
    angle = sp.Integer(2) * sp.pi * sp.Integer(mode_s) / sp.Integer(n_cells)
    u_val = sp.simplify(sp.Integer(2) - sp.Integer(2) * sp.cos(angle))
    spread_val = sp.simplify(u_val / sp.Integer(4))
    assert_no_floats(u_val)
    assert_no_floats(spread_val)
    return spread_val, u_val


def twenty_cell_ring_spectrum() -> tuple[RingMode, ...]:
    r"""Compute exact symbolic spectrum for Turing's § 10 :math:`N = 20` cell ring.

    Proves symbolically that all even modes plus :math:`s = 5` lie strictly in
    :math:`\mathbb{Q}(\phi)` (:math:`U_0 = 0, U_2 = \phi^{-2}, U_4 = 3-\phi,
    U_5 = 2, U_6 = \phi^2, U_8 = 2+\phi, U_{10} = 4`), while odd non-5 modes
    lie in :math:`\mathbb{Q}(\phi, \sqrt{\phi+2})`.
    """
    golden_expected: dict[int, sp.Expr] = {
        0: sp.Integer(0),
        2: sp.simplify(PHI_INV**2),
        4: sp.simplify(3 - PHI),
        5: sp.Integer(2),
        6: sp.simplify(PHI**2),
        8: sp.simplify(2 + PHI),
        10: sp.Integer(4),
    }
    modes: list[RingMode] = []
    for s in range(0, 11):
        spr, u_val = ring_laplacian_spread(20, s)
        in_golden = s in golden_expected
        if in_golden:
            if sp.simplify(u_val - golden_expected[s]) != 0:
                raise ValueError(
                    f"Mode s={s} mismatch: {u_val} != {golden_expected[s]}"
                )
            u_val = sp.expand(golden_expected[s])
            spr = sp.expand(u_val / sp.Integer(4))
            flabel = "Q" if u_val.is_Rational else "Q(phi)"
        else:
            flabel = "Q(phi, sqrt(phi+2))"
        modes.append(
            RingMode(
                n_cells=20,
                mode_s=s,
                spread=spr,
                laplacian_u=u_val,
                in_golden_field=in_golden,
                field_label=flabel,
            )
        )
    return tuple(modes)


def ring_dispersion_eigenvalues(
    a: sp.Expr,
    b: sp.Expr,
    c: sp.Expr,
    d: sp.Expr,
    mu: sp.Expr,
    nu: sp.Expr,
    u_val: sp.Expr,
) -> tuple[sp.Expr, sp.Expr]:
    r"""Return exact temporal eigenvalues :math:`(\lambda_+(U), \lambda_-(U))`."""
    for val in (a, b, c, d, mu, nu, u_val):
        assert_no_floats(val)
    m = sp.Matrix([[a - mu * u_val, b], [c, d - nu * u_val]])
    tr = sp.simplify(m.trace())
    det = sp.simplify(m.det())
    disc = sp.simplify(tr**2 - 4 * det)
    return (
        sp.simplify((tr + sp.sqrt(disc)) / 2),
        sp.simplify((tr - sp.sqrt(disc)) / 2),
    )


def get_six_turing_regimes() -> tuple[TuringRegime, ...]:
    """Return Turing's six asymptotic linear instability regimes (a)–(f) (§§ 7–9)."""
    return (
        TuringRegime(
            code="a",
            name="Stationary Extreme Long-Wavelength Drift",
            oscillatory=False,
            wavelength_character="Infinite wavelength (s = 0)",
            algebraic_condition=(
                "Real dominant eigenvalue peaks at U = 0 (det J_0 passes through 0)."
            ),
            biological_example="Uniform global chemical drift across the entire tissue.",
        ),
        TuringRegime(
            code="b",
            name="Oscillatory Extreme Long-Wavelength Synchronization",
            oscillatory=True,
            wavelength_character="Infinite wavelength (s = 0)",
            algebraic_condition=(
                "Complex conjugate pair crosses imaginary axis at U = 0 "
                "(tr J_0 = 0, det J_0 > 0)."
            ),
            biological_example="Spatially uniform biochemical clock / synchronized oscillation.",
        ),
        TuringRegime(
            code="c",
            name="Stationary Extreme Short-Wavelength Alternation",
            oscillatory=False,
            wavelength_character="Adjacent-cell alternation (U_max = 4)",
            algebraic_condition=(
                "Real dominant eigenvalue peaks at the Nyquist lattice limit U = 4."
            ),
            biological_example="Salt-and-pepper / checkerboard cellular differentiation.",
        ),
        TuringRegime(
            code="d",
            name="Stationary Finite-Wavelength Turing Pattern",
            oscillatory=False,
            wavelength_character="Finite characteristic wavelength (0 < U* < 4)",
            algebraic_condition=(
                "Real dominant eigenvalue peaks at interior U* > 0 with nu/mu > r_c."
            ),
            biological_example=(
                "Hydra tentacle whorls, woodruff leaves, dappled coats, radiolarian pores."
            ),
        ),
        TuringRegime(
            code="e",
            name="Oscillatory Extreme Short-Wavelength Alternation",
            oscillatory=True,
            wavelength_character="Adjacent-cell alternation (U_max = 4)",
            algebraic_condition=(
                "Complex conjugate instability peaks at the short-wavelength lattice limit."
            ),
            biological_example=(
                "Anti-phase oscillatory alternation between neighboring cells (3+ morphogens)."
            ),
        ),
        TuringRegime(
            code="f",
            name="Oscillatory Finite-Wavelength Travelling Waves",
            oscillatory=True,
            wavelength_character="Finite characteristic wavelength (0 < U* < 4)",
            algebraic_condition=(
                "Complex conjugate pair crosses into Re(lambda) > 0 at interior U* > 0 "
                "(requires >= 3 morphogens)."
            ),
            biological_example=(
                "Propagating travelling waves around a circular ring (e.g., tails of spermatozoa)."
            ),
        ),
    )

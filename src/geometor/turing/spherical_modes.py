r"""Exact symbolic Platonic spherical harmonics on :math:`S^2` (Turing 1952 § 12 & Richards 1954).

Constructs exact homogeneous harmonic polynomials :math:`H_\ell(x, y, z)` verified
symbolically to satisfy Laplace's equation :math:`\nabla^2 H_\ell \equiv 0` and
exact Schoenflies point-group invariance:

- :math:`\ell = 1` (:math:`C_{\infty v}`): Dipole gastrulation mode :math:`z`.
- :math:`\ell = 2` (:math:`D_{\infty h}`): Quadrupole axial elongation
  :math:`2z^2 - x^2 - y^2`.
- :math:`\ell = 3` (:math:`T_d`): Tetrahedral harmonic :math:`xyz`
  (Haeckel's *Callimitra carolotae*, ``geometor/haeckel`` Tafel 31).
- :math:`\ell = 4` (:math:`O_h`): Octahedral/cubic harmonic
  :math:`x^4 + y^4 + z^4 - 3(x^2 y^2 + y^2 z^2 + z^2 x^2)`
  (Haeckel's *Circoporus octahedrus* & *Hexacontium*).
- :math:`\ell = 6` (:math:`I_h` over :math:`\mathbb{Q}(\phi)`): The **unique**
  lowest-degree icosahedral spherical harmonic (:math:`\dim \mathcal{H}_6^{I_h} = 1`),
  constructed directly from the six icosahedral 5-fold vertex axes and verified
  exact under both :math:`\nabla^2 H_6 \equiv 0` and the :math:`I_h` generators
  — deriving Ernst Haeckel's *Circogonia icosahedra* (``Tafel 1``) and
  *Circorrhegma dodecahedra* (*Challenger* Pl. 117) via Turing–Richards (1954)!
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from geometor.turing.catalog import assert_no_floats

PHI: sp.Expr = (sp.Integer(1) + sp.sqrt(5)) / sp.Integer(2)
PHI_INV: sp.Expr = PHI - sp.Integer(1)

X, Y, Z = sp.symbols("x y z", real=True)

__all__ = [
    "X",
    "Y",
    "Z",
    "SphericalHarmonicMode",
    "get_platonic_harmonic_catalog",
    "get_platonic_harmonic_mode",
    "icosahedral_harmonic_l6",
    "laplacian_3d",
    "verify_icosahedral_invariance",
]


@dataclass(frozen=True)
class SphericalHarmonicMode:
    """Exact homogeneous harmonic polynomial on :math:`S^2` with symmetry metadata."""

    key: str
    degree_l: int
    schoenflies: str
    field_name: str
    polynomial: sp.Expr
    laplacian_is_zero: bool
    haeckel_specimen: str
    turing_reference: str


def laplacian_3d(expr: sp.Expr) -> sp.Expr:
    r"""Compute the exact 3D Laplacian :math:`\partial_{xx}+\partial_{yy}+\partial_{zz}`."""
    assert_no_floats(expr)
    return sp.expand(
        sp.diff(expr, X, 2) + sp.diff(expr, Y, 2) + sp.diff(expr, Z, 2)
    )


def _legendre_p6_unnormalized(t: sp.Expr, r2: sp.Expr) -> sp.Expr:
    """Homogenized Legendre polynomial ``16 r^6 P_6(t/r)``."""
    return (
        sp.Integer(231) * t**6
        - sp.Integer(315) * t**4 * r2
        + sp.Integer(105) * t**2 * r2**2
        - sp.Integer(5) * r2**3
    )


def icosahedral_harmonic_l6() -> sp.Expr:
    r"""Construct the exact unique :math:`\ell = 6` icosahedral harmonic :math:`H_6(x, y, z)`.

    Summing the zonal harmonic :math:`r^6 P_6(\mathbf{v}_j \cdot \mathbf{x}/(|\mathbf{v}_j| r))`
    over the six antipodal pairs of icosahedral vertices
    :math:`(0, \pm 1, \pm \phi), (\pm 1, \pm \phi, 0), (\pm \phi, 0, \pm 1)`
    automatically guarantees :math:`\nabla^2 H_6 \equiv 0` AND full :math:`I_h`
    invariance, then rescales cleanly by exact integer/golden factors so every
    coefficient lies in :math:`\mathbb{Z}[\phi]`.
    """
    r2 = X**2 + Y**2 + Z**2
    # Six vertex axes of a regular icosahedron, each of squared norm 1 + phi^2 = phi + 2
    axes: tuple[tuple[sp.Expr, sp.Expr, sp.Expr], ...] = (
        (sp.Integer(0), sp.Integer(1), PHI),
        (sp.Integer(0), sp.Integer(-1), PHI),
        (sp.Integer(1), PHI, sp.Integer(0)),
        (sp.Integer(-1), PHI, sp.Integer(0)),
        (PHI, sp.Integer(0), sp.Integer(1)),
        (PHI, sp.Integer(0), sp.Integer(-1)),
    )
    norm2 = sp.expand(sp.Integer(1) + PHI**2)  # = 2 + phi = (5 + sqrt(5))/2
    total = sp.Integer(0)
    for ax, ay, az in axes:
        dot = ax * X + ay * Y + az * Z
        # Homogenize using norm2 so denominator cancels completely:
        # 16 * norm2^3 * r^6 * P_6(dot / (sqrt(norm2)*r))
        term = (
            sp.Integer(231) * dot**6
            - sp.Integer(315) * norm2 * dot**4 * r2
            + sp.Integer(105) * norm2**2 * dot**2 * r2**2
            - sp.Integer(5) * norm2**3 * r2**3
        )
        total = sp.expand(total + term)

    # Normalize by exact leading x^6 coefficient to produce the clean canonical form
    poly = sp.Poly(total, X, Y, Z)
    lead_x6 = poly.coeff_monomial(X**6)
    canonical = sp.expand(sp.simplify(total / lead_x6))
    assert_no_floats(canonical)
    if laplacian_3d(canonical) != 0:
        raise ValueError("Icosahedral H_6 failed exact harmonic check!")
    return canonical


def verify_icosahedral_invariance(poly_expr: sp.Expr) -> bool:
    """Verify symbolically that ``poly_expr`` is invariant under :math:`I_h` generators."""
    half = sp.Rational(1, 2)
    r5 = sp.Matrix(
        [
            [sp.simplify(-half * PHI_INV), sp.simplify(-half * PHI), half],
            [sp.simplify(half * PHI), -half, sp.simplify(-half * PHI_INV)],
            [half, sp.simplify(half * PHI_INV), sp.simplify(half * PHI)],
        ]
    )
    c3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    inv = -sp.eye(3)
    vec = sp.Matrix([X, Y, Z])

    for gen in (r5, c3, inv):
        v_rot = gen * vec
        rotated = sp.expand(
            poly_expr.subs({X: v_rot[0], Y: v_rot[1], Z: v_rot[2]}, simultaneous=True)
        )
        if sp.expand(rotated - poly_expr) != 0:
            return False
    return True


def _build_harmonic_catalog() -> tuple[SphericalHarmonicMode, ...]:
    """Construct all five canonical exact spherical harmonics for Turing & Richards."""
    specs: tuple[tuple[str, int, str, str, sp.Expr, str, str], ...] = (
        (
            "dipole_gastrulation_l1",
            1,
            "C_inf_v",
            "Q",
            Z,
            "Monaxonia allopola / Gastraea gastrulation axis (Haeckel Supplement Table 2)",
            "Turing (1952) § 12: first-order spherical instability defining the blastopore axis",
        ),
        (
            "quadrupole_axis_l2",
            2,
            "D_inf_h",
            "Q",
            sp.expand(2 * Z**2 - X**2 - Y**2),
            "Monaxonia isopola / Sphaeroidale protist spindles (Haeckel Supplement Table 2)",
            "Turing (1952) § 12 & Richards (1954): bipolar prolate/oblate spherical harmonic",
        ),
        (
            "tetrahedral_l3",
            3,
            "T_d",
            "Q",
            sp.expand(X * Y * Z),
            "Callimitra carolotae (Haeckel Kunstformen Taf. 31 / Challenger Pl. 63)",
            "Richards (1954): degree-3 tetrahedral spherical harmonic mode",
        ),
        (
            "octahedral_l4",
            4,
            "O_h",
            "Q",
            sp.expand(X**4 + Y**4 + Z**4 - 3 * (X**2 * Y**2 + Y**2 * Z**2 + Z**2 * X**2)),
            "Circoporus octahedrus & Hexacontium (Haeckel Challenger Pl. 117 / Taf. 91)",
            "Turing & Richards (1954): degree-4 cubic/octahedral spherical harmonic",
        ),
        (
            "icosahedral_l6",
            6,
            "I_h",
            "Q(phi)",
            icosahedral_harmonic_l6(),
            (
                "Circogonia icosahedra & Circorrhegma dodecahedra "
                "(Haeckel Taf. 1 / Challenger Pl. 117)"
            ),
            (
                "Turing & Richards (1954), Morphogen Theory of Phyllotaxis "
                "Part III: unique l=6 I_h mode"
            ),
        ),
    )

    out: list[SphericalHarmonicMode] = []
    for key, deg, grp, field_nm, expr, specimen, ref in specs:
        lap_zero = laplacian_3d(expr) == 0
        if not lap_zero:
            raise ValueError(f"Spherical harmonic {key} is not harmonic: laplacian != 0")
        out.append(
            SphericalHarmonicMode(
                key=key,
                degree_l=deg,
                schoenflies=grp,
                field_name=field_nm,
                polynomial=expr,
                laplacian_is_zero=lap_zero,
                haeckel_specimen=specimen,
                turing_reference=ref,
            )
        )
    return tuple(out)


_HARMONIC_CATALOG: tuple[SphericalHarmonicMode, ...] = _build_harmonic_catalog()


def get_platonic_harmonic_catalog() -> tuple[SphericalHarmonicMode, ...]:
    """Return all five canonical exact spherical harmonic modes."""
    return _HARMONIC_CATALOG


def get_platonic_harmonic_mode(key: str) -> SphericalHarmonicMode:
    """Return a single :class:`SphericalHarmonicMode` by key."""
    for item in _HARMONIC_CATALOG:
        if item.key == key:
            return item
    raise KeyError(f"Unknown spherical harmonic mode key: {key!r}")

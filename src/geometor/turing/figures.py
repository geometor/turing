r"""Theme-adaptive ``.euclid-graphic`` SVG figure generators for ``geometor.turing``.

Produces calibrated, zero-JavaScript vector figures built strictly from exact
symbolic coordinates in :mod:`geometor.turing.morphogenesis`,
:mod:`geometor.turing.phyllotaxis_lattice`, :mod:`geometor.turing.spherical_modes`,
and :mod:`geometor.polyhedra`:

1. ``turing_two_cell_eigenmodes.svg`` — § 4 dispersion curve :math:`\lambda_+(U)`
   with exact maximum at :math:`(U^*, \lambda_+^*) = (2, +2)` and saddle phase
   portrait displaying eigenvectors :math:`\mathbf{v}_+ = (3, 1)^T` and
   :math:`\mathbf{v}_- = (1, 3)^T`.
2. ``turing_ring_20_spectrum.svg`` — § 10 :math:`N = 20` discrete ring with
   mode :math:`s = 4` standing wave and exact spread spectrum
   :math:`U_s = 4\operatorname{spread}(\pi s / 20)`.
3. ``turing_parastichy_lattice.svg`` — :math:`SL(2, \mathbb{Z})` cylindrical
   Bravais lattice with unimodular :math:`(3, 5)` parastichies paired with the
   critical-circle equilateral triple-wave resonance triangle
   :math:`\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{0}`.
4. ``turing_spherical_harmonics.svg`` — Vacuated icosahedral :math:`I_h`
   :math:`\ell = 6` radiolarian cage rendered via
   :func:`geometor.polyhedra.render_solid_svg`, alongside helpers for the
   tetrahedral (:math:`T_d`, :math:`\ell = 3`) and octahedral (:math:`O_h`,
   :math:`\ell = 4`) Platonic modes.
5. ``docsrc/_static/medallion.svg`` — Clean ``emblem_only`` Pantheon medallion
   depicting a 20-cell reaction-diffusion ring, standing wave, and central
   icosahedral radiolarian core.
"""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp

from geometor.turing.morphogenesis import (
    PHI,
    ring_dispersion_eigenvalues,
    twenty_cell_ring_spectrum,
    verify_turing_two_cell_example,
)
from geometor.turing.phyllotaxis_lattice import (
    prove_triple_wave_resonance,
)

__all__ = [
    "generate_all_figures",
    "render_medallion_svg",
    "render_parastichy_lattice_svg",
    "render_platonic_harmonic_solid_svg",
    "render_ring_20_spectrum_svg",
    "render_spherical_harmonics_svg",
    "render_two_cell_eigenmodes_svg",
]


def _fmt(value: float) -> str:
    """Format a coordinate float cleanly without trailing noise."""
    if abs(value - round(value)) < 1e-6:
        return str(round(value))
    return f"{value:.2f}"


def _num(expr: sp.Expr) -> float:
    """Evaluate a verified exact SymPy expression solely at SVG serialization."""
    return float(sp.N(sp.re(expr), 20))


def _geom_css_block() -> str:
    """Return theme-adaptive ``--geom-*`` CSS rules shared by analytic figures."""
    return """  <style>
    .turing-diagram {
      --geom-canvas-bg: transparent;
      --geom-fg: #e2e8f0;
      --geom-muted: #94a3b8;
      --geom-grid: rgba(148, 163, 184, 0.20);
      --geom-axis: #94a3b8;
      --geom-accent: #e8b85a;
      --geom-accent-bg: rgba(232, 184, 90, 0.16);
      --geom-assert: #5ec27e;
      --geom-assert-bg: rgba(94, 194, 126, 0.14);
      --geom-coincide: #38bdf8;
      --geom-rose: #fb7185;
      --geom-panel-stroke: rgba(148, 163, 184, 0.28);
      --geom-point-stroke: #0f172a;
      --geom-font-sans: 'Fira Sans Condensed', 'Fira Sans', system-ui, sans-serif;
      --geom-font-mono: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-family: var(--geom-font-sans);
    }
    @media (prefers-color-scheme: light) {
      .turing-diagram {
        --geom-fg: #18181b;
        --geom-muted: #52525b;
        --geom-grid: rgba(82, 82, 91, 0.16);
        --geom-axis: #52525b;
        --geom-accent: #b07f10;
        --geom-accent-bg: rgba(176, 127, 16, 0.14);
        --geom-assert: #15803d;
        --geom-assert-bg: rgba(21, 128, 61, 0.12);
        --geom-coincide: #0284c7;
        --geom-rose: #be123c;
        --geom-panel-stroke: rgba(82, 82, 91, 0.24);
        --geom-point-stroke: #ffffff;
      }
    }
    body.light-mode .turing-diagram,
    [data-theme="light"] .turing-diagram,
    [data-geom-theme="light"] .turing-diagram {
      --geom-fg: #18181b;
      --geom-muted: #52525b;
      --geom-grid: rgba(82, 82, 91, 0.16);
      --geom-axis: #52525b;
      --geom-accent: #b07f10;
      --geom-accent-bg: rgba(176, 127, 16, 0.14);
      --geom-assert: #15803d;
      --geom-assert-bg: rgba(21, 128, 61, 0.12);
      --geom-coincide: #0284c7;
      --geom-rose: #be123c;
      --geom-panel-stroke: rgba(82, 82, 91, 0.24);
      --geom-point-stroke: #ffffff;
    }
    .turing-diagram .title {
      fill: var(--geom-fg);
      font-size: 14px;
      font-weight: 700;
    }
    .turing-diagram .subtitle {
      fill: var(--geom-muted);
      font-size: 11px;
    }
    .turing-diagram .tick-label {
      fill: var(--geom-muted);
      font-family: var(--geom-font-mono);
      font-size: 10.5px;
    }
    .turing-diagram .note-label {
      fill: var(--geom-fg);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 600;
    }
    .turing-diagram .gold-label {
      fill: var(--geom-accent);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 700;
    }
    .turing-diagram .green-label {
      fill: var(--geom-assert);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 700;
    }
    .turing-diagram .cyan-label {
      fill: var(--geom-coincide);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 600;
    }
  </style>"""


def render_two_cell_eigenmodes_svg() -> str:
    r"""Render Turing's § 4 two-cell dispersion curve and eigenvector portrait.

    Computes the exact symbolic dispersion curve :math:`\lambda_+(U)` for
    :math:`a = 5, b = -6, c = 6, d = -7, \mu = 1/2, \nu = 9/2` directly via
    :func:`~geometor.turing.morphogenesis.ring_dispersion_eigenvalues`, highlighting
    the homogeneous root :math:`(0, -1)`, the unstable band :math:`\lambda_+(U) > 0`,
    the exact global maximum :math:`(2, +2)`, and the coupled saddle eigenvectors
    :math:`\mathbf{v}_+ = (3, 1)^T` and :math:`\mathbf{v}_- = (1, 3)^T`.

    Returns:
        Valid XML SVG string with 5-layer ``.euclid-graphic`` structure.
    """
    tc = verify_turing_two_cell_example()
    a, b, c, d = sp.Integer(5), sp.Integer(-6), sp.Integer(6), sp.Integer(-7)
    mu, nu = tc.diffusion_mu, tc.diffusion_nu

    # Left panel plot box: U in [0, 4], lambda in [-2, 3]
    px0, py0, pw, ph = 64.0, 62.0, 344.0, 290.0

    def map_left(u_val: float, lam_val: float) -> tuple[float, float]:
        x = px0 + (u_val / 4.0) * pw
        y = py0 + ph - ((lam_val + 2.0) / 5.0) * ph
        return (x, y)

    # Sample dispersion curve over exact rational grid U = k / 20 for k = 0..80
    curve_pts: list[tuple[float, float]] = []
    pos_pts: list[tuple[float, float]] = []
    y_zero = map_left(0.0, 0.0)[1]
    for k in range(0, 81):
        u_exact = sp.Rational(k, 20)
        lam_p, _ = ring_dispersion_eigenvalues(a, b, c, d, mu, nu, u_exact)
        uf = _num(u_exact)
        lf = _num(lam_p)
        sx, sy = map_left(uf, lf)
        curve_pts.append((sx, sy))
        if lf >= 0.0:
            pos_pts.append((sx, sy))

    curve_d = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in curve_pts)
    area_d = ""
    if pos_pts:
        area_coords = (
            [(pos_pts[0][0], y_zero)]
            + pos_pts
            + [(pos_pts[-1][0], y_zero)]
        )
        area_d = (
            "M "
            + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in area_coords)
            + " Z"
        )

    u0_x, u0_y = map_left(0.0, _num(tc.homogeneous_eigenvalues[0]))
    u2_x, u2_y = map_left(2.0, _num(tc.coupled_eigenvalues[0]))
    u4_lam, _ = ring_dispersion_eigenvalues(a, b, c, d, mu, nu, sp.Integer(4))
    u4_x, u4_y = map_left(4.0, _num(u4_lam))

    # Right panel: Phase plane (dX, dY) in [-3.8, 3.8] x [-3.8, 3.8]
    rx0, ry0, rw, rh = 492.0, 62.0, 336.0, 290.0
    rcx, rcy = rx0 + rw / 2.0, ry0 + rh / 2.0
    r_scale = 36.0

    def map_right(dx: float, dy: float) -> tuple[float, float]:
        return (rcx + dx * r_scale, rcy - dy * r_scale)

    # Exact eigenvectors v_+ = (3, 1), v_- = (1, 3)
    vp_x, vp_y = map_right(3.0, 1.0)
    vpn_x, vpn_y = map_right(-3.0, -1.0)
    vm_x, vm_y = map_right(1.0, 3.0)
    vmn_x, vmn_y = map_right(-1.0, -3.0)

    # Analytical saddle trajectories u(t) = c+ e^(2t) (3,1) + c- e^(-14t) (1,3)
    saddle_paths: list[str] = []
    for sgn_p in (-1.0, 1.0):
        for sgn_m in (-1.0, 1.0):
            pts: list[tuple[float, float]] = []
            for step in range(-18, 22):
                t = step * 0.045
                cp = sgn_p * 0.34 * math.exp(2.0 * t)
                cm = sgn_m * 0.34 * math.exp(-3.2 * t)
                dx = 3.0 * cp + 1.0 * cm
                dy = 1.0 * cp + 3.0 * cm
                if abs(dx) <= 4.1 and abs(dy) <= 3.6:
                    pts.append(map_right(dx, dy))
            if len(pts) >= 2:
                d_str = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in pts)
                saddle_paths.append(d_str)

    graphics_lines = [
        f'    <rect x="{_fmt(px0)}" y="{_fmt(py0)}" width="{_fmt(pw)}" height="{_fmt(ph)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
        f'    <rect x="{_fmt(rx0)}" y="{_fmt(ry0)}" width="{_fmt(rw)}" height="{_fmt(rh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
    ]
    if area_d:
        graphics_lines.append(
            f'    <path d="{area_d}" fill="var(--geom-assert-bg)" stroke="none"/>'
        )

    highlights_lines = [
        f'    <circle cx="{_fmt(u2_x)}" cy="{_fmt(u2_y)}" r="10" '
        'fill="var(--geom-accent-bg)" stroke="var(--geom-accent)" stroke-width="1.4"/>',
        f'    <line x1="{_fmt(u2_x)}" y1="{_fmt(y_zero)}" x2="{_fmt(u2_x)}" y2="{_fmt(u2_y)}" '
        'stroke="var(--geom-accent)" stroke-width="1.3" stroke-dasharray="4 3"/>',
    ]

    elements_lines: list[str] = []
    # Grid lines on left panel
    for u_tick in range(0, 5):
        gx, _ = map_left(float(u_tick), 0.0)
        elements_lines.append(
            f'    <line x1="{_fmt(gx)}" y1="{_fmt(py0)}" x2="{_fmt(gx)}" '
            f'y2="{_fmt(py0 + ph)}" stroke="var(--geom-grid)" stroke-width="1"/>'
        )
    for l_tick in range(-2, 4):
        _, gy = map_left(0.0, float(l_tick))
        stroke = "var(--geom-axis)" if l_tick == 0 else "var(--geom-grid)"
        sw = "1.4" if l_tick == 0 else "1"
        elements_lines.append(
            f'    <line x1="{_fmt(px0)}" y1="{_fmt(gy)}" x2="{_fmt(px0 + pw)}" '
            f'y2="{_fmt(gy)}" stroke="{stroke}" stroke-width="{sw}"/>'
        )
    # Dispersion curve
    elements_lines.append(
        f'    <path d="{curve_d}" fill="none" stroke="var(--geom-assert)" '
        'stroke-width="2.6" stroke-linecap="round"/>'
    )
    # Right panel axes + saddle trajectories + eigenvectors
    elements_lines.extend(
        [
            f'    <line x1="{_fmt(rx0 + 10)}" y1="{_fmt(rcy)}" '
            f'x2="{_fmt(rx0 + rw - 10)}" y2="{_fmt(rcy)}" '
            'stroke="var(--geom-grid)" stroke-width="1.2"/>',
            f'    <line x1="{_fmt(rcx)}" y1="{_fmt(ry0 + 10)}" '
            f'x2="{_fmt(rcx)}" y2="{_fmt(ry0 + rh - 10)}" '
            'stroke="var(--geom-grid)" stroke-width="1.2"/>',
        ]
    )
    for spath in saddle_paths:
        elements_lines.append(
            f'    <path d="{spath}" fill="none" stroke="var(--geom-muted)" '
            'stroke-width="1.15" stroke-dasharray="3 3" opacity="0.72"/>'
        )
    elements_lines.extend(
        [
            f'    <line x1="{_fmt(vmn_x)}" y1="{_fmt(vmn_y)}" '
            f'x2="{_fmt(vm_x)}" y2="{_fmt(vm_y)}" '
            'stroke="var(--geom-coincide)" stroke-width="2.2"/>',
            f'    <line x1="{_fmt(vpn_x)}" y1="{_fmt(vpn_y)}" '
            f'x2="{_fmt(vp_x)}" y2="{_fmt(vp_y)}" '
            'stroke="var(--geom-accent)" stroke-width="2.8" '
            'marker-end="url(#turing-arrow-gold)"/>',
        ]
    )

    points_lines = [
        f'    <circle cx="{_fmt(u0_x)}" cy="{_fmt(u0_y)}" r="4.8" '
        'fill="var(--geom-coincide)" stroke="var(--geom-point-stroke)" stroke-width="1.8"/>',
        f'    <circle cx="{_fmt(u2_x)}" cy="{_fmt(u2_y)}" r="5.5" '
        'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.8"/>',
        f'    <circle cx="{_fmt(u4_x)}" cy="{_fmt(u4_y)}" r="4.2" '
        'fill="var(--geom-assert)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>',
        f'    <circle cx="{_fmt(rcx)}" cy="{_fmt(rcy)}" r="4.5" '
        'fill="var(--geom-fg)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>',
        f'    <circle cx="{_fmt(vp_x)}" cy="{_fmt(vp_y)}" r="5.0" '
        'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>',
        f'    <circle cx="{_fmt(vm_x)}" cy="{_fmt(vm_y)}" r="4.5" '
        'fill="var(--geom-coincide)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>',
    ]

    labels_lines = [
        '    <text x="64" y="30" class="title">Dispersion Curve λ₊(U) — Turing § 4</text>',
        '    <text x="64" y="48" class="subtitle">'
        'a = 5, b = −6, c = 6, d = −7 · μ = 1/2, ν = 9/2 (ν/μ = 9 &gt; r_c = 49/25)</text>',
        '    <text x="492" y="30" class="title">Antisymmetric Mode Phase Portrait (U = 2)</text>',
        '    <text x="492" y="48" class="subtitle">'
        'M = J₀ − 2 diag(μ, ν) · eigenvalues λ₊ = +2, λ₋ = −14</text>',
    ]
    for u_tick in range(0, 5):
        gx, _ = map_left(float(u_tick), 0.0)
        labels_lines.append(
            f'    <text x="{_fmt(gx)}" y="{_fmt(py0 + ph + 18)}" text-anchor="middle" '
            f'class="tick-label">{u_tick}</text>'
        )
    for l_tick in range(-2, 4):
        _, gy = map_left(0.0, float(l_tick))
        sign_lbl = f"+{l_tick}" if l_tick > 0 else str(l_tick)
        labels_lines.append(
            f'    <text x="{_fmt(px0 - 10)}" y="{_fmt(gy + 4)}" text-anchor="end" '
            f'class="tick-label">{sign_lbl}</text>'
        )
    labels_lines.extend(
        [
            f'    <text x="{_fmt(px0 + pw / 2)}" y="{_fmt(py0 + ph + 38)}" '
            'text-anchor="middle" class="note-label">Discrete Laplacian Eigenvalue U</text>',
            f'    <text x="{_fmt(u0_x + 10)}" y="{_fmt(u0_y + 16)}" class="cyan-label">'
            '(0, −1) stable</text>',
            f'    <text x="{_fmt(u2_x)}" y="{_fmt(u2_y - 16)}" text-anchor="middle" '
            'class="gold-label">max (U*=2, λ₊=+2)</text>',
            f'    <text x="{_fmt(u2_x + 62)}" y="{_fmt(y_zero - 14)}" '
            'class="green-label">unstable band</text>',
            f'    <text x="{_fmt(rx0 + rw - 14)}" y="{_fmt(rcy - 8)}" text-anchor="end" '
            'class="tick-label">ΔX</text>',
            f'    <text x="{_fmt(rcx + 8)}" y="{_fmt(ry0 + 22)}" class="tick-label">ΔY</text>',
            f'    <text x="{_fmt(vp_x + 2)}" y="{_fmt(vp_y + 22)}" text-anchor="end" '
            'class="gold-label">v₊ = (3, 1)ᵀ [λ₊ = +2]</text>',
            f'    <text x="{_fmt(vm_x - 10)}" y="{_fmt(vm_y + 4)}" text-anchor="end" '
            'class="cyan-label">v₋ = (1, 3)ᵀ [λ₋ = −14]</text>',
            f'    <text x="{_fmt(rcx)}" y="{_fmt(ry0 + rh + 38)}" text-anchor="middle" '
            'class="note-label">Spontaneous Symmetry Breaking Along (3, 1)ᵀ</text>',
        ]
    )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 420" '
            'width="880" height="420" class="geometor-svg euclid-graphic turing-diagram" '
            'data-graphic-id="turing-two-cell-eigenmodes">',
            _geom_css_block(),
            "  <defs>",
            '    <marker id="turing-arrow-gold" viewBox="0 0 10 10" refX="7" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto-start-reverse">',
            '      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--geom-accent)"/>',
            "    </marker>",
            "  </defs>",
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def render_ring_20_spectrum_svg() -> str:
    r"""Render Turing's § 10 ``N = 20`` ring mode ``s = 4`` and exact spread spectrum.

    Uses :func:`~geometor.turing.morphogenesis.twenty_cell_ring_spectrum` to plot
    both the 20-cell ring deformed by the :math:`s = 4` standing wave
    (:math:`U_4 = 3 - \phi \in \mathbb{Q}(\phi)`) and the complete exact spectrum
    :math:`U_s = 4\operatorname{spread}(\pi s / 20)` for :math:`s = 0, \dots, 10`.

    Returns:
        Valid XML SVG string with 5-layer ``.euclid-graphic`` structure.
    """
    spectrum = twenty_cell_ring_spectrum()

    # Left panel: 20-cell discrete ring centered at (215, 228)
    cx, cy, r0, amp = 215.0, 228.0, 122.0, 26.0

    # Continuous standing wave r(theta) = r0 + amp * cos(4 * theta)
    wave_pts: list[tuple[float, float]] = []
    for k in range(0, 161):
        theta = 2.0 * math.pi * k / 160.0
        rad = r0 + amp * math.cos(4.0 * theta)
        wave_pts.append((cx + rad * math.cos(theta), cy - rad * math.sin(theta)))
    wave_d = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in wave_pts) + " Z"

    # Exact 20-cell ring vertices
    base_pts: list[tuple[float, float]] = []
    mod_pts: list[tuple[float, float, float]] = []
    for r in range(20):
        theta_sym = sp.Integer(2) * sp.pi * sp.Integer(r) / sp.Integer(20)
        cos_t = _num(sp.cos(theta_sym))
        sin_t = _num(sp.sin(theta_sym))
        wave_val = _num(sp.cos(sp.Integer(4) * theta_sym))
        base_pts.append((cx + r0 * cos_t, cy - r0 * sin_t))
        rm = r0 + amp * wave_val
        mod_pts.append((cx + rm * cos_t, cy - rm * sin_t, wave_val))

    poly20_str = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in base_pts)

    # Right panel: Exact spread spectrum U_s for s = 0..10
    sx0, sy0, sw, sh = 468.0, 64.0, 364.0, 292.0

    def map_spec(s_val: float, u_val: float) -> tuple[float, float]:
        x = sx0 + (s_val / 10.0) * sw
        y = sy0 + sh - (u_val / 4.2) * sh
        return (x, y)

    env_pts: list[tuple[float, float]] = []
    for k in range(0, 101):
        sv = k / 10.0
        uv = 2.0 - 2.0 * math.cos(math.pi * sv / 10.0)
        env_pts.append(map_spec(sv, uv))
    env_d = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in env_pts)

    graphics_lines = [
        f'    <path d="{wave_d}" fill="var(--geom-assert-bg)" stroke="none"/>',
        f'    <rect x="{_fmt(sx0)}" y="{_fmt(sy0)}" width="{_fmt(sw)}" height="{_fmt(sh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
    ]

    # Highlight mode s = 4 in right panel
    u4_x, u4_y = map_spec(4.0, _num(spectrum[4].laplacian_u))
    highlights_lines = [
        f'    <circle cx="{_fmt(u4_x)}" cy="{_fmt(u4_y)}" r="10.5" '
        'fill="var(--geom-accent-bg)" stroke="var(--geom-accent)" stroke-width="1.5"/>',
    ]

    elements_lines = [
        f'    <circle cx="{_fmt(cx)}" cy="{_fmt(cy)}" r="{_fmt(r0)}" '
        'fill="none" stroke="var(--geom-grid)" stroke-width="1.2" stroke-dasharray="4 4"/>',
        f'    <polygon points="{poly20_str}" fill="none" stroke="var(--geom-muted)" '
        'stroke-width="1.0" opacity="0.65"/>',
        f'    <path d="{wave_d}" fill="none" stroke="var(--geom-assert)" stroke-width="2.4"/>',
    ]
    # Nodal diameters for cos(4*theta) = 0 at theta = pi/8 + k*pi/4
    for k in range(4):
        ang = math.pi / 8.0 + k * math.pi / 4.0
        x1 = cx - (r0 + 28.0) * math.cos(ang)
        y1 = cy + (r0 + 28.0) * math.sin(ang)
        x2 = cx + (r0 + 28.0) * math.cos(ang)
        y2 = cy - (r0 + 28.0) * math.sin(ang)
        elements_lines.append(
            f'    <line x1="{_fmt(x1)}" y1="{_fmt(y1)}" x2="{_fmt(x2)}" y2="{_fmt(y2)}" '
            'stroke="var(--geom-grid)" stroke-width="1" stroke-dasharray="2 4"/>'
        )
    # Radial spokes from base cell to modulated wave position
    for (bx, by), (mx, my, wv) in zip(base_pts, mod_pts, strict=True):
        col = "var(--geom-accent)" if wv > 0.05 else "var(--geom-coincide)"
        elements_lines.append(
            f'    <line x1="{_fmt(bx)}" y1="{_fmt(by)}" x2="{_fmt(mx)}" y2="{_fmt(my)}" '
            f'stroke="{col}" stroke-width="1.4" opacity="0.82"/>'
        )
    # Horizontal gridlines on right panel for U = 0, 1, 2, 3, 4
    for u_tick in range(0, 5):
        _, gy = map_spec(0.0, float(u_tick))
        stroke = "var(--geom-axis)" if u_tick == 0 else "var(--geom-grid)"
        elements_lines.append(
            f'    <line x1="{_fmt(sx0)}" y1="{_fmt(gy)}" x2="{_fmt(sx0 + sw)}" '
            f'y2="{_fmt(gy)}" stroke="{stroke}" stroke-width="1"/>'
        )
    # Smooth cosine envelope
    elements_lines.append(
        f'    <path d="{env_d}" fill="none" stroke="var(--geom-muted)" '
        'stroke-width="1.4" stroke-dasharray="5 3"/>'
    )

    # Spectral stems & points
    points_lines: list[str] = []
    for mx, my, wv in mod_pts:
        fill = (
            "var(--geom-accent)"
            if wv > 0.5
            else ("var(--geom-assert)" if wv >= 0.0 else "var(--geom-coincide)")
        )
        points_lines.append(
            f'    <circle cx="{_fmt(mx)}" cy="{_fmt(my)}" r="4.4" '
            f'fill="{fill}" stroke="var(--geom-point-stroke)" stroke-width="1.5"/>'
        )

    y_base = map_spec(0.0, 0.0)[1]
    for mode in spectrum:
        px, py = map_spec(float(mode.mode_s), _num(mode.laplacian_u))
        if mode.field_label == "Q":
            col = "var(--geom-assert)"
        elif mode.field_label == "Q(phi)":
            col = "var(--geom-accent)"
        else:
            col = "var(--geom-coincide)"
        elements_lines.append(
            f'    <line x1="{_fmt(px)}" y1="{_fmt(y_base)}" x2="{_fmt(px)}" y2="{_fmt(py)}" '
            f'stroke="{col}" stroke-width="2.2"/>'
        )
        points_lines.append(
            f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="5.0" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )

    labels_lines = [
        '    <text x="48" y="30" class="title">'
        '20-Cell Discrete Ring — Mode s = 4 Standing Wave</text>',
        '    <text x="48" y="48" class="subtitle">'
        'Wavelength = 5 cells · U₄ = 3 − φ ∈ Q(φ) · 4 activator crests</text>',
        '    <text x="468" y="30" class="title">'
        'Exact Laplacian Spectrum Uₛ = 4 spread(πs / 20)</text>',
        '    <text x="468" y="48" class="subtitle">'
        'Green: Q · Gold: Q(φ) (even modes) · Cyan: Q(φ, √(φ+2))</text>',
        f'    <text x="{_fmt(cx)}" y="{_fmt(cy - 6)}" text-anchor="middle" '
        'class="gold-label">N = 20</text>',
        f'    <text x="{_fmt(cx)}" y="{_fmt(cy + 12)}" text-anchor="middle" '
        'class="note-label">s = 4 · 5-cell λ</text>',
    ]
    for u_tick in range(0, 5):
        _, gy = map_spec(0.0, float(u_tick))
        labels_lines.append(
            f'    <text x="{_fmt(sx0 - 10)}" y="{_fmt(gy + 4)}" text-anchor="end" '
            f'class="tick-label">{u_tick}</text>'
        )
    for s_tick in range(0, 11):
        gx, _ = map_spec(float(s_tick), 0.0)
        labels_lines.append(
            f'    <text x="{_fmt(gx)}" y="{_fmt(sy0 + sh + 18)}" text-anchor="middle" '
            f'class="tick-label">{s_tick}</text>'
        )
    # Exact symbolic tags on golden & rational modes
    golden_tags = {
        2: ("φ⁻²", -4.0, -11.0),
        4: ("3−φ", -4.0, -14.0),
        5: ("2", 12.0, 4.0),
        6: ("φ²", -12.0, -10.0),
        8: ("2+φ", -12.0, -10.0),
        10: ("4", -14.0, -8.0),
    }
    for s_idx, (lbl, ox, oy) in golden_tags.items():
        px, py = map_spec(float(s_idx), _num(spectrum[s_idx].laplacian_u))
        cls = "green-label" if s_idx in (5, 10) else "gold-label"
        labels_lines.append(
            f'    <text x="{_fmt(px + ox)}" y="{_fmt(py + oy)}" text-anchor="middle" '
            f'class="{cls}">{lbl}</text>'
        )
    labels_lines.append(
        f'    <text x="{_fmt(sx0 + sw / 2)}" y="{_fmt(sy0 + sh + 40)}" text-anchor="middle" '
        'class="note-label">Fourier Mode Index s ∈ {0, …, 10}</text>'
    )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 440" '
            'width="880" height="440" class="geometor-svg euclid-graphic turing-diagram" '
            'data-graphic-id="turing-ring-20-spectrum">',
            _geom_css_block(),
            "  <defs/>",
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def render_parastichy_lattice_svg() -> str:
    r"""Render the ``SL(2, Z)`` cylindrical lattice and triple-wave resonance circle.

    Left panel displays the unrolled cylindrical Bravais lattice of golden-angle
    primordia (:math:`\alpha = \phi^{-2}`) with opposing ``(3, 5)`` parastichies
    and the unimodular fundamental parallelogram (:math:`\det = \pm 1`).
    Right panel displays Turing's reciprocal flow-vector critical circle
    :math:`|\mathbf{k}|^2 = k_c^2` inscribed with the exact equilateral resonance
    triangle :math:`\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{0}`
    (spread :math:`3/4`), enforcing :math:`m + n = p`.

    Returns:
        Valid XML SVG string with 5-layer ``.euclid-graphic`` structure.
    """
    proof = prove_triple_wave_resonance()
    if not proof.proved:
        raise ValueError("Triple-wave resonance proof failed")

    # Left panel: unrolled cylinder theta in [-0.5, 0.5], axial z in [0, 14]
    lx0, ly0, lw, lh = 56.0, 64.0, 354.0, 296.0
    div_exact = sp.simplify(sp.Integer(1) / PHI**2)  # (3 - sqrt(5))/2

    def map_cyl(theta_frac: float, n_val: float) -> tuple[float, float]:
        x = lx0 + (theta_frac + 0.5) * lw
        y = ly0 + lh - 18.0 - (n_val / 15.0) * (lh - 34.0)
        return (x, y)

    # Exact signed fractional offset in [-0.5, 0.5)
    prim_pos: dict[int, tuple[float, float]] = {}
    for n in range(15):
        raw = _num(sp.Integer(n) * div_exact)
        frac = ((raw + 0.5) % 1.0) - 0.5
        prim_pos[n] = map_cyl(frac, float(n))

    # Fundamental unimodular parallelogram spanned by P0, P3, P8, P5
    p0, p3, p5, p8 = prim_pos[0], prim_pos[3], prim_pos[5], prim_pos[8]
    para_pts = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in (p0, p3, p8, p5))

    # Right panel: critical instability circle in reciprocal space (m, kappa)
    rcx, rcy, kc_r = 656.0, 214.0, 118.0

    # Three exact equilateral unit vectors at 15 deg, 135 deg, 255 deg (120 deg apart)
    angles_deg = (18.0, 138.0, 258.0)
    k_vecs = [
        (kc_r * math.cos(math.radians(a)), -kc_r * math.sin(math.radians(a)))
        for a in angles_deg
    ]
    k_tips = [(rcx + vx, rcy + vy) for vx, vy in k_vecs]
    tri_pts = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in k_tips)

    graphics_lines = [
        f'    <rect x="{_fmt(lx0)}" y="{_fmt(ly0)}" width="{_fmt(lw)}" height="{_fmt(lh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
        f'    <polygon points="{para_pts}" fill="var(--geom-accent-bg)" '
        'stroke="var(--geom-accent)" stroke-width="1.8"/>',
        f'    <polygon points="{tri_pts}" fill="var(--geom-assert-bg)" '
        'stroke="var(--geom-assert)" stroke-width="1.8" stroke-dasharray="5 3"/>',
    ]

    highlights_lines = [
        f'    <circle cx="{_fmt(rcx)}" cy="{_fmt(rcy)}" r="{_fmt(kc_r)}" '
        'fill="none" stroke="var(--geom-accent)" stroke-width="2.0" opacity="0.88"/>',
    ]

    elements_lines = [
        # Vertical cylinder axis theta = 0
        f'    <line x1="{_fmt(lx0 + lw / 2)}" y1="{_fmt(ly0)}" '
        f'x2="{_fmt(lx0 + lw / 2)}" y2="{_fmt(ly0 + lh)}" '
        'stroke="var(--geom-grid)" stroke-width="1.2" stroke-dasharray="4 4"/>',
    ]

    # Parastichy chains: +3 (emerald) and +5 (gold)
    for n in range(15):
        if n + 3 < 15:
            x1, y1 = prim_pos[n]
            x2, y2 = prim_pos[n + 3]
            if abs(x2 - x1) < lw * 0.55:
                elements_lines.append(
                    f'    <line x1="{_fmt(x1)}" y1="{_fmt(y1)}" x2="{_fmt(x2)}" y2="{_fmt(y2)}" '
                    'stroke="var(--geom-assert)" stroke-width="1.6" opacity="0.82"/>'
                )
        if n + 5 < 15:
            x1, y1 = prim_pos[n]
            x2, y2 = prim_pos[n + 5]
            if abs(x2 - x1) < lw * 0.55:
                elements_lines.append(
                    f'    <line x1="{_fmt(x1)}" y1="{_fmt(y1)}" x2="{_fmt(x2)}" y2="{_fmt(y2)}" '
                    'stroke="var(--geom-accent)" stroke-width="1.6" opacity="0.82"/>'
                )

    # Reciprocal axes + three wavevector arrows k1, k2, k3
    elements_lines.extend(
        [
            f'    <line x1="{_fmt(rcx - kc_r - 26)}" y1="{_fmt(rcy)}" '
            f'x2="{_fmt(rcx + kc_r + 26)}" y2="{_fmt(rcy)}" '
            'stroke="var(--geom-grid)" stroke-width="1.2"/>',
            f'    <line x1="{_fmt(rcx)}" y1="{_fmt(rcy - kc_r - 24)}" '
            f'x2="{_fmt(rcx)}" y2="{_fmt(rcy + kc_r + 24)}" '
            'stroke="var(--geom-grid)" stroke-width="1.2"/>',
        ]
    )
    vec_colors = ("var(--geom-assert)", "var(--geom-accent)", "var(--geom-coincide)")
    for (tx, ty), col in zip(k_tips, vec_colors, strict=True):
        elements_lines.append(
            f'    <line x1="{_fmt(rcx)}" y1="{_fmt(rcy)}" x2="{_fmt(tx)}" y2="{_fmt(ty)}" '
            f'stroke="{col}" stroke-width="2.5" marker-end="url(#turing-arrow-fg)"/>'
        )

    points_lines: list[str] = []
    for n, (px, py) in prim_pos.items():
        highlight = n in (0, 3, 5, 8)
        fill = "var(--geom-accent)" if highlight else "var(--geom-fg)"
        rad = 5.0 if highlight else 3.8
        points_lines.append(
            f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="{_fmt(rad)}" '
            f'fill="{fill}" stroke="var(--geom-point-stroke)" stroke-width="1.5"/>'
        )
    points_lines.append(
        f'    <circle cx="{_fmt(rcx)}" cy="{_fmt(rcy)}" r="4.0" '
        'fill="var(--geom-fg)" stroke="var(--geom-point-stroke)" stroke-width="1.5"/>'
    )
    for (tx, ty), col in zip(k_tips, vec_colors, strict=True):
        points_lines.append(
            f'    <circle cx="{_fmt(tx)}" cy="{_fmt(ty)}" r="5.0" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )

    labels_lines = [
        '    <text x="56" y="30" class="title">'
        'SL(2, Z) Cylindrical Bravais Lattice — (3, 5) Parastichies</text>',
        '    <text x="56" y="48" class="subtitle">'
        'Divergence α = φ⁻² · Unimodular fundamental cell {0, 3, 5, 8} (area = 1)</text>',
        '    <text x="488" y="30" class="title">'
        'Critical-Circle Triple-Wave Resonance</text>',
        '    <text x="488" y="48" class="subtitle">'
        '|kⱼ|² = k_c² · k₁ + k₂ + k₃ = 0 · spread = 3/4 ⇒ m + n = p</text>',
        f'    <text x="{_fmt(lx0 + lw / 2)}" y="{_fmt(ly0 + lh + 24)}" text-anchor="middle" '
        'class="note-label">Azimuthal Turn Fraction θ ∈ [−1/2, +1/2)</text>',
        f'    <text x="{_fmt(rcx)}" y="{_fmt(ly0 + lh + 24)}" text-anchor="middle" '
        'class="note-label">Fibonacci Transition: (m, n) → (n, m + n)</text>',
        f'    <text x="{_fmt(rcx + kc_r + 12)}" y="{_fmt(rcy - 8)}" '
        'class="tick-label">m</text>',
        f'    <text x="{_fmt(rcx + 8)}" y="{_fmt(rcy - kc_r - 12)}" '
        'class="tick-label">κ</text>',
    ]
    for n in (0, 1, 2, 3, 5, 8, 13):
        px, py = prim_pos[n]
        cls = "gold-label" if n in (0, 3, 5, 8) else "tick-label"
        ox = 10.0 if n != 3 else -12.0
        labels_lines.append(
            f'    <text x="{_fmt(px + ox)}" y="{_fmt(py + 4)}" text-anchor="middle" '
            f'class="{cls}">{n}</text>'
        )
    k_labels = (
        ("k₁ (m=3)", "green-label", 16.0, -8.0),
        ("k₂ (n=5)", "gold-label", -22.0, -14.0),
        ("k₃ (−p=−8)", "cyan-label", 10.0, 22.0),
    )
    for (tx, ty), (txt, cls, ox, oy) in zip(k_tips, k_labels, strict=True):
        labels_lines.append(
            f'    <text x="{_fmt(tx + ox)}" y="{_fmt(ty + oy)}" text-anchor="middle" '
            f'class="{cls}">{txt}</text>'
        )
    labels_lines.append(
        f'    <text x="{_fmt(rcx + 36)}" y="{_fmt(rcy + 28)}" '
        'class="gold-label">120° (s = 3/4)</text>'
    )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 430" '
            'width="880" height="430" class="geometor-svg euclid-graphic turing-diagram" '
            'data-graphic-id="turing-parastichy-lattice">',
            _geom_css_block(),
            "  <defs>",
            '    <marker id="turing-arrow-fg" viewBox="0 0 10 10" refX="7" refY="5" '
            'markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
            '      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--geom-fg)"/>',
            "    </marker>",
            "  </defs>",
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def render_platonic_harmonic_solid_svg(
    solid_name: str,
    *,
    yaw_deg: float = 28.0,
    pitch_deg: float = 19.0,
    style: str = "woodcut_vacuum",
    width: int = 540,
    height: int = 480,
    graphic_id: str | None = None,
) -> str:
    """Render a vacuated Platonic spherical-harmonic cage via ``geometor.polyhedra``.

    Args:
        solid_name: Canonical Platonic name (``"tetrahedron"``, ``"octahedron"``,
            or ``"icosahedron"``).
        yaw_deg: Orbit camera yaw angle in degrees.
        pitch_deg: Orbit camera pitch angle in degrees.
        style: ``geometor.polyhedra`` SVG style (defaults to ``"woodcut_vacuum"``).
        width: Viewport width in pixels.
        height: Viewport height in pixels.
        graphic_id: Optional ``data-graphic-id`` attribute.

    Returns:
        Valid XML ``.euclid-graphic`` SVG string with zero ``<script>`` elements.
    """
    from geometor.polyhedra import build_catalog_solid, render_solid_svg, vacuate

    solid = build_catalog_solid(solid_name)
    cage = vacuate(solid, aperture=sp.Rational(3, 5), shell=sp.Rational(4, 5))
    gid = graphic_id or f"turing-{solid_name}-harmonic"
    return render_solid_svg(
        cage,
        yaw_deg=yaw_deg,
        pitch_deg=pitch_deg,
        width=width,
        height=height,
        style=style,
        show_hidden_edges=True,
        graphic_id=gid,
    )


def render_spherical_harmonics_svg() -> str:
    r"""Render the vacuated icosahedral :math:`I_h` :math:`\ell = 6` radiolarian cage.

    Produces the canonical ``turing_spherical_harmonics.svg`` honoring Alan Turing
    and Bernard Richards (1954) alongside Ernst Haeckel's *Circogonia icosahedra*.
    """
    return render_platonic_harmonic_solid_svg(
        "icosahedron",
        yaw_deg=26.0,
        pitch_deg=18.0,
        style="woodcut_vacuum",
        width=540,
        height=480,
        graphic_id="turing-spherical-harmonics-l6",
    )


def render_medallion_svg() -> str:
    r"""Render the clean ``emblem_only`` Pantheon medallion for ``geometor/turing``.

    Dimensions ``viewBox="0 0 200 200"``, dark circular badge ``#0e1410`` with
    emerald ``#2e6f40`` and gold ``#d4af37`` accents depicting:

    - A 20-cell reaction-diffusion ring (:math:`N = 20`, Turing § 10),
    - A continuous sinusoidal standing wave (:math:`s = 4`, :math:`U_4 = 3 - \phi`),
    - A central projected icosahedral radiolarian core (:math:`I_h`, :math:`\ell = 6`).
    """
    cx, cy = 100.0, 100.0
    ring_r = 72.0
    wave_amp = 9.0

    # Continuous 4-lobed standing wave around the 20-cell ring
    wave_pts: list[tuple[float, float]] = []
    for k in range(160):
        ang = 2.0 * math.pi * k / 160.0
        rad = ring_r + wave_amp * math.cos(4.0 * ang)
        wave_pts.append((cx + rad * math.cos(ang), cy - rad * math.sin(ang)))
    wave_d = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in wave_pts) + " Z"

    # 20 exact ring cell markers
    ring_dots: list[str] = []
    for r in range(20):
        theta_sym = sp.Integer(2) * sp.pi * sp.Integer(r) / sp.Integer(20)
        c_val = _num(sp.cos(theta_sym))
        s_val = _num(sp.sin(theta_sym))
        crest = _num(sp.cos(sp.Integer(4) * theta_sym))
        rad = ring_r + wave_amp * crest
        px = cx + rad * c_val
        py = cy - rad * s_val
        fill = "#d4af37" if crest > 0.45 else "#4ade80"
        rad_dot = 2.6 if crest > 0.45 else 1.8
        ring_dots.append(
            f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="{_fmt(rad_dot)}" fill="{fill}"/>'
        )

    # Central icosahedral radiolarian core: regular 10-gon outer rim + dual pentagons
    outer_r = 34.0
    inner_r = _num(sp.Integer(34) / PHI)
    dec_pts = [
        (
            cx + outer_r * math.cos(math.radians(90.0 + 36.0 * i)),
            cy - outer_r * math.sin(math.radians(90.0 + 36.0 * i)),
        )
        for i in range(10)
    ]
    pent_a = [
        (
            cx + inner_r * math.cos(math.radians(90.0 + 72.0 * i)),
            cy - inner_r * math.sin(math.radians(90.0 + 72.0 * i)),
        )
        for i in range(5)
    ]
    pent_b = [
        (
            cx + inner_r * math.cos(math.radians(126.0 + 72.0 * i)),
            cy - inner_r * math.sin(math.radians(126.0 + 72.0 * i)),
        )
        for i in range(5)
    ]

    ico_lines: list[str] = []
    # Outer decagon + dual inner pentagons + icosahedral struts
    dec_str = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in dec_pts)
    pa_str = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in pent_a)
    pb_str = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in pent_b)
    ico_lines.append(
        f'    <polygon points="{dec_str}" fill="rgba(46, 111, 64, 0.22)" '
        'stroke="#d4af37" stroke-width="1.2"/>'
    )
    ico_lines.append(
        f'    <polygon points="{pb_str}" fill="none" stroke="#2e6f40" '
        'stroke-width="0.95" opacity="0.85"/>'
    )
    ico_lines.append(
        f'    <polygon points="{pa_str}" fill="none" stroke="#e2e8f0" stroke-width="1.15"/>'
    )
    for i in range(5):
        # Connect outer decagon vertices to corresponding inner pentagon vertices
        o_even = dec_pts[2 * i]
        o_odd = dec_pts[2 * i + 1]
        o_prev = dec_pts[(2 * i - 1) % 10]
        pa = pent_a[i]
        pb = pent_b[i]
        for (x1, y1), (x2, y2), col, sw in (
            (o_even, pa, "#d4af37", "1.0"),
            (o_odd, pa, "#e2e8f0", "0.8"),
            (o_prev, pa, "#e2e8f0", "0.8"),
            (o_odd, pb, "#2e6f40", "0.85"),
            (pa, (cx, cy), "#d4af37", "0.85"),
        ):
            ico_lines.append(
                f'    <line x1="{_fmt(x1)}" y1="{_fmt(y1)}" x2="{_fmt(x2)}" y2="{_fmt(y2)}" '
                f'stroke="{col}" stroke-width="{sw}" opacity="0.88"/>'
            )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" '
            'width="200" height="200" class="euclid-graphic medallion-coin">',
            '  <g data-layer="graphics" id="graphics">',
            '    <circle cx="100" cy="100" r="95" fill="#0e1410" '
            'stroke="#d4af37" stroke-width="2.0"/>',
            '    <circle cx="100" cy="100" r="89" fill="none" '
            'stroke="#2e6f40" stroke-width="1.0" opacity="0.85"/>',
            f'    <path d="{wave_d}" fill="rgba(46, 111, 64, 0.24)" stroke="none"/>',
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            '    <circle cx="100" cy="100" r="72" fill="none" '
            'stroke="#2e6f40" stroke-width="0.9" stroke-dasharray="3 3" opacity="0.75"/>',
            '    <circle cx="100" cy="100" r="50" fill="none" '
            'stroke="#2e6f40" stroke-width="0.7" opacity="0.55"/>',
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            f'    <path d="{wave_d}" fill="none" stroke="#4ade80" stroke-width="1.8"/>',
            *ico_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *ring_dots,
            '    <circle cx="100" cy="100" r="3.0" fill="#d4af37"/>',
            "  </g>",
            '  <g data-layer="labels" id="labels"/>',
            "</svg>\n",
        ]
    )


def generate_all_figures(docsrc_dir: Path) -> dict[str, Path]:
    """Generate and write all calibrated SVGs and the Pantheon medallion into ``docsrc/``.

    Args:
        docsrc_dir: Path to the repository's ``docsrc/`` directory.

    Returns:
        Mapping of logical figure keys to written output :class:`~pathlib.Path` objects.
    """
    outputs: dict[str, tuple[Path, str]] = {
        "medallion": (
            docsrc_dir / "_static" / "medallion.svg",
            render_medallion_svg(),
        ),
        "two_cell_eigenmodes": (
            docsrc_dir / "catalog" / "01_two_cell_instability" / "turing_two_cell_eigenmodes.svg",
            render_two_cell_eigenmodes_svg(),
        ),
        "ring_20_spectrum": (
            docsrc_dir / "catalog" / "02_ring_spread_spectrum" / "turing_ring_20_spectrum.svg",
            render_ring_20_spectrum_svg(),
        ),
        "parastichy_lattice": (
            docsrc_dir / "catalog" / "04_parastichy_matrices" / "turing_parastichy_lattice.svg",
            render_parastichy_lattice_svg(),
        ),
        "triple_wave_resonance": (
            docsrc_dir / "catalog" / "05_triple_wave_resonance" / "turing_parastichy_lattice.svg",
            render_parastichy_lattice_svg(),
        ),
        "octahedral_mode": (
            docsrc_dir / "catalog" / "06_spherical_gastrulation" / "turing_octahedral_mode.svg",
            render_platonic_harmonic_solid_svg(
                "octahedron",
                yaw_deg=30.0,
                pitch_deg=22.0,
                graphic_id="turing-octahedral-l4",
            ),
        ),
        "tetrahedral_mode": (
            docsrc_dir / "catalog" / "06_spherical_gastrulation" / "turing_tetrahedral_mode.svg",
            render_platonic_harmonic_solid_svg(
                "tetrahedron",
                yaw_deg=36.0,
                pitch_deg=20.0,
                graphic_id="turing-tetrahedral-l3",
            ),
        ),
        "spherical_harmonics": (
            docsrc_dir / "catalog" / "07_icosahedral_radiolaria" / "turing_spherical_harmonics.svg",
            render_spherical_harmonics_svg(),
        ),
    }

    written: dict[str, Path] = {}
    for key, (path, content) in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written[key] = path
    return written

"""Drawing helpers for materials-science explainers (Manim CE).

    from materials_draw import (micrograph, wrench, dislocation_lattice, unit_cell,
                                solid_solution, needles_micrograph)

micrograph()          etched polycrystal (Voronoi grains), optional pearlite lamellae
needles_micrograph()  martensite-like needles inside grains
wrench()              macro part with a brushed-steel look
dislocation_lattice() 2-D crystal with an edge dislocation (Volterra displacement field)
unit_cell()           rotating BCC/FCC unit cell (orthographic projection, morphable)
solid_solution()      interstitial / substitutional solid-solution lattices
"""
import numpy as np
from manim import *
from scipy.spatial import Voronoi
from shapely.geometry import Polygon as SPoly, LineString, box as sbox, Point
from shapely.ops import unary_union

ETCH_LIGHT = ["#D9D9D6", "#CFCFCB", "#E3E3DF", "#C6C6C2", "#DADAD4", "#D2D1CB"]
BOUNDARY = "#2B2B2B"
LAMELLA_DARK = "#3A3A3A"
PEARLITE_BASE = "#A9A8A2"
FE = "#9AA5B1"
C_ATOM = "#2C2C2C"
CR_ATOM = "#E59866"


# ---------------------------------------------------------------- geometry utils
def _shapely_to_vmob(geom, **style):
    """Shapely (Multi)Polygon -> VMobject (holes cut out via reversed sub-paths)."""
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    vm = VMobject(**style)
    for p in polys:
        rings = [np.array(p.exterior.coords)] + [np.array(r.coords)[::-1] for r in p.interiors]
        for ring in rings:
            pts = [np.array([x, y, 0.0]) for x, y in ring]
            vm.start_new_path(pts[0])
            vm.add_points_as_corners(pts[1:])
    return vm


def _voronoi_cells(n, w, h, seed, relax=2):
    rng = np.random.default_rng(seed)
    pts = np.column_stack([rng.uniform(-w / 2, w / 2, n), rng.uniform(-h / 2, h / 2, n)])
    frame = sbox(-w / 2, -h / 2, w / 2, h / 2)
    for it in range(relax + 1):
        mirrored = np.vstack([pts,
                              np.column_stack([-w - pts[:, 0], pts[:, 1]]),
                              np.column_stack([w - pts[:, 0], pts[:, 1]]),
                              np.column_stack([pts[:, 0], -h - pts[:, 1]]),
                              np.column_stack([pts[:, 0], h - pts[:, 1]])])
        vor = Voronoi(mirrored)
        cells = []
        for i in range(n):
            region = vor.regions[vor.point_region[i]]
            poly = SPoly(vor.vertices[region]).intersection(frame)
            cells.append(poly)
        if it < relax:  # Lloyd relaxation -> rounder, more realistic grains
            pts = np.array([[c.centroid.x, c.centroid.y] for c in cells])
    return cells


# ---------------------------------------------------------------- micrographs
def micrograph(width=12, height=6.4, n=70, seed=1, pearlite_frac=0.0, spacing=0.075,
               boundary_width=2.0, center=ORIGIN):
    """Etched polycrystal. Returns VGroup(cells, lamellae, boundaries, frame) with
    .polys (shapely), .is_pearlite (bool list), .centers attached."""
    polys = _voronoi_cells(n, width, height, seed)
    rng = np.random.default_rng(seed + 100)
    is_p = list(rng.random(n) < pearlite_frac)
    cells, lam, bnds = VGroup(), VGroup(), VGroup()
    for poly, p in zip(polys, is_p):
        color = PEARLITE_BASE if p else ETCH_LIGHT[rng.integers(len(ETCH_LIGHT))]
        cells.add(_shapely_to_vmob(poly, fill_color=color, fill_opacity=1, stroke_width=0))
        bnds.add(_shapely_to_vmob(poly, fill_opacity=0, stroke_color=BOUNDARY, stroke_width=boundary_width))
        if p:
            ang = rng.uniform(0, PI)
            d = np.array([np.cos(ang), np.sin(ang)])
            nrm = np.array([-d[1], d[0]])
            c = np.array([poly.centroid.x, poly.centroid.y])
            R = np.sqrt(poly.area) * 1.2 + 0.5
            seg = VGroup()
            for k in np.arange(-R, R, spacing):
                line = LineString([c + nrm * k - d * R, c + nrm * k + d * R]).intersection(poly)
                for part in ([line] if line.geom_type == "LineString" else getattr(line, "geoms", [])):
                    if part.geom_type == "LineString" and part.length > 0.02:
                        (x1, y1), (x2, y2) = part.coords[0], part.coords[-1]
                        seg.add(Line([x1, y1, 0], [x2, y2, 0], stroke_color=LAMELLA_DARK, stroke_width=1.6))
            lam.add(seg)
        else:
            lam.add(VGroup())
    frame = Rectangle(width=width, height=height, stroke_color=GREY_B, stroke_width=3)
    g = VGroup(cells, lam, bnds, frame).move_to(center)
    g.polys, g.is_pearlite = polys, is_p
    g.centers = [np.array([p.centroid.x, p.centroid.y, 0]) + (center - ORIGIN) for p in polys]
    return g


def orientation_marks(g, seed=5, length=0.32, color="#FFC94D"):
    """Short parallel strokes in each grain showing its crystal orientation."""
    rng = np.random.default_rng(seed)
    out = VGroup()
    off = g[3].get_center()
    for poly in g.polys:
        ang = rng.uniform(0, PI)
        d = np.array([np.cos(ang), np.sin(ang), 0]) * length / 2
        n = np.array([-np.sin(ang), np.cos(ang), 0]) * 0.13
        c = np.array([poly.centroid.x, poly.centroid.y, 0]) + off
        if poly.area < 0.25:
            continue
        out.add(VGroup(*[Line(c + k * n - d, c + k * n + d, stroke_color=color, stroke_width=3)
                         for k in (-1, 0, 1)]))
    return out


def needles_micrograph(width=12, height=6.4, n=18, seed=7, needles_per=26, center=ORIGIN):
    """Prior-austenite grains filled with lath/plate 'needles' (martensite look)."""
    polys = _voronoi_cells(n, width, height, seed, relax=1)
    rng = np.random.default_rng(seed)
    cells, ndl, bnds = VGroup(), VGroup(), VGroup()
    for poly in polys:
        cells.add(_shapely_to_vmob(poly, fill_color="#B9B6AE", fill_opacity=1, stroke_width=0))
        bnds.add(_shapely_to_vmob(poly, fill_opacity=0, stroke_color=BOUNDARY, stroke_width=2))
        base = rng.uniform(0, PI)
        for _ in range(needles_per):
            ang = base + rng.choice([0, PI / 3, 2 * PI / 3]) + rng.normal(0, 0.08)
            c = np.array([rng.uniform(*poly.bounds[0::2]), rng.uniform(*poly.bounds[1::2])])
            if not poly.contains(Point(c)):
                continue
            L = rng.uniform(0.3, 1.1)
            d = np.array([np.cos(ang), np.sin(ang)]) * L / 2
            line = LineString([c - d, c + d]).intersection(poly)
            if line.geom_type == "LineString" and line.length > 0.05:
                (x1, y1), (x2, y2) = line.coords[0], line.coords[-1]
                ndl.add(Line([x1, y1, 0], [x2, y2, 0], stroke_color="#4D4A45",
                             stroke_width=rng.uniform(2, 5)))
    frame = Rectangle(width=width, height=height, stroke_color=GREY_B, stroke_width=3)
    return VGroup(cells, ndl, bnds, frame).move_to(center)


# ---------------------------------------------------------------- macro part
def wrench(length=9.0):
    """Open-end/ring spanner as one shapely shape, brushed-steel gradient."""
    handle = sbox(-length / 2 + 1.0, -0.42, length / 2 - 1.0, 0.42)
    jaw = Point(-length / 2 + 0.6, 0).buffer(1.05, resolution=48)
    jaw = jaw.difference(sbox(-length / 2 - 1.0, -0.45, -length / 2 + 0.75, 0.45))
    ring = Point(length / 2 - 0.6, 0).buffer(1.0, resolution=48)
    hexagon = SPoly([(length / 2 - 0.6 + 0.55 * np.cos(a), 0.55 * np.sin(a)) for a in np.linspace(0, TAU, 7)[:-1]])
    shape = unary_union([handle, jaw, ring]).difference(hexagon)
    w = _shapely_to_vmob(shape, stroke_color="#5D6D7E", stroke_width=3, fill_opacity=1)
    w.set_fill(color=[GREY_A, "#8A949E", GREY_B, "#6C7680"], opacity=1)
    w.set_sheen_direction(UR)
    groove = Line([-length / 2 + 1.6, 0, 0], [length / 2 - 1.8, 0, 0], stroke_color="#5D6D7E", stroke_width=3)
    return VGroup(w, groove)


# ---------------------------------------------------------------- atomic scale
def dislocation_lattice(x0, a=0.42, cols=31, rows=13, nu=0.3, center=ORIGIN, radius=0.12,
                        color=FE, core_y=0.0, highlight=None):
    """Atoms of a square lattice displaced by an edge dislocation at (x0, core_y).
    Slip plane is y = core_y (between two atom rows). Burgers vector b = a along +x."""
    b = a
    xs = (np.arange(cols) - (cols - 1) / 2) * a
    ys = (np.arange(rows) - (rows - 1) / 2) * a  # rows even/odd -> keep core between rows
    if rows % 2 == 1:
        ys = ys + a / 2
    dots = VGroup()
    for y in ys:
        for x in xs:
            dx, dy = x - x0, y - core_y
            r2 = dx * dx + dy * dy + 1e-9
            ux = b / (2 * PI) * (np.arctan2(dy, dx) + dx * dy / (2 * (1 - nu) * r2))
            uy = -b / (2 * PI) * ((1 - 2 * nu) / (4 * (1 - nu)) * np.log(r2 / a ** 2) + (dx * dx - dy * dy) / (4 * (1 - nu) * r2))
            dots.add(Dot([x + ux, y + uy, 0], radius=radius, color=color))
    if highlight:  # colour the extra half-plane: top atoms in the column closest to the core
        for i, y in enumerate(ys):
            if y <= core_y:
                continue
            row = dots[i * cols:(i + 1) * cols]
            best = min(row, key=lambda d: abs(d.get_center()[0] - x0))
            if abs(best.get_center()[0] - x0) < a * 0.6:
                best.set_color(highlight)
    return dots.shift(center)


def dislocation_symbol(color="#FFC94D", size=0.35):
    """The ⊥ symbol marking an edge dislocation core."""
    return VGroup(Line(LEFT * size / 2, RIGHT * size / 2), Line(ORIGIN, UP * size * 0.9)).set_stroke(color, 6)


def unit_cell(kind_mix=0.0, phi=0.6, tilt=0.42, size=3.0, center=ORIGIN, atom_r=0.28,
              corner_color=FE, center_color="#FFC94D", face_color="#5DADE2"):
    """Cube unit cell. kind_mix: 0 = BCC (body-centre atom), 1 = FCC (face atoms)."""
    corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], dtype=float)
    faces = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dtype=float)
    body = np.array([[0, 0, 0]], dtype=float)
    Rz = np.array([[np.cos(phi), -np.sin(phi), 0], [np.sin(phi), np.cos(phi), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, np.cos(tilt), -np.sin(tilt)], [0, np.sin(tilt), np.cos(tilt)]])
    M = Rx @ Rz

    def proj(p):
        q = M @ p
        return np.array([q[0], q[2], 0]) * size / 2 + center, q[1]  # depth = y

    edges = VGroup()
    for i in range(8):
        for j in range(i + 1, 8):
            if np.sum(np.abs(corners[i] - corners[j])) == 2:
                (p1, _), (p2, _) = proj(corners[i]), proj(corners[j])
                edges.add(Line(p1, p2, stroke_color=GREY_B, stroke_width=3, stroke_opacity=0.8))
    atoms = []
    for p in corners:
        atoms.append((p, corner_color, 1.0))
    atoms.append((body[0], center_color, 1 - kind_mix))
    for p in faces:
        atoms.append((p, face_color, kind_mix))
    drawn = []
    for p, col, op in atoms:
        if op <= 0.01:
            continue
        pos, depth = proj(p)
        shade = 0.75 + 0.25 * (-depth + 1) / 2  # nearer = brighter
        dot = Circle(atom_r * (0.9 + 0.1 * (-depth + 1) / 2), stroke_color=WHITE, stroke_width=1.5,
                     stroke_opacity=0.5 * op, fill_color=interpolate_color(ManimColor("#1C2833"), ManimColor(col), shade),
                     fill_opacity=op).move_to(pos)
        drawn.append((depth, dot))
    drawn.sort(key=lambda t: -t[0])  # far first
    return VGroup(edges, VGroup(*[d for _, d in drawn]))


def solid_solution(kind="interstitial", a=0.62, cols=9, rows=6, seed=2, center=ORIGIN):
    """Square host lattice with interstitial (small, in gaps) or substitutional
    (larger, replacing host) solute atoms; neighbours relax away from each solute."""
    rng = np.random.default_rng(seed)
    xs = (np.arange(cols) - (cols - 1) / 2) * a
    ys = (np.arange(rows) - (rows - 1) / 2) * a
    host = [np.array([x, y, 0.0]) for y in ys for x in xs]
    solutes, sub_idx = [], set()
    if kind == "interstitial":
        gaps = [np.array([x + a / 2, y + a / 2, 0.0]) for y in ys[:-1] for x in xs[:-1]]
        for k in rng.choice(len(gaps), size=4, replace=False):
            solutes.append(gaps[k])
    else:
        inner = [i for i, p in enumerate(host) if abs(p[0]) < xs[-1] - 0.1 and abs(p[1]) < ys[-1] - 0.1]
        for k in rng.choice(inner, size=4, replace=False):
            sub_idx.add(int(k))
            solutes.append(host[k])
    moved = []
    for i, p in enumerate(host):
        if i in sub_idx:
            continue
        d = np.zeros(3)
        for s in solutes:
            v = p - s
            r = np.linalg.norm(v)
            if 1e-6 < r < 1.2 * a:
                d += v / r * 0.07 * a * (1.2 * a - r) / (0.5 * a)
        moved.append(p + d)
    host_dots = VGroup(*[Circle(0.24, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1,
                                stroke_opacity=0.4).move_to(p) for p in moved])
    if kind == "interstitial":
        sol = VGroup(*[Circle(0.12, fill_color=C_ATOM, fill_opacity=1, stroke_color="#FFC94D", stroke_width=3.5).move_to(s)
                       for s in solutes])
    else:
        sol = VGroup(*[Circle(0.3, fill_color=CR_ATOM, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(s)
                       for s in solutes])
    return VGroup(host_dots, sol).move_to(center)

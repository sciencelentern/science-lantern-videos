"""4:5 thumbnails (1080x1350) for the LinkedIn series 'Microscopy & Characterization'.

    cd manim/linkedin
    manim -s thumbs.py ThumbSEM        # ThumbOptical, ThumbSEM, ThumbSEBSE, ThumbEDS, ThumbEBSD, ThumbTEM, ThumbXRD

Same series look on every cover: brand row, big title (2-3 words), one hook line,
one bold visual, and a 'part n of 7' tracker at the bottom.
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
sys.path.insert(0, str(HERE.parent / "longform"))

from manim import *
from branding import logo_mark, GOLD, NAVY
from materials_draw import micrograph, _shapely_to_vmob
from microscopy import kikuchi_disc, ipf_colors, sem_column, BEAM, SE_C, BSE_C, XR_C, TEAL, RED_L, GREEN_L, BLUE_L, TOTAL

V0 = np.array([0.0, -1.15, 0.0])         # visual centre; visual area ~ x ±4.3, y 1.4 .. -3.9


def pop(text, size, color=WHITE, stroke=12, weight=HEAVY):
    t = MarkupText(text.replace("&", "&amp;"), font="Inter", font_size=size, color=color, weight=weight)
    t.set_stroke(BLACK, stroke, background=True)
    return t


def fitw(m, w):
    return m.scale_to_fit_width(w) if m.width > w else m


def glow(color, r=3.0, center=ORIGIN, strength=0.35):
    return VGroup(*[Circle(r * k, fill_color=color, fill_opacity=strength * (1 - k) ** 1.5 + 0.02, stroke_width=0).move_to(center)
                    for k in np.linspace(0.15, 1.0, 9)])


class Thumb(Scene):
    NUM = 1
    TITLE = []            # [(text, color)], one line each
    HOOK = ""
    ACCENT = GOLD

    def visual(self):
        return VGroup()

    def construct(self):
        self.add(glow(self.ACCENT, 6.0, V0, 0.28))
        self.add(self.visual())
        # brand row
        m = logo_mark(0.95)
        names = VGroup(Text("The Science Lantern", font="Inter", font_size=26, weight=HEAVY, color=WHITE),
                       Text("O. Dabou, PhD", font="Inter", font_size=22, weight=BOLD, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        self.add(VGroup(m, names).arrange(RIGHT, buff=0.2).to_corner(UL, buff=0.3))
        # title + hook
        lines = VGroup(*[pop(t, 150 if len(t) <= 6 else 112, c) for t, c in self.TITLE]).arrange(DOWN, buff=0.05)
        fitw(lines, 8.4)
        lines.move_to(UP * 3.15)
        if lines.get_top()[1] > 4.45:
            lines.shift(DOWN * (lines.get_top()[1] - 4.45))
        hook = fitw(pop(self.HOOK, 40, WHITE, 8, BOLD), 8.2).next_to(lines, DOWN, buff=0.25)
        self.add(lines, hook)
        # series tracker
        dots = VGroup(*[Circle(0.13 if i + 1 != self.NUM else 0.2, fill_color=GOLD if i + 1 <= self.NUM else "#3A4150", fill_opacity=1,
                               stroke_width=0) for i in range(TOTAL)]).arrange(RIGHT, buff=0.22)
        lab = Text(f"PART {self.NUM} OF {TOTAL}  ·  MICROSCOPY & CHARACTERIZATION", font="Inter", font_size=22, weight=HEAVY, color=GREY_A)
        band = VGroup(dots, fitw(lab, 8.2)).arrange(DOWN, buff=0.2)
        bg = Rectangle(width=9.2, height=band.height + 0.5, fill_color=BLACK, fill_opacity=0.6, stroke_width=0)
        tracker = VGroup(bg, band.move_to(bg)).to_edge(DOWN, buff=0)
        self.add(tracker)
        if os.environ.get("LI_SWIPE"):          # PDF carousel cover
            t = Text("Swipe", font="Inter", font_size=30, weight=HEAVY, color=BLACK)
            ar = Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=BLACK, stroke_width=8, max_tip_length_to_length_ratio=0.45)
            row = VGroup(t, ar).arrange(RIGHT, buff=0.15)
            bg2 = RoundedRectangle(width=row.width + 0.5, height=row.height + 0.3, corner_radius=0.25, fill_color=GOLD, fill_opacity=1, stroke_width=0)
            self.add(VGroup(bg2, row.move_to(bg2)).next_to(tracker, UP, buff=0.2).to_edge(RIGHT, buff=0.3))


# ------------------------------------------------------------------------------------------------------
class ThumbOptical(Thumb):
    NUM, TITLE, HOOK = 1, [("<span foreground='#FFFFFF'>LIGHT</span> MICROSCOPY", GOLD)], "How we see the grains in a metal"

    def visual(self):
        mg = micrograph(width=8.6, height=5.3, n=30, seed=9, pearlite_frac=0.3, spacing=0.06, center=V0 + UP * 0.05)
        idx = min((i for i in range(len(mg.centers)) if mg.is_pearlite[i]), key=lambda i: np.linalg.norm(mg.centers[i] - (V0 + RIGHT * 1.6)))
        lc = mg.centers[idx]
        lens_c = V0 + RIGHT * 1.6 + UP * 0.2
        r = 1.75
        lam = VGroup(*[Rectangle(width=4.2, height=0.12, fill_color="#3B3B3B" if k % 2 else "#D8D8D2", fill_opacity=1, stroke_width=0)
                       .move_to(lens_c + UP * (k - 15) * 0.12) for k in range(31)]).rotate(0.6, about_point=lens_c)
        disc = Circle(r).move_to(lens_c)
        inside = VGroup(*[Intersection(s, disc, fill_color=s.get_fill_color(), fill_opacity=1, stroke_width=0) for s in lam])
        ring = Circle(r, stroke_color=GOLD, stroke_width=14).move_to(lens_c)
        handle = Line(lens_c + DL * r * 0.72, lens_c + DL * (r * 0.72 + 1.3), stroke_color=GOLD, stroke_width=28)
        frame = Rectangle(width=8.6, height=5.3, stroke_color=WHITE, stroke_width=4).move_to(mg)
        return VGroup(mg, frame, handle, Circle(r, fill_color=BLACK, fill_opacity=1, stroke_width=0).move_to(lens_c), inside, ring)


class ThumbSEM(Thumb):
    NUM, TITLE, HOOK, ACCENT = 2, [("SEM", GOLD)], "Imaging with electrons, down to ~1 nm", BLUE_L

    def visual(self):
        P, _ = sem_column(cx=0.0)
        col = VGroup(P["gun"], P["anode"], P["cond"], P["scan"], P["obj"], P["beam"])
        col.scale(0.78).move_to(V0 + LEFT * 2.2 + UP * 0.55)
        tip = col[-1].get_bottom()
        sample = Rectangle(width=8.6, height=1.5, fill_color="#34495E", fill_opacity=1, stroke_width=0).move_to([0, tip[1] - 0.75, 0])
        img = micrograph(width=4.0, height=3.3, n=16, seed=12, center=V0 + RIGHT * 2.15 + UP * 0.75)
        for c in img[0]:
            c.set_fill("#8E9196")
        img[2].set_stroke(WHITE, 5)
        frame = Rectangle(width=4.0, height=3.3, stroke_color=BEAM, stroke_width=5).move_to(img)
        sig = VGroup(*[CurvedArrow(tip + RIGHT * 0.15, img.get_left() + DOWN * (0.6 - 0.6 * k) + LEFT * 0.1, angle=-0.6, color=SE_C, stroke_width=5)
                       for k in range(2)])
        halo = glow(GOLD, 0.9, tip, 0.8)
        return VGroup(sample, col, halo, Dot(tip, radius=0.1, color=WHITE), sig, img, frame)


class ThumbSEBSE(Thumb):
    NUM, TITLE, HOOK = 3, [("SE ", SE_C), ("vs BSE", BSE_C)], "Same spot. Two different images."

    def construct(self):
        self.TITLE = [("<span foreground='%s'>SE</span> vs <span foreground='%s'>BSE</span>" % (SE_C, BSE_C), WHITE)]
        super().construct()

    def visual(self):
        a = micrograph(width=8.6, height=5.3, n=18, seed=7, center=V0)
        for c in a[0]:
            c.set_fill("#8E9196")
        a[2].set_stroke(WHITE, 7)
        b = micrograph(width=8.6, height=5.3, n=18, seed=7, center=V0)
        for i, c in enumerate(b[0]):
            c.set_fill("#EDEDED" if i % 3 == 0 else "#4F5358")
        b[2].set_stroke("#3A3A3A", 1)
        cut = Polygon(V0 + np.array([0.6, 2.65, 0]), V0 + np.array([4.3, 2.65, 0]), V0 + np.array([4.3, -2.65, 0]), V0 + np.array([-0.6, -2.65, 0]))
        right = VGroup(*[Intersection(c, cut, fill_color=c.get_fill_color(), fill_opacity=1, stroke_width=0) for c in b[0]])
        line = Line(V0 + np.array([0.6, 2.65, 0]), V0 + np.array([-0.6, -2.65, 0]), stroke_color=GOLD, stroke_width=10)
        l1 = pop("SE", 70, SE_C).move_to(V0 + np.array([-2.9, -1.9, 0]))
        l2 = pop("BSE", 70, BSE_C).move_to(V0 + np.array([2.8, -1.9, 0]))
        frame = Rectangle(width=8.6, height=5.3, stroke_color=WHITE, stroke_width=4).move_to(V0)
        return VGroup(a, right, line, frame, l1, l2)


class ThumbEDS(Thumb):
    NUM, TITLE, HOOK, ACCENT = 4, [("EDS", GOLD)], "Which elements are in my sample?", XR_C

    def visual(self):
        ax = Axes(x_range=[4.8, 8.2, 1], y_range=[0, 1.1, 0.5], x_length=8.2, y_length=3.9, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 4, "include_ticks": False}).move_to(V0 + DOWN * 0.45)
        lines = [(5.41, 0.4), (5.95, 0.07), (6.40, 1.0), (7.06, 0.16), (7.48, 0.22)]
        spec = lambda E: 0.03 + sum(h * np.exp(-((E - e0) / 0.075) ** 2) for e0, h in lines)
        area = ax.get_area(ax.plot(spec, x_range=[4.85, 8.15, 0.01]), x_range=[4.85, 8.15], color=XR_C, opacity=0.35)
        curve = ax.plot(spec, x_range=[4.85, 8.15, 0.01], color=XR_C, stroke_width=7)
        tags = VGroup()
        for E, h, el, c in ((5.41, 0.4, "Cr", GREEN_L), (6.40, 1.0, "Fe", RED_L), (7.48, 0.22, "Ni", BLUE_L)):
            box = RoundedRectangle(width=1.25, height=1.0, corner_radius=0.12, fill_color=c, fill_opacity=0.9, stroke_color=WHITE, stroke_width=3)
            tags.add(VGroup(box, Text(el, font="Inter", font_size=46, weight=HEAVY).move_to(box)).next_to(ax.c2p(E, h), UP, buff=0.15))
        return VGroup(area, ax, curve, tags)


class ThumbEBSD(Thumb):
    NUM, TITLE, HOOK, ACCENT = 5, [("EBSD", GOLD)], "Which way is every crystal pointing?", TEAL

    def visual(self):
        mg = micrograph(width=8.6, height=5.3, n=40, seed=33, center=V0, boundary_width=2.5)
        for c, k in zip(mg[0], ipf_colors(40)):
            c.set_fill(k)
        mg[2].set_stroke(BLACK, 3)
        kd = kikuchi_disc(V0 + RIGHT * 1.9 + DOWN * 0.2, r=1.9)
        ring = Circle(1.9, stroke_color=WHITE, stroke_width=8).move_to(kd[0])
        return VGroup(mg, Circle(2.05, fill_color=BLACK, fill_opacity=0.7, stroke_width=0).move_to(kd[0]), kd, ring)


class ThumbTEM(Thumb):
    NUM, TITLE, HOOK, ACCENT = 6, [("TEM", GOLD)], "Electrons through the sample: seeing atoms", BLUE_L

    def visual(self):
        box = Rectangle(width=8.6, height=5.3, fill_color="#111111", fill_opacity=1, stroke_color=WHITE, stroke_width=4).move_to(V0)
        lat = VGroup()
        for x in np.arange(-4.0, 4.05, 0.5):
            for y in np.arange(-2.4, 2.45, 0.5):
                p = V0 + np.array([x, y, 0])
                lat.add(Dot(p, radius=0.2, color=WHITE, fill_opacity=0.15), Dot(p, radius=0.11, color=WHITE, fill_opacity=0.95))
        dc = V0 + RIGHT * 2.3 + DOWN * 0.5
        disc = Circle(1.75, fill_color=BLACK, fill_opacity=1, stroke_color=GOLD, stroke_width=8).move_to(dc)
        spots = VGroup(*[Dot(dc + np.array([i, j, 0]) * 0.42, radius=0.15 if (i, j) == (0, 0) else 0.08, color=WHITE)
                         for i in range(-4, 5) for j in range(-4, 5) if (i + j) % 2 == 0 and np.hypot(i, j) * 0.42 < 1.55])
        return VGroup(box, lat, disc, spots)


class ThumbXRD(Thumb):
    NUM, TITLE, HOOK, ACCENT = 7, [("XRD", GOLD)], "Fingerprinting crystal structures", XR_C

    def visual(self):
        py = [V0[1] + 0.9, V0[1] - 0.1, V0[1] - 1.1]
        atoms = VGroup(*[Dot([x, y, 0], radius=0.15, color="#9AA5B1") for y in py for x in np.arange(-4.0, 4.1, 0.8)])
        a = 35 * DEGREES
        din, dout = np.array([np.cos(a), -np.sin(a), 0]), np.array([np.cos(a), np.sin(a), 0])
        rays = VGroup()
        for y in py[:2]:
            hit = np.array([0, y, 0])
            rays.add(Line(hit - din * 3.6, hit, stroke_color=XR_C, stroke_width=9), Line(hit, hit + dout * 2.5, stroke_color=XR_C, stroke_width=9))
        base_y = V0[1] - 2.6
        peaks = VGroup(Line([-4.2, base_y, 0], [4.2, base_y, 0], stroke_color=GREY_B, stroke_width=5),
                       *[Line([x, base_y, 0], [x, base_y + h, 0], stroke_color=GOLD, stroke_width=12) for x, h in ((-3.4, 1.0), (-2.6, 0.45), (-1.1, 0.3), (0.2, 0.55))])
        f = pop("nλ = 2d sin θ", 44, GOLD, 8).move_to(V0 + DOWN * 2.2 + RIGHT * 2.45)
        return VGroup(atoms, rays, peaks, f)

"""LinkedIn series 'Microscopy & Characterization' (4:5, 1080x1350, no voice).

Text cards carry the explanation (LinkedIn autoplays muted); sound = effects over a very
soft room tone, no music. Each video: hook card -> numbered steps -> takeaway -> end card.

    cd manim/linkedin
    manim microscopy.py Optical      # also: SEM, SEvsBSE, EDS, EBSD, TEM, XRD
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
sys.path.insert(0, str(HERE.parent / "longform"))

from manim import *
from branding import logo_mark, GOLD, NAVY
from materials_draw import micrograph, ETCH_LIGHT
from imaging_techniques import random_walks, coil, lens_pair

SFX = HERE / "media" / "sfx"
BEAM = "#7FDBFF"
SE_C = "#58D68D"
BSE_C = "#F5B041"
XR_C = "#EC7063"
METAL = "#5D6D7E"
RED_L = "#E74C3C"
GREEN_L = "#2ECC71"
BLUE_L = "#5DADE2"
SERIES = "MICROSCOPY & CHARACTERIZATION"
TOTAL = 7


def T(txt, size=40, color=WHITE, weight=BOLD, **kw):
    return Text(txt, font="Inter", font_size=size, color=color, weight=weight, line_spacing=1.0, **kw)


def fitw(m, w=8.3):
    return m.scale_to_fit_width(w) if m.width > w else m


GOLDSTEIN = "Goldstein et al., Scanning Electron Microscopy and X-Ray Microanalysis, 4th ed., Springer (2018)"


class LinkedInScene(Scene):
    NUM = 1
    TITLE = ""
    SOURCES = []

    # ---- sound ------------------------------------------------------------------------------
    def sfx(self, name, gain=-8):
        p = SFX / f"sfx_{name}.wav"
        if p.exists():
            self.add_sound(str(p), gain=gain)

    # ---- frame --------------------------------------------------------------------------------
    def header(self):
        m = logo_mark(0.8)
        n = T("The Science Lantern · O. Dabou, PhD", 22, GOLD, HEAVY)
        t = T(f"{SERIES} · {self.NUM}/{TOTAL}", 19, GREY_B, BOLD)
        g = VGroup(m, VGroup(n, t).arrange(DOWN, aligned_edge=LEFT, buff=0.08)).arrange(RIGHT, buff=0.2).to_corner(UL, buff=0.28)
        return g

    def setup_series(self, n_steps):
        Text.set_default(font="Inter")
        self.n_steps = n_steps
        self.step_i = 0
        self.sfx("room", -30)
        self.hdr = self.header()
        bar_bg = Rectangle(width=8.4, height=0.07, fill_color="#2C3340", fill_opacity=1, stroke_width=0).move_to(DOWN * 5.3)
        self.bar = Rectangle(width=0.01, height=0.07, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(bar_bg.get_left(), aligned_edge=LEFT)
        self.bar_bg = bar_bg
        self.card_m = None
        self.deadline = 0.0

    def pace(self):
        """Wait only for whatever reading time of the current card is still left."""
        left = self.deadline - self.renderer.time
        if left > 0.05:
            self.wait(left)

    def progress(self):
        self.step_i += 1
        w = 8.4 * self.step_i / (self.n_steps + 1)
        return self.bar.animate.stretch_to_fit_width(w).align_to(self.bar_bg, LEFT)

    def read_time(self, text):
        return 1.3 + 0.33 * len(text.split())

    def card(self, text, color=WHITE, size=44, hold=False, extra=0.0, num=True):
        self.pace()
        lines = T(text, size, color, HEAVY)
        fitw(lines)
        tag = T(f"{self.step_i + 1}", 26, BLACK, HEAVY) if num else None
        if num:
            dot = Circle(0.28, fill_color=GOLD, fill_opacity=1, stroke_width=0)
            badge = VGroup(dot, tag.move_to(dot))
            g = VGroup(badge, lines).arrange(RIGHT, buff=0.3, aligned_edge=UP)
            if g.width > 8.4:
                g.scale_to_fit_width(8.4)
        else:
            g = lines
        g.move_to(UP * 3.85)
        anims = [FadeIn(g, shift=UP * 0.15), self.progress()]
        if self.card_m is not None:
            anims.append(FadeOut(self.card_m, shift=UP * 0.15))
        self.sfx("tick", -10)
        self.play(*anims, run_time=0.5)
        self.card_m = g
        self.deadline = self.renderer.time + self.read_time(text) + extra
        if hold:
            self.pace()
        return g

    def hook(self, question, visual=None):
        self.add(self.hdr, self.bar_bg, self.bar)
        q = T(question, 60, WHITE, HEAVY)
        fitw(q, 8.2)
        q.move_to(UP * 2.6 if visual is not None else ORIGIN)
        kicker = T(self.TITLE.upper(), 26, GOLD, HEAVY).next_to(q, UP, buff=0.4)
        self.sfx("whoosh", -6)
        self.play(FadeIn(kicker, shift=DOWN * 0.2), FadeIn(q, shift=UP * 0.2), run_time=0.7)
        if visual is not None:
            visual.move_to(DOWN * 1.6)
            self.play(FadeIn(visual, scale=0.9), run_time=0.7)
        self.wait(self.read_time(question) + 0.5)
        self.play(FadeOut(VGroup(q, kicker)), *([FadeOut(visual)] if visual is not None else []), run_time=0.4)

    def clear_vis(self, run_time=0.4):
        self.pace()
        keep = {self.hdr, self.bar, self.bar_bg, self.card_m}
        mobs = [m for m in self.mobjects if m not in keep]
        for m in mobs:
            m.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def takeaway(self, text):
        self.pace()
        self.clear_vis()
        if self.card_m is not None:
            self.play(FadeOut(self.card_m), run_time=0.3)
            self.card_m = None
        box = RoundedRectangle(width=8.2, height=3.6, corner_radius=0.3, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=4)
        head = T("TAKEAWAY", 28, GOLD, HEAVY)
        body = fitw(T(text, 42, WHITE, HEAVY), 7.6)
        g = VGroup(head, body).arrange(DOWN, buff=0.35)
        VGroup(box, g).move_to(UP * 0.4)
        g.move_to(box)
        self.sfx("ding", -8)
        self.play(FadeIn(box, scale=0.9), FadeIn(g), self.progress(), run_time=0.6)
        self.wait(self.read_time(text) + 0.8)

    def end_card(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        m = logo_mark(2.4)
        n1 = MarkupText('<span letter_spacing="2000">THE SCIENCE LANTERN</span>', font="Inter", weight=HEAVY, font_size=34, color=WHITE)
        n2 = MarkupText('<span letter_spacing="4000">O. DABOU, PhD</span>', font="Inter", weight=BOLD, font_size=26, color=GOLD)
        nxt = T(f"{SERIES.title()} · part {self.NUM} of {TOTAL}", 24, GREY_B, NORMAL)
        follow = T("Follow for more materials science", 32, WHITE, BOLD)
        g = VGroup(m, n1, n2, nxt, follow).arrange(DOWN, buff=0.35).move_to(UP * 1.3)
        fitw(nxt, 8.2)
        src_h = T("SOURCES", 20, GOLD, HEAVY)
        src = VGroup(*[fitw(T("• " + s_, 19, GREY_B, NORMAL), 8.2) for s_ in self.SOURCES]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        srcg = VGroup(src_h, src).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(g, DOWN, buff=0.7)
        srcg.set_x(0)
        g.add(srcg)
        self.sfx("sparkle", -10)
        self.play(FadeIn(m, scale=0.7), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in g[1:]], lag_ratio=0.25), run_time=1.2)
        self.wait(5.0)


# ---- shared drawings -----------------------------------------------------------------------------
def surface_rays(center, width=6.0):
    xs = np.linspace(-width / 2, width / 2, 300)
    grooves = [-1.5, 0.1, 1.6]
    h = lambda x: -sum(0.35 * np.exp(-((x - g) / 0.1) ** 2) for g in grooves)
    c = np.array(center, float)
    solid = Polygon(*[c + [x, h(x), 0] for x in xs], c + [width / 2, -1.4, 0], c + [-width / 2, -1.4, 0],
                    fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    good, bad = VGroup(), VGroup()
    for x in np.linspace(-width / 2 + 0.3, width / 2 - 0.3, 13):
        hit = c + [x, h(x), 0]
        near = min(abs(x - g) for g in grooves)
        down = Arrow(hit + UP * 2.6, hit, buff=0, color="#F7DC6F", stroke_width=3, max_tip_length_to_length_ratio=0.06)
        if near < 0.16:
            sgn = 1 if any(0 < x - g < 0.16 for g in grooves) else -1
            bad.add(VGroup(down, Arrow(hit, hit + np.array([sgn * 1.1, 0.9, 0]), buff=0, color=RED_L, stroke_width=3, max_tip_length_to_length_ratio=0.15)))
        else:
            good.add(VGroup(down, Arrow(hit, hit + UP * 1.9, buff=0, color=GOLD, stroke_width=3, max_tip_length_to_length_ratio=0.1)))
    return solid, good, bad


def sem_column(cx=0.0, top=2.6, scale=1.0):
    g = VGroup()
    gun = Polygon([cx - 0.5, top, 0], [cx + 0.5, top, 0], [cx + 0.35, top - 0.6, 0], [cx - 0.35, top - 0.6, 0], fill_color=METAL, fill_opacity=1, stroke_width=0)
    anode = VGroup(Line([cx - 0.9, top - 1.0, 0], [cx - 0.1, top - 1.0, 0]), Line([cx + 0.1, top - 1.0, 0], [cx + 0.9, top - 1.0, 0])).set_stroke(GREY_A, 8)
    cond = lens_pair(0.25, top - 1.8, x=cx)
    scanc = VGroup(*[Rectangle(width=0.3, height=0.45, fill_color="#8E44AD", fill_opacity=0.9, stroke_width=0).move_to([cx + s * 0.35, top - 2.65, 0]) for s in (-1, 1)])
    obj = lens_pair(0.2, top - 3.5, w=1.2, h=0.7, x=cx)
    sample = Rectangle(width=2.2, height=0.25, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to([cx, top - 5.1, 0])
    beam = Polygon([cx - 0.09, top - 0.55, 0], [cx + 0.09, top - 0.55, 0], [cx + 0.16, top - 1.8, 0], [cx + 0.05, top - 2.4, 0],
                   [cx + 0.2, top - 3.5, 0], [cx, top - 4.98, 0], [cx - 0.2, top - 3.5, 0], [cx - 0.05, top - 2.4, 0], [cx - 0.16, top - 1.8, 0],
                   fill_color=BEAM, fill_opacity=0.35, stroke_color=BEAM, stroke_width=1.5)
    g.add(gun, anode, cond, scanc, obj, sample, beam)
    g.parts = dict(gun=gun, anode=anode, cond=cond, scan=scanc, obj=obj, sample=sample, beam=beam)
    return g


def pixel_image(width=5.2, height=3.4, cols=40, rows=26, seed=12, center=ORIGIN):
    img = micrograph(width=width, height=height, n=22, seed=seed, center=center)
    from shapely.geometry import Point as SP
    pw, ph = width / cols, height / rows
    off = img[3].get_center()
    pix = VGroup()
    for r in range(rows):
        for c in range(cols):
            x, y = -width / 2 + (c + 0.5) * pw, height / 2 - (r + 0.5) * ph
            pt = SP(x, y)
            k = next((i for i, p in enumerate(img.polys) if p.contains(pt)), 0)
            col = ManimColor(img[0][k].get_fill_color())
            if img.polys[k].exterior.distance(pt) < 0.06:
                col = ManimColor("#2B2B2B")
            pix.add(Square(pw, stroke_width=0, fill_color=col, fill_opacity=0).move_to(off + np.array([x, y, 0])))
    return img, pix


def kikuchi_disc(center, r=2.0, seed=13):
    from shapely.geometry import Point as SP, LineString as SL, Polygon as SPg
    from materials_draw import _shapely_to_vmob
    rng = np.random.default_rng(seed)
    c = np.array(center, float)
    disc = Circle(r, fill_color="#0B3D2E", fill_opacity=1, stroke_color="#1ABC9C", stroke_width=4).move_to(c)
    circle_s = SP(c[0], c[1]).buffer(r * 0.98, resolution=64)
    fill, edges = VGroup(), VGroup()
    for za in (c + [0.4, 0.5, 0], c + [-0.9, -0.6, 0], c + [1.0, -1.0, 0]):
        for ang in rng.uniform(0, PI, 3):
            d = np.array([np.cos(ang), np.sin(ang), 0]) * 5
            nrm = np.array([-np.sin(ang), np.cos(ang), 0]) * 0.13
            quad = SPg([(za - d - nrm)[:2], (za + d - nrm)[:2], (za + d + nrm)[:2], (za - d + nrm)[:2]]).intersection(circle_s)
            fill.add(_shapely_to_vmob(quad, fill_color="#76D7C4", fill_opacity=0.22, stroke_width=0))
            for s in (-1, 1):
                seg = SL([(za - d + s * nrm)[:2], (za + d + s * nrm)[:2]]).intersection(circle_s)
                if seg.geom_type == "LineString" and seg.length > 0.05:
                    (x1, y1), (x2, y2) = seg.coords[0], seg.coords[-1]
                    edges.add(Line([x1, y1, 0], [x2, y2, 0], stroke_color="#A3E4D7", stroke_width=2.5))
    return VGroup(disc, fill, edges)


def ipf_triangle(center, size=1.0):
    c = np.array(center, float)
    A, B, C = c + np.array([-1.1, -0.9, 0]) * size, c + np.array([1.1, -0.9, 0]) * size, c + np.array([1.0, 1.0, 0]) * size
    tri = VGroup()
    n = 10
    for i in range(n):
        for j in range(n - i):
            for flip in (0, 1):
                if flip and j == n - i - 1:
                    continue
                bs = [(i, j), (i + 1, j), (i, j + 1)] if not flip else [(i + 1, j), (i + 1, j + 1), (i, j + 1)]
                pts = [(u * B + v * C + (n - u - v) * A) / n for u, v in bs]
                cu, cv = np.mean([b[0] for b in bs]) / n, np.mean([b[1] for b in bs]) / n
                rgb = np.array([1 - cu - cv, cu, cv]); rgb = rgb / rgb.max()
                tri.add(Polygon(*pts, stroke_width=0.5, stroke_color=rgb_to_color(rgb), fill_color=rgb_to_color(rgb), fill_opacity=1))
    lbl = VGroup(T("001", 18, WHITE).next_to(A, DL, buff=0.05), T("101", 18, WHITE).next_to(B, DR, buff=0.05), T("111", 18, WHITE).next_to(C, UR, buff=0.05))
    return VGroup(tri, lbl)


# ==================================================================================================== 1. Optical
class Optical(LinkedInScene):
    NUM, TITLE = 1, "The light microscope"
    SOURCES = ['ASM Handbook Vol. 9: Metallography and Microstructures, ASM International (2004)', 'G.F. Vander Voort, Metallography: Principles and Practice, ASM (1999)', 'D.B. Murphy & M.W. Davidson, Fundamentals of Light Microscopy, Wiley (2012)']

    def construct(self):
        self.setup_series(7)
        puck = VGroup(Circle(1.4, fill_color="#B3B6B7", fill_opacity=1, stroke_color=GREY_A, stroke_width=6),
                      Ellipse(width=1.2, height=0.5, fill_color=WHITE, fill_opacity=0.35, stroke_width=0).shift(UL * 0.5))
        self.hook("How do we see the grains\ninside a metal?", puck)

        self.card("Cut, polish to a mirror,\nthen etch with a mild acid")
        mg = micrograph(width=5.0, height=5.0, n=22, seed=4, center=DOWN * 1.2)
        disc = Circle(2.5).move_to(DOWN * 1.2)
        puck2 = puck.copy().scale(2.5 / 1.4).move_to(DOWN * 1.2)
        self.play(FadeIn(puck2), run_time=0.5)
        self.sfx("sparkle", -14)
        self.play(puck2[1].animate.set_opacity(0.8), run_time=0.6)
        mgc = VGroup(*[Intersection(cell, disc, fill_color=cell.get_fill_color(), fill_opacity=1, stroke_width=0) for cell in mg[0]],
                     *[Intersection(b, disc, stroke_color="#2B2B2B", stroke_width=2, fill_opacity=0) for b in mg[2]])
        self.play(FadeIn(mgc), run_time=1.2)
        self.wait(1.0)
        self.clear_vis()

        self.card("Shine light straight down,\nlook at what reflects back")
        solid, good, bad = surface_rays(DOWN * 1.8, width=7.8)
        self.play(FadeIn(solid), run_time=0.5)
        self.play(LaggedStart(*[GrowArrow(r[0]) for r in [*good, *bad]], lag_ratio=0.05), run_time=1.2)
        self.wait(1.0)

        self.card("Flat grains reflect light back:\nthey look BRIGHT", GOLD)
        self.play(LaggedStart(*[GrowArrow(r[1]) for r in good], lag_ratio=0.06), run_time=1.0)
        self.wait(0.5)
        self.card("Etched grain boundaries scatter it:\nthey look DARK", RED_L)
        self.play(LaggedStart(*[GrowArrow(r[1]) for r in bad], lag_ratio=0.1), run_time=0.8)
        self.wait(0.6)
        self.clear_vis()

        self.card("The result: a map of the grains")
        big = micrograph(width=7.6, height=6.0, n=40, seed=9, pearlite_frac=0.25, spacing=0.06, center=DOWN * 1.2)
        bar = VGroup(Line(ORIGIN, RIGHT * 1.6, stroke_width=6), T("50 µm", 22, WHITE).shift(UP * 0.25 + RIGHT * 0.8))
        bar.move_to(big.get_corner(DR) + UL * 0.45)
        self.sfx("shutter", -6)
        self.play(FadeIn(big), FadeIn(bar), run_time=0.8)
        self.wait(1.0)
        self.clear_vis()

        self.card("The limit: about 0.2 µm.\nSmaller details blur together.")
        sep = ValueTracker(2.6)
        ax = Axes(x_range=[-4, 4, 1], y_range=[0, 1.3, 0.5], x_length=7.6, y_length=3.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to(DOWN * 1.2)
        curve = always_redraw(lambda: ax.plot(lambda x: np.exp(-((x - sep.get_value() / 2) / 0.75) ** 2) + np.exp(-((x + sep.get_value() / 2) / 0.75) ** 2),
                                              x_range=[-4, 4, 0.02], color=GOLD, stroke_width=6))
        st = always_redraw(lambda: T("two points: resolved" if sep.get_value() > 1.3 else "two points: one blur", 28,
                                     GREEN_L if sep.get_value() > 1.3 else RED_L, HEAVY).next_to(ax, DOWN, buff=0.3))
        self.play(Create(ax), FadeIn(curve), FadeIn(st), run_time=0.6)
        self.play(sep.animate.set_value(0.6), run_time=2.5)
        self.wait(0.6)
        curve.clear_updaters(); st.clear_updaters()

        self.takeaway("Optical microscopy:\ngrain size, phases, inclusions.\nFast, cheap, essential.")
        self.end_card()


# ==================================================================================================== 2. SEM
class SEM(LinkedInScene):
    NUM, TITLE = 2, "The scanning electron microscope"
    SOURCES = [GOLDSTEIN, 'L. Reimer, Scanning Electron Microscopy, 2nd ed., Springer (1998)']

    def construct(self):
        self.setup_series(7)
        dots = VGroup(*[Dot(radius=0.07, color=BEAM).shift(RIGHT * x) for x in np.linspace(-1.5, 1.5, 7)])
        self.hook("What if we used electrons\ninstead of light?", dots)

        col = sem_column(cx=-1.6, top=2.6)
        P = col.parts
        lab_x = 0.6

        def tag(txt, y, color=WHITE):
            return T(txt, 24, color, BOLD).move_to([lab_x, y, 0], aligned_edge=LEFT)

        self.card("An electron gun fires electrons,\naccelerated by 1–30 kV", hold=False)
        self.play(FadeIn(P["gun"]), FadeIn(P["anode"]), FadeIn(tag("electron gun", 2.3)), FadeIn(tag("1–30 kV", 1.6, GOLD)), run_time=0.8)
        ph = ValueTracker(0)
        path = [np.array([-1.6, 2.05, 0]), np.array([-1.6, -2.38, 0])]
        e_dots = always_redraw(lambda: VGroup(*[Dot(path[0] + ((ph.get_value() + k / 7) % 1) * (path[1] - path[0]), radius=0.05, color=WHITE) for k in range(7)]))
        self.add(e_dots)
        self.sfx("zap", -14)
        self.play(FadeIn(P["beam"]), ph.animate.increment_value(1.5), run_time=2.4, rate_func=linear)

        self.card("Magnetic lenses focus them\ninto a spot only nanometers wide", hold=False)
        self.play(FadeIn(P["cond"]), FadeIn(P["obj"]), FadeIn(tag("magnetic lenses", 0.8)), ph.animate.increment_value(1.5), run_time=2.0, rate_func=linear)
        self.play(ph.animate.increment_value(1.5), run_time=2.2, rate_func=linear)

        self.card("Scan coils sweep the spot\nacross the sample, line by line", hold=False)
        self.play(FadeIn(P["scan"]), FadeIn(P["sample"]), FadeIn(tag("scan coils", -0.05)), FadeIn(tag("sample", -2.5)), ph.animate.increment_value(1.0), run_time=1.0, rate_func=linear)
        prog = ValueTracker(0)
        spot = always_redraw(lambda: VGroup(Dot([-2.5 + 1.8 * ((prog.get_value() * 12) % 1), -2.38, 0], radius=0.07, color=WHITE),
                                            Line([-1.6, -0.9, 0], [-2.5 + 1.8 * ((prog.get_value() * 12) % 1), -2.38, 0], stroke_color=BEAM, stroke_width=3)))
        self.remove(e_dots)
        self.add(spot)
        self.sfx("scan", -8)
        self.play(prog.animate.set_value(0.25), FadeOut(P["beam"]), run_time=2.5, rate_func=linear)
        self.wait(0.8)

        self.card("Each point's signal becomes one pixel:\nthe image builds up", hold=False)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (self.hdr, self.bar, self.bar_bg, self.card_m, spot)], run_time=0.4)
        col_s = sem_column(cx=-2.6, top=2.6).scale(0.75, about_point=[-2.6, 2.6, 0])
        self.add(col_s)
        img, pix = pixel_image(width=4.4, height=3.0, cols=36, rows=24, center=RIGHT * 1.9 + DOWN * 0.6)
        frame = Rectangle(width=4.6, height=3.2, stroke_color=GREY_B, stroke_width=3).move_to(img)
        self.add(frame, pix)
        spot.clear_updaters(); self.remove(spot)

        def reveal(m, a):
            n = int(a * len(pix))
            for i, px in enumerate(pix):
                px.set_fill(opacity=1 if i < n else 0)

        self.sfx("scan", -8)
        self.play(UpdateFromAlphaFunc(pix, reveal), run_time=4.0, rate_func=linear)
        self.play(FadeIn(img), run_time=0.6)
        self.remove(pix)
        self.wait(0.8)

        self.card("It all happens in vacuum,\nso electrons don't collide with air", hold=True)
        self.clear_vis()
        self.card("Resolution down to ~1 nm,\nwith a huge depth of field", hold=False)
        big = T("~1 nm", 140, GOLD, HEAVY).move_to(DOWN * 1.0)
        self.sfx("ding", -10)
        self.play(FadeIn(big, scale=1.4), run_time=0.7)
        self.wait(2.5)
        self.takeaway("SEM: the workhorse\nof materials microscopy")
        self.end_card()


# ==================================================================================================== 3. SE vs BSE
class SEvsBSE(LinkedInScene):
    NUM, TITLE = 3, "SE vs BSE imaging"
    SOURCES = [GOLDSTEIN, 'H. Reuter, backscatter coefficient fit, Proc. 6th ICXOM (1972)', 'L. Reimer, Scanning Electron Microscopy, 2nd ed., Springer (1998)']

    def construct(self):
        self.setup_series(6)
        a = micrograph(width=3.4, height=3.4, n=14, seed=7, center=LEFT * 1.9)
        b = micrograph(width=3.4, height=3.4, n=14, seed=7, center=RIGHT * 1.9)
        for i, cell in enumerate(b[0]):
            cell.set_fill("#E8E8E8" if i % 3 == 0 else "#5D6166")
        self.hook("Same spot.\nTwo different images.", VGroup(a, b))

        sy = 0.4
        self.card("Inside the sample, electrons scatter\nin an 'interaction volume'", hold=False)
        mat = Rectangle(width=8.6, height=4.6, fill_color="#34495E", fill_opacity=1, stroke_width=0).move_to([0, sy - 2.3, 0])
        surf = Line([-4.3, sy, 0], [4.3, sy, 0], stroke_color=WHITE, stroke_width=4)
        inbeam = Polygon([-0.25, 2.8, 0], [0.25, 2.8, 0], [0.02, sy, 0], [-0.02, sy, 0], fill_color=BEAM, fill_opacity=0.5, stroke_width=0)
        walks = random_walks(60, [0, sy, 0], sy, scale=1.35, seed=7)
        traj = VGroup(*[VMobject(stroke_color=BSE_C if esc else BEAM, stroke_width=2, stroke_opacity=0.85).set_points_as_corners(pts) for pts, esc in walks])
        self.play(FadeIn(mat), Create(surf), FadeIn(inbeam), run_time=0.6)
        self.play(LaggedStart(*[Create(t) for t in traj], lag_ratio=0.03), run_time=3.0)
        self.wait(1.0)

        self.card("Secondary electrons (SE) escape\nonly from the top few nm", SE_C, hold=False)
        band = Rectangle(width=3.4, height=0.12, fill_color=SE_C, fill_opacity=0.95, stroke_width=0).move_to([0, sy - 0.06, 0])
        arcs = VGroup(*[CurvedArrow([x, sy, 0], [x * 2.4, sy + 1.2, 0], color=SE_C, stroke_width=5) for x in (-0.4, 0.4)])
        self.sfx("tick", -8)
        self.play(FadeIn(band), *[Create(a_) for a_ in arcs], run_time=0.8)
        self.wait(2.5)
        self.clear_vis()

        self.card("So SE images show the SURFACE:\nslopes and edges glow", SE_C, hold=False)
        xs = np.linspace(-4.0, 4.0, 400)
        prof = lambda x: 0.9 * np.exp(-(x / 0.9) ** 2) + 0.5 * (np.tanh((x - 2.4) * 6) + 1) / 2
        slope = lambda x: (prof(x + 1e-3) - prof(x - 1e-3)) / 2e-3
        sig = lambda x: 1 / np.cos(np.arctan(slope(x))) + 0.9 * np.exp(-((x - 2.4) / 0.12) ** 2)
        py = -2.6
        pf = Polygon(*[np.array([x, py + prof(x), 0]) for x in xs[::5]], [4, py - 1.0, 0], [-4, py - 1.0, 0], fill_color="#34495E", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
        ax = Axes(x_range=[-4, 4, 1], y_range=[0, 3.2, 1], x_length=8, y_length=2.2, tips=False, axis_config={"color": GREY_C, "include_ticks": False}).move_to(UP * 0.7)
        xp = ValueTracker(-3.95)
        trace = always_redraw(lambda: ax.plot(sig, x_range=[-3.95, max(-3.9, xp.get_value()), 0.02], color=SE_C, stroke_width=5))
        probe = always_redraw(lambda: Line([xp.get_value(), -0.6, 0], [xp.get_value(), py + prof(xp.get_value()), 0], stroke_color=BEAM, stroke_width=4))
        self.play(FadeIn(pf), Create(ax), run_time=0.6)
        self.add(trace, probe)
        self.sfx("scan", -8)
        self.play(xp.animate.set_value(3.95), run_time=3.2, rate_func=linear)
        self.wait(1.0)
        trace.clear_updaters(); probe.clear_updaters()
        self.clear_vis()

        self.card("Backscattered electrons (BSE):\nbeam electrons bouncing back", BSE_C, hold=False)
        eta = lambda Z: -0.0254 + 0.016 * Z - 1.86e-4 * Z ** 2 + 8.3e-7 * Z ** 3
        axz = Axes(x_range=[0, 85, 20], y_range=[0, 0.6, 0.2], x_length=7.2, y_length=4.0, tips=False,
                   axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": [20, 40, 60, 80]},
                   y_axis_config={"numbers_to_include": [0.2, 0.4]}).move_to(DOWN * 1.2)
        curve = axz.plot(eta, x_range=[3, 82], color=BSE_C, stroke_width=6)
        pts = VGroup(*[VGroup(Dot(axz.c2p(Z, eta(Z)), color=WHITE), T(s, 22, WHITE).next_to(axz.c2p(Z, eta(Z)), UL, buff=0.05)) for Z, s in ((6, "C"), (13, "Al"), (26, "Fe"), (79, "Au"))])
        xl = T("atomic number Z", 22, GREY_B, NORMAL).next_to(axz, DOWN, buff=0.15)
        yl = T("fraction backscattered", 22, GREY_B, NORMAL).rotate(PI / 2).next_to(axz, LEFT, buff=0.15)
        self.play(Create(axz), FadeIn(xl), FadeIn(yl), run_time=0.6)
        self.play(Create(curve), FadeIn(pts), run_time=1.5)
        self.wait(1.0)
        self.card("Heavier atoms bounce back more:\nbright = heavy, dark = light", BSE_C)
        self.clear_vis()

        self.card("SE shows shape.\nBSE shows composition.", hold=False)
        se = micrograph(width=3.8, height=4.2, n=14, seed=7, center=LEFT * 2.05 + DOWN * 1.1)
        se[2].set_stroke(WHITE, 6)
        for c in se[0]:
            c.set_fill("#8E9196")
        bse = micrograph(width=3.8, height=4.2, n=14, seed=7, center=RIGHT * 2.05 + DOWN * 1.1)
        for i, c in enumerate(bse[0]):
            c.set_fill("#E8E8E8" if i % 3 == 0 else "#5D6166")
        bse[2].set_stroke("#3A3A3A", 1)
        ls = VGroup(T("SE: topography", 28, SE_C, HEAVY).next_to(se, UP, buff=0.2), T("BSE: Z contrast", 28, BSE_C, HEAVY).next_to(bse, UP, buff=0.2))
        self.sfx("shutter", -6)
        self.play(FadeIn(se), FadeIn(bse), FadeIn(ls), run_time=0.8)
        self.wait(3.0)
        self.takeaway("Use SE for surfaces and fractures,\nBSE for phases and composition")
        self.end_card()


# ==================================================================================================== 4. EDS
class EDS(LinkedInScene):
    NUM, TITLE = 4, "EDS: chemical analysis"
    SOURCES = [GOLDSTEIN, 'X-ray energies: NIST X-ray Transition Energies Database (SRD 128)']

    def construct(self):
        self.setup_series(6)
        sym = VGroup(*[VGroup(RoundedRectangle(width=1.4, height=1.4, corner_radius=0.15, fill_color=c, fill_opacity=0.25, stroke_color=c, stroke_width=4),
                              T(s, 44, WHITE, HEAVY)) for s, c in (("Fe", RED_L), ("Cr", GREEN_L), ("Ni", BLUE_L))]).arrange(RIGHT, buff=0.4)
        for s in sym:
            s[1].move_to(s[0])
        self.hook("Which elements\nare in my sample?", sym)

        ac = DOWN * 1.0
        shells = VGroup(*[Circle(r, stroke_color=GREY_B, stroke_width=2).move_to(ac) for r in (0.9, 1.7, 2.5)])
        sl = VGroup(*[T(s, 24, GREY_B).move_to(ac + RIGHT * r + UP * 0.25) for s, r in (("K", 0.9), ("L", 1.7), ("M", 2.5))])
        nuc = Circle(0.28, fill_color=RED_L, fill_opacity=1, stroke_width=0).move_to(ac)
        eK = Dot(ac + LEFT * 0.9, radius=0.1, color=BEAM)
        eK2 = Dot(ac + RIGHT * 0.9, radius=0.1, color=BEAM)
        eL = VGroup(*[Dot(ac + 1.7 * np.array([np.cos(a), np.sin(a), 0]), radius=0.1, color=BEAM) for a in np.linspace(0.3, TAU + 0.3, 8)[:-1]])
        inc = Dot(ac + LEFT * 4.2 + UP * 0.2, radius=0.11, color=WHITE)
        self.card("The beam knocks an electron\nout of an inner shell", hold=False)
        self.play(FadeIn(shells), FadeIn(sl), FadeIn(nuc), FadeIn(eK), FadeIn(eK2), FadeIn(eL), FadeIn(inc), run_time=0.7)
        self.play(inc.animate.move_to(eK.get_center()), run_time=0.8, rate_func=rush_into)
        hole = Circle(0.13, stroke_color=RED_L, stroke_width=3).move_to(eK.get_center())
        self.sfx("tick", -6)
        self.play(eK.animate.move_to(ac + LEFT * 3.8 + DOWN * 2.2).set_opacity(0.4), inc.animate.move_to(ac + LEFT * 1.2 + DOWN * 2.8), FadeIn(hole), run_time=0.8)
        self.wait(1.8)

        self.card("An outer electron drops into the hole\nand releases an X-ray", XR_C, hold=False)
        drop = eL[3]
        self.play(drop.animate.move_to(hole.get_center()), FadeOut(hole), run_time=0.8)
        wave = ParametricFunction(lambda u: ac + np.array([1.0 + u, 0.25 * np.sin(u * 9), 0]), t_range=[0, 3.0], color=XR_C, stroke_width=5).rotate(0.35, about_point=ac + RIGHT)
        self.sfx("zap", -6)
        self.play(Create(wave), run_time=0.8)
        self.wait(2.2)

        self.card("Its energy is a fingerprint\nof the element", hold=False)
        f = VGroup(MathTex(r"E_{X\text{-ray}} = E_K - E_L", font_size=84, color=XR_C),
                   T("(difference of the shell binding energies)", 26, GREY_B, NORMAL)).arrange(DOWN, buff=0.35).move_to(DOWN * 1.0)
        self.play(FadeOut(VGroup(shells, sl, nuc, eK, eK2, eL, inc, wave)), Write(f), run_time=1.0)
        self.wait(2.2)
        self.clear_vis()

        self.card("The detector sorts X-rays by energy:\na spectrum", hold=False)
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 1.15, 0.5], x_length=8.0, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": [0, 2, 4, 6, 8, 10]},
                  y_axis_config={"include_ticks": False}).move_to(DOWN * 1.1)
        lines = [(0.573, 0.12), (0.705, 0.28), (0.851, 0.06), (5.41, 0.36), (5.95, 0.06), (6.40, 1.0), (7.06, 0.15), (7.48, 0.13), (8.26, 0.03)]
        spec = lambda E: 0.04 * np.exp(-E / 4) * (E > 0.3) + sum(h * np.exp(-((E - e0) / (0.045 + 0.012 * e0)) ** 2) for e0, h in lines)
        Ep = ValueTracker(0.2)
        sm = always_redraw(lambda: ax.plot(spec, x_range=[0.2, max(0.25, Ep.get_value()), 0.01], color=XR_C, stroke_width=4))
        xl = T("X-ray energy (keV)", 22, GREY_B, NORMAL).next_to(ax, DOWN, buff=0.15)
        self.play(Create(ax), FadeIn(xl), run_time=0.6)
        self.add(sm)
        self.sfx("scan", -10)
        self.play(Ep.animate.set_value(9.8), run_time=2.6, rate_func=linear)
        sm.clear_updaters()
        pk = VGroup(T("Fe", 30, WHITE, HEAVY).next_to(ax.c2p(6.4, 1.0), UP, buff=0.08), T("Cr", 30, WHITE, HEAVY).next_to(ax.c2p(5.41, 0.36), UP, buff=0.08).shift(LEFT * 0.25),
                    T("Ni", 30, WHITE, HEAVY).next_to(ax.c2p(7.48, 0.13), UP, buff=0.08).shift(RIGHT * 0.2))
        self.sfx("ding", -12)
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in pk], lag_ratio=0.3), run_time=1.0)
        self.wait(1.4)
        self.clear_vis()

        self.card("Scan the beam to map\nwhere each element sits", hold=False)
        maps = VGroup()
        for i, (el, col) in enumerate((("Fe", RED_L), ("Cr", GREEN_L), ("Ni", BLUE_L))):
            base = micrograph(width=2.5, height=2.5, n=12, seed=60, boundary_width=1)
            rngm = np.random.default_rng(70 + i)
            for cell in base[0]:
                cell.set_fill(interpolate_color(ManimColor("#000"), ManimColor(col), {0: 0.75, 1: 0.45, 2: 0.25}[i] + rngm.uniform(-0.07, 0.07)), opacity=1)
            base[2].set_stroke(col, width=2.5 if el == "Cr" else 0.8, opacity=0.9 if el == "Cr" else 0.3)
            maps.add(VGroup(base, T(el, 30, col, HEAVY).next_to(base, UP, buff=0.1)))
        maps.arrange(RIGHT, buff=0.3).move_to(DOWN * 1.0)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in maps], lag_ratio=0.3), run_time=1.2)
        self.wait(2.0)
        self.takeaway("EDS: fast element ID & maps.\nLimits: ~0.1 wt% at best,\n~1 µm resolution, light elements hard.")
        self.end_card()


# ==================================================================================================== 5. EBSD
class EBSD(LinkedInScene):
    NUM, TITLE = 5, "EBSD: crystal orientation"
    SOURCES = ['A.J. Schwartz et al. (eds.), Electron Backscatter Diffraction in Materials Science, Springer (2009)', GOLDSTEIN]

    def construct(self):
        self.setup_series(5)
        mg = micrograph(width=6.0, height=4.0, n=24, seed=33)
        rng = np.random.default_rng(5)
        for cell in mg[0]:
            u, v = rng.dirichlet([1.2, 1.2, 1.2])[:2]
            rgb = np.array([1 - u - v, u, v]); rgb = rgb / rgb.max()
            cell.set_fill(rgb_to_color(rgb))
        self.hook("Every grain is a crystal\nwith its own orientation", mg)

        pivot = LEFT * 1.6 + DOWN * 1.4
        self.card("Tilt the sample to 70°", hold=False)
        tilted = Rectangle(width=3.0, height=0.22, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(pivot).rotate(-70 * DEGREES)
        beam = Line(pivot + UP * 3.6, pivot, stroke_color=BEAM, stroke_width=6)
        screen = Line(pivot + RIGHT * 2.6 + UP * 1.6, pivot + RIGHT * 2.6 + DOWN * 1.0, stroke_color="#1ABC9C", stroke_width=10)
        cone = Polygon(pivot, pivot + RIGHT * 2.6 + UP * 1.4, pivot + RIGHT * 2.6 + DOWN * 0.8, fill_color=BSE_C, fill_opacity=0.25, stroke_width=0)
        lab = VGroup(T("electron beam", 24, BEAM, BOLD).next_to(beam, LEFT, buff=0.15).shift(UP * 1.0),
                     T("sample, 70°", 24, GREY_A, BOLD).next_to(tilted, LEFT, buff=0.15),
                     T("detector screen", 24, "#1ABC9C", BOLD).next_to(screen, RIGHT, buff=0.15))
        geo = VGroup(tilted, beam, screen, cone)
        geo.scale(1.35).move_to(DOWN * 1.0)
        lab[0].next_to(beam.get_top(), RIGHT, buff=0.2).shift(DOWN * 0.4)
        lab[1].next_to(tilted, DOWN, buff=0.2)
        lab[2].next_to(screen, DOWN, buff=0.2)
        geo.add(lab)
        self.play(FadeIn(tilted), Create(beam), FadeIn(lab[:2]), run_time=0.8)
        self.wait(1.6)
        self.card("Backscattered electrons diffract\ninto a 'Kikuchi pattern'", hold=False)
        self.play(Create(screen), FadeIn(cone), FadeIn(lab[2]), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(geo), run_time=0.4)
        kd2 = kikuchi_disc(DOWN * 1.0, r=2.4)
        self.sfx("shutter", -6)
        self.play(FadeIn(kd2[0]), FadeIn(kd2[1]), LaggedStart(*[Create(e) for e in kd2[2]], lag_ratio=0.04), run_time=1.6)
        self.wait(1.2)

        self.card("Software indexes the bands:\nthe crystal's orientation at that spot", hold=False)
        from materials_draw import unit_cell
        uc = unit_cell(0, phi=0.9, tilt=0.5, size=1.6, center=DOWN * 1.0, atom_r=0.16)
        self.play(kd2.animate.set_opacity(0.35), FadeIn(uc, scale=0.6), run_time=0.8)
        self.sfx("beep", -10)
        self.wait(2.4)
        self.clear_vis()

        self.card("Scan the surface:\nan orientation map", hold=False)
        ipf = micrograph(width=5.6, height=4.6, n=36, seed=33, center=LEFT * 1.1 + DOWN * 1.1, boundary_width=1.5)
        self.play(FadeIn(ipf), run_time=0.5)
        rng = np.random.default_rng(5)
        cols = []
        for cell in ipf[0]:
            u, v = rng.dirichlet([1.2, 1.2, 1.2])[:2]
            rgb = np.array([1 - u - v, u, v]); rgb = rgb / rgb.max()
            cols.append(rgb_to_color(rgb))
        self.sfx("scan", -10)
        self.play(LaggedStart(*[c.animate.set_fill(k) for c, k in zip(ipf[0], cols)], lag_ratio=0.03), run_time=2.4)
        tri = ipf_triangle(RIGHT * 2.9 + DOWN * 1.0, 0.75)
        tl = T("color =\ncrystal direction", 20, GREY_B, NORMAL).next_to(tri, DOWN, buff=0.2)
        self.play(FadeIn(tri), FadeIn(tl), run_time=0.6)
        self.wait(1.8)
        self.takeaway("EBSD reveals texture, grain size,\ngrain boundaries, phases and strain")
        self.end_card()


# ==================================================================================================== 6. TEM
class TEM(LinkedInScene):
    NUM, TITLE = 6, "The transmission electron microscope"
    SOURCES = ['D.B. Williams & C.B. Carter, Transmission Electron Microscopy, 2nd ed., Springer (2009)', 'J.W. Edington, Practical Electron Microscopy in Materials Science, Macmillan (1976)']

    def construct(self):
        self.setup_series(6)
        foil = Rectangle(width=5.0, height=0.12, fill_color=GREY_B, fill_opacity=1, stroke_width=0)
        arrows = VGroup(*[Arrow(UP * 1.4 + RIGHT * x, DOWN * 1.4 + RIGHT * x, buff=0, color=BEAM, stroke_width=4) for x in np.linspace(-1.8, 1.8, 7)])
        self.hook("What if electrons go\nthrough the sample?", VGroup(arrows, foil))

        self.card("First, make a foil ~100 nm thin:\nabout 1/1000 of a hair", hold=False)
        hair = Rectangle(width=8.0, height=2.4, fill_color="#6E4B2A", fill_opacity=0.6, stroke_width=0).move_to(DOWN * 0.6)
        hl = T("human hair ≈ 70 µm", 24, WHITE, BOLD).next_to(hair, UP, buff=0.15)
        thin = Rectangle(width=8.0, height=0.04, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(DOWN * 2.6)
        tl = T("TEM foil ≈ 0.1 µm (here barely a line)", 24, GOLD, BOLD).next_to(thin, DOWN, buff=0.2)
        self.play(FadeIn(hair), FadeIn(hl), run_time=0.6)
        self.play(FadeIn(thin), FadeIn(tl), run_time=0.6)
        self.wait(2.6)
        self.clear_vis()

        self.card("Accelerate electrons to 100–300 kV:\nthey pass right through", hold=False)
        foil2 = Rectangle(width=6.0, height=0.14, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(DOWN * 0.8)
        ph = ValueTracker(0)
        stream = always_redraw(lambda: VGroup(*[Dot([x, 2.2 - ((ph.get_value() + k / 6) % 1) * 5.6, 0], radius=0.06, color=BEAM)
                                                for x in np.linspace(-2.4, 2.4, 9) for k in range(6)]))
        self.add(foil2, stream)
        self.sfx("zap", -12)
        self.play(ph.animate.increment_value(2.0), run_time=3.0, rate_func=linear)
        stream.clear_updaters()
        self.clear_vis()

        self.card("Images show dislocations,\nprecipitates, grain boundaries", hold=False)
        bg = Rectangle(width=7.6, height=5.4, fill_color="#9A9A96", fill_opacity=1, stroke_color=GREY_A, stroke_width=3).move_to(DOWN * 1.2)
        rng = np.random.default_rng(4)
        disl = VGroup(*[VMobject(stroke_color="#2B2B2B", stroke_width=4).set_points_smoothly(
            [bg.get_center() + np.array([x0, y0, 0]) + np.array([0.45 * k, 0.25 * np.sin(k * 1.3 + i), 0]) for k in range(5)])
            for i in range(9)
            for x0, y0 in [(rng.uniform(-3.5, 1.5), rng.uniform(-2.3, 2.3))]])
        prec = VGroup(*[Ellipse(width=rng.uniform(0.15, 0.35), height=rng.uniform(0.08, 0.2), fill_color="#3A3A3A", fill_opacity=1, stroke_width=0).rotate(rng.uniform(0, PI)).move_to(
            bg.get_center() + np.array([rng.uniform(-3.5, 3.5), rng.uniform(-2.5, 2.5), 0])) for _ in range(40)])
        gb = Line(bg.get_corner(UL) + RIGHT * 2.5, bg.get_corner(DL) + RIGHT * 4.8, stroke_color="#4A4A4A", stroke_width=10)
        legend = T("dark lines = dislocations   ·   dark dots = precipitates", 24, WHITE, BOLD).next_to(bg, DOWN, buff=0.25)
        fitw(legend, 8.2)
        bar = VGroup(Line(ORIGIN, RIGHT * 1.4, stroke_color=BLACK, stroke_width=6), T("200 nm", 20, BLACK, BOLD).shift(UP * 0.25 + RIGHT * 0.7)).move_to(bg.get_corner(UL) + DR * 0.5, aligned_edge=UL)
        self.sfx("shutter", -6)
        self.play(FadeIn(bg), FadeIn(gb), Create(disl), FadeIn(prec), FadeIn(bar), run_time=1.4)
        self.play(FadeIn(legend), run_time=0.5)
        self.wait(1.8)
        self.clear_vis()

        self.card("Zoom further (HRTEM):\nrows of atoms, ~0.1 nm apart", hold=False)
        lat = VGroup(*[Dot([x, y, 0], radius=0.11, color=WHITE, fill_opacity=0.9) for x in np.arange(-3.6, 3.7, 0.4) for y in np.arange(-3.5, 1.4, 0.4)])
        lat_bg = Rectangle(width=7.6, height=5.2, fill_color="#1C1C1C", fill_opacity=1, stroke_color=GREY_A, stroke_width=3).move_to(DOWN * 1.05)
        self.play(FadeIn(lat_bg), LaggedStart(*[FadeIn(d) for d in lat], lag_ratio=0.003), run_time=1.6)
        self.wait(1.8)
        self.clear_vis()

        self.card("Or switch to diffraction mode:\nspots reveal the crystal structure", hold=False)
        spots = VGroup()
        for i in range(-4, 5):
            for j in range(-4, 5):
                p = np.array([i * 0.7, j * 0.7, 0]) + DOWN * 1.1
                r = 0.16 if (i, j) == (0, 0) else 0.11 * np.exp(-(i * i + j * j) / 30)
                if (i + j) % 2 == 0 and np.hypot(i, j) * 0.7 < 3.0:
                    spots.add(Dot(p, radius=max(r, 0.04), color=WHITE))
        disc = Circle(3.2, fill_color=BLACK, fill_opacity=1, stroke_color=GREY_B, stroke_width=3).move_to(DOWN * 1.1)
        self.play(FadeIn(disc), LaggedStart(*[GrowFromCenter(s) for s in spots], lag_ratio=0.01), run_time=1.4)
        self.wait(2.0)
        self.takeaway("TEM: atomic-scale detail.\nThe price: hard sample prep\nand a tiny area.")
        self.end_card()


# ==================================================================================================== 7. XRD
class XRD(LinkedInScene):
    NUM, TITLE = 7, "X-ray diffraction"
    SOURCES = ['B.D. Cullity & S.R. Stock, Elements of X-Ray Diffraction, 3rd ed., Pearson (2014)', 'Peak positions (Cu Kα): ICDD Powder Diffraction File, α-Fe and γ-Fe reference patterns']

    def construct(self):
        self.setup_series(6)
        peaks = VGroup(*[Line(DOWN * 1.2 + RIGHT * x, DOWN * 1.2 + RIGHT * x + UP * h, stroke_color=GOLD, stroke_width=8) for x, h in ((-2, 2.4), (-0.6, 1.0), (1.2, 1.6), (2.6, 0.7))],
                       Line(DOWN * 1.2 + LEFT * 3, DOWN * 1.2 + RIGHT * 3.2, stroke_color=GREY_B, stroke_width=3))
        self.hook("Which crystal structures\nare in my material?", peaks)

        d_sp = 1.0
        plane_y = [0.0, -1.0, -2.0]
        atoms = VGroup(*[Dot([x, y, 0], radius=0.12, color="#9AA5B1") for y in plane_y for x in np.arange(-4.0, 4.1, 0.8)])
        thb = ValueTracker(28)

        def rays():
            a = thb.get_value() * DEGREES
            din = np.array([np.cos(a), -np.sin(a), 0]); dout = np.array([np.cos(a), np.sin(a), 0])
            g = VGroup()
            for y in plane_y[:2]:
                hit = np.array([0.0, y, 0])
                g.add(Line(hit - din * 4.5, hit, stroke_color=XR_C, stroke_width=4), Line(hit, hit + dout * 3.6, stroke_color=XR_C, stroke_width=4))
            h2 = np.array([0.0, plane_y[1], 0])
            g.add(Line(h2 - din * d_sp * np.sin(a), h2, stroke_color=GOLD, stroke_width=9), Line(h2, h2 + dout * d_sp * np.sin(a), stroke_color=GOLD, stroke_width=9))
            return g

        self.card("X-rays bounce off\nplanes of atoms", hold=False)
        rb = always_redraw(rays)
        self.play(FadeIn(atoms), FadeIn(rb), run_time=0.8)
        self.play(thb.animate.set_value(36), run_time=2.2)
        self.card("They add up only at certain angles:", hold=False)
        f = MathTex(r"n\lambda", "=", r"2d\sin\theta", font_size=78).move_to(DOWN * 4.0)
        f[2].set_color(GOLD)
        self.play(Write(f), thb.animate.set_value(32), run_time=1.6)
        self.wait(2.0)
        rb.clear_updaters()
        self.clear_vis()

        self.card("Sweep the angle,\nrecord the intensity", hold=False)
        ax = Axes(x_range=[30, 90, 10], y_range=[0, 110, 50], x_length=8.0, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": list(range(30, 91, 20))},
                  y_axis_config={"include_ticks": False}).move_to(DOWN * 1.0)
        x2 = MathTex(r"2\theta", font_size=32, color=GREY_B).next_to(ax, DOWN, buff=0.1)
        fer = [(44.67, 100), (65.02, 14), (82.33, 26)]
        aus = [(43.58, 100), (50.79, 46), (74.68, 26)]
        prof = lambda pk: (lambda x: 2 + sum(h * np.exp(-((x - p) / 0.35) ** 2) for p, h in pk))
        tw = ValueTracker(30)
        fm = always_redraw(lambda: ax.plot(prof(fer), x_range=[30, max(30.1, tw.get_value()), 0.05], color=GOLD, stroke_width=4))
        self.play(Create(ax), FadeIn(x2), run_time=0.6)
        self.add(fm)
        self.sfx("scan", -8)
        self.play(tw.animate.set_value(90), run_time=2.8, rate_func=linear)
        fm.clear_updaters()

        self.card("Each phase has its own peaks:\na fingerprint", hold=False)
        am = ax.plot(prof(aus), x_range=[30, 90, 0.05], color=BLUE_L, stroke_width=4)
        key = VGroup(T("ferrite (BCC)", 24, GOLD, HEAVY), T("austenite (FCC)", 24, BLUE_L, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(ax.c2p(80, 90))
        self.play(Create(am), FadeIn(key), run_time=1.6)
        self.wait(2.0)

        self.card("Peak shifts → residual stress.\nPeak widths → crystallite size.", hold=False)
        self.wait(3.2)
        self.takeaway("XRD: phases & crystal structure\nfrom a large volume.\nNo image, great statistics.")
        self.end_card()

"""LinkedIn series 'Microscopy & Characterization' (4:5, 1080x1350, no narration).

Fixed layout on every frame:
    header   logo + name (left), topic badge (right)
    stage    the animation, labelled diagrams with leader lines
    caption  one panel, always the same place and size, key words coloured
    steps    segmented progress bar
Sound: a few soft effects only (no music, no background tone).

    cd manim/linkedin
    manim microscopy.py Optical      # also: SEM, SEvsBSE, EDS, EBSD, TEM, XRD
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
sys.path.insert(0, str(HERE.parent / "longform"))

from manim import *
from branding import logo_mark, GOLD
from halal_audio import halal_sfx
from materials_draw import micrograph, unit_cell, _shapely_to_vmob
from imaging_techniques import random_walks, lens_pair
from shapely.geometry import Point as SP, LineString as SL, Polygon as SPg

SFX = HERE / "media" / "sfx"
BEAM = "#7FDBFF"
SE_C = "#58D68D"
BSE_C = "#F5B041"
XR_C = "#EC7063"
TEAL = "#1ABC9C"
VIOLET = "#A569BD"
METAL = "#5D6D7E"
RED_L = "#E74C3C"
GREEN_L = "#2ECC71"
BLUE_L = "#5DADE2"
PANEL = "#161B24"
SERIES = "Microscopy & Characterization"
TOTAL = 7
NEXT = {1: "SEM", 2: "SE vs BSE imaging", 3: "EDS chemical analysis", 4: "EBSD crystal orientation",
        5: "TEM", 6: "X-ray diffraction"}
S0 = np.array([0.0, 0.95, 0.0])          # stage centre; stage spans x ±4.3, y 4.15 .. -2.25
TAGS = {"g": GOLD, "c": BEAM, "e": SE_C, "k": BSE_C, "r": XR_C, "t": TEAL, "v": VIOLET}
GOLDSTEIN = "Goldstein et al., Scanning Electron Microscopy and X-Ray Microanalysis, 4th ed., Springer (2018)"


def T(txt, size=24, color=WHITE, weight=BOLD):
    return Text(txt, font="Inter", font_size=size, color=color, weight=weight, line_spacing=0.9)


def fitw(m, w=8.2):
    return m.scale_to_fit_width(w) if m.width > w else m


def markup(s):
    for k, col in TAGS.items():
        s = s.replace(f"<{k}>", f'<span foreground="{col}">').replace(f"</{k}>", "</span>")
    return s


def pill(txt, color=WHITE, size=22):
    t = T(txt, size, color, BOLD)
    bg = RoundedRectangle(width=t.width + 0.32, height=t.height + 0.22, corner_radius=0.1,
                          fill_color="#0E1117", fill_opacity=1, stroke_color=color, stroke_width=1.6)
    return VGroup(bg, t.move_to(bg))


def callout(txt, target, at, color=WHITE, size=22):
    p = pill(txt, color, size).move_to(at)
    ln = Line(p.get_center(), target, stroke_color=color, stroke_width=2)
    return VGroup(ln, Dot(target, radius=0.06, color=color), p)


def leader_label(txt, y, x0, x1, color=WHITE, size=24):
    lb = T(txt, size, color, BOLD).move_to([x1, y, 0], aligned_edge=LEFT)
    ln = DashedLine([x0, y, 0], [x1 - 0.1, y, 0], color=GREY_C, dash_length=0.08, stroke_width=2)
    return VGroup(ln, lb)


class LinkedInScene(Scene):
    NUM = 1
    TOPIC = ""
    QUESTION = ""
    SOURCES = []

    # ---- sound --------------------------------------------------------------------------------
    def sfx(self, name, gain=-14):
        name = halal_sfx(name)
        if name is None:
            return
        p = SFX / f"sfx_{name}.wav"
        if p.exists():
            self.add_sound(str(p), gain=gain)

    # ---- frame ----------------------------------------------------------------------------------
    def setup_series(self, n_steps):
        Text.set_default(font="Inter")
        self.n_steps, self.step_i, self.deadline = n_steps, 0, 0.0
        m = logo_mark(0.85)
        names = VGroup(T("The Science Lantern", 24, WHITE, HEAVY), T("O. Dabou, PhD", 20, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        left = VGroup(m, names).arrange(RIGHT, buff=0.18).to_corner(UL, buff=0.28)
        row = VGroup(T(f"{self.NUM}/{TOTAL}", 22, GOLD, HEAVY), T(self.TOPIC, 22, WHITE, BOLD)).arrange(RIGHT, buff=0.2)
        bg = RoundedRectangle(width=row.width + 0.45, height=row.height + 0.3, corner_radius=0.16, fill_color=PANEL, fill_opacity=1,
                              stroke_color=GOLD, stroke_width=2)
        badge = VGroup(bg, row.move_to(bg))
        badge.move_to([4.5 - 0.28 - badge.width / 2, left.get_center()[1], 0])
        self.hdr = VGroup(left, badge)
        self.cap_box = RoundedRectangle(width=8.5, height=1.95, corner_radius=0.22, fill_color=PANEL, fill_opacity=1,
                                        stroke_color="#2A3140", stroke_width=2).move_to(DOWN * 3.78)
        n = n_steps + 1
        gap, W = 0.08, 8.5
        w = (W - gap * (n - 1)) / n
        self.segs = VGroup(*[RoundedRectangle(width=w, height=0.09, corner_radius=0.04, fill_color="#2C3340", fill_opacity=1, stroke_width=0)
                             for _ in range(n)]).arrange(RIGHT, buff=gap).move_to(DOWN * 5.15)
        self.cap = None
        self.persist = [self.hdr, self.cap_box, self.segs]
        self.marks = []

    def mark(self, kind):
        self.marks.append((kind, round(self.renderer.time, 3)))

    def pace(self):
        left = self.deadline - self.renderer.time
        if left > 0.05:
            self.wait(left)

    def caption(self, text, color=WHITE):
        lines = VGroup(*[MarkupText(markup(l), font="Inter", font_size=32, weight=BOLD, color=color) for l in text.split("\n")])
        lines.arrange(DOWN, buff=0.16)
        lines.scale_to_fit_width(min(lines.width, 7.9))
        if lines.height > 1.6:
            lines.scale_to_fit_height(1.6)
        return lines.move_to(self.cap_box)

    def set_caption(self, text, color=WHITE, sound=True):
        new = self.caption(text, color)
        anims = [FadeIn(new, shift=UP * 0.12)]
        if self.cap is not None:
            anims.append(FadeOut(self.cap, shift=UP * 0.12))
        if sound:
            self.sfx("tick", -18)
        self.play(*anims, run_time=0.45)
        if self.cap is not None:
            self.persist.remove(self.cap)
        self.cap = new
        self.persist.append(new)
        plain = text
        for k in TAGS:
            plain = plain.replace(f"<{k}>", "").replace(f"</{k}>", "")
        self.deadline = self.renderer.time + 1.4 + 0.3 * len(plain.split())

    def step(self, text, color=WHITE):
        self.pace()
        seg = self.segs[self.step_i]
        self.step_i += 1
        self.set_caption(text, color)
        self.play(seg.animate.set_fill(GOLD), run_time=0.25)
        self.mark("start")

    def clear_stage(self, run_time=0.45):
        self.pace()
        self.mark("end")
        mobs = [m for m in self.mobjects if m not in self.persist]
        for m in mobs:
            m.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    # ---- sections ---------------------------------------------------------------------------------
    def hook(self, visual):
        kicker = T(f"{SERIES.upper()}  ·  PART {self.NUM}/{TOTAL}", 22, GREY_B, BOLD)
        q = fitw(T(self.QUESTION, 58, WHITE, HEAVY), 8.3)
        sub = T(self.TOPIC_LONG, 30, GOLD, HEAVY)
        txt = VGroup(kicker, q, sub).arrange(DOWN, buff=0.35).move_to(UP * 2.55)
        visual.move_to(DOWN * 1.9)
        self.add(self.hdr, txt, visual)        # first frame = cover
        self.mark("cover")
        self.sfx("whoosh", -14)
        self.wait(1.4 + 0.3 * len(self.QUESTION.split()) + 1.0)
        self.play(FadeOut(txt), FadeOut(visual), FadeIn(self.cap_box), FadeIn(self.segs), run_time=0.6)

    def takeaway(self, text):
        self.clear_stage()
        box = RoundedRectangle(width=8.3, height=4.4, corner_radius=0.3, fill_color=PANEL, fill_opacity=1, stroke_color=GOLD, stroke_width=4)
        head = T("KEY TAKEAWAY", 26, GOLD, HEAVY)
        body = fitw(T(text, 40, WHITE, HEAVY), 7.5)
        g = VGroup(head, body).arrange(DOWN, buff=0.4)
        VGroup(box).move_to(S0)
        g.move_to(box)
        self.sfx("ding", -16)
        self.play(FadeIn(box, scale=0.95), FadeIn(g), self.segs[-1].animate.set_fill(GOLD), run_time=0.6)
        nxt = f"Next: part {self.NUM + 1} · <g>{NEXT[self.NUM]}</g>" if self.NUM in NEXT else "That's the series · <g>thanks for watching</g>"
        self.set_caption(nxt, sound=False)
        self.mark("start")
        self.deadline = self.renderer.time + 1.4 + 0.3 * len(text.split()) + 0.8
        self.pace()

    def end_card(self):
        self.mark("end")
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        self.mark("start")
        m = logo_mark(2.3)
        n1 = MarkupText('<span letter_spacing="2000">THE SCIENCE LANTERN</span>', font="Inter", weight=HEAVY, font_size=34, color=WHITE)
        n2 = MarkupText('<span letter_spacing="4000">O. DABOU, PhD</span>', font="Inter", weight=BOLD, font_size=26, color=GOLD)
        nxt = T(f"{SERIES} · part {self.NUM} of {TOTAL}", 24, GREY_B, NORMAL)
        follow = T("Follow for more materials science", 32, WHITE, BOLD)
        g = VGroup(m, n1, n2, nxt, follow).arrange(DOWN, buff=0.32).move_to(UP * 1.6)
        src_h = T("SOURCES", 22, GOLD, HEAVY)
        src = VGroup(*[fitw(T("• " + s_, 21, GREY_B, NORMAL), 8.3) for s_ in self.SOURCES]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        srcg = VGroup(src_h, src).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(g, DOWN, buff=0.7).set_x(0)
        self.sfx("sparkle", -16)
        self.play(FadeIn(m, scale=0.7), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in [*g[1:], srcg]], lag_ratio=0.25), run_time=1.4)
        self.wait(5.0)
        self.mark("end")
        import json
        out = HERE / "media" / "marks"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{type(self).__name__}.json").write_text(json.dumps(self.marks))


# ---- shared drawings ------------------------------------------------------------------------------
def sem_column(cx=-2.0):
    """SEM column, same geometry as the long-form video; stage-sized for 4:5."""
    P = {}
    P["gun"] = VGroup(Polygon([cx - 0.5, 3.75, 0], [cx + 0.5, 3.75, 0], [cx + 0.35, 3.15, 0], [cx - 0.35, 3.15, 0], fill_color=METAL, fill_opacity=1, stroke_width=0),
                      VMobject(stroke_color=GOLD, stroke_width=4).set_points_as_corners([[cx - 0.12, 3.5, 0], [cx, 3.25, 0], [cx + 0.12, 3.5, 0]]))
    P["anode"] = VGroup(Line([cx - 0.9, 2.75, 0], [cx - 0.1, 2.75, 0]), Line([cx + 0.1, 2.75, 0], [cx + 0.9, 2.75, 0])).set_stroke(GREY_A, 8)
    P["cond"] = lens_pair(0.25, 1.95, x=cx)
    P["scan"] = VGroup(*[Rectangle(width=0.3, height=0.45, fill_color="#8E44AD", fill_opacity=0.9, stroke_width=0).move_to([cx + s * 0.35, 1.1, 0]) for s in (-1, 1)])
    P["obj"] = lens_pair(0.2, 0.2, w=1.2, h=0.7, x=cx)
    P["samp"] = VGroup(Rectangle(width=2.0, height=0.25, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to([cx, -1.45, 0]),
                       Rectangle(width=2.6, height=0.3, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to([cx, -1.725, 0]))
    P["det"] = VGroup(Rectangle(width=0.8, height=0.45, fill_color="#145A32", fill_opacity=1, stroke_width=0),
                      Line(UP * 0.25, DOWN * 0.25, stroke_color=SE_C, stroke_width=4).shift(LEFT * 0.45)).move_to([cx + 1.4, -0.85, 0])
    P["chamber"] = RoundedRectangle(width=3.9, height=6.3, corner_radius=0.3, stroke_color=GREY_C, stroke_width=3).move_to([cx + 0.15, 0.95, 0])
    P["beam"] = Polygon([cx - 0.09, 3.2, 0], [cx + 0.09, 3.2, 0], [cx + 0.16, 1.95, 0], [cx + 0.05, 1.35, 0], [cx + 0.2, 0.2, 0], [cx, -1.33, 0],
                        [cx - 0.2, 0.2, 0], [cx - 0.05, 1.35, 0], [cx - 0.16, 1.95, 0], fill_color=BEAM, fill_opacity=0.35, stroke_color=BEAM, stroke_width=1.5)
    x0, x1 = cx + 1.05, cx + 2.55
    L = {k: leader_label(t, y, x0 if k not in ("det", "samp") else (cx + 1.85 if k == "det" else cx + 1.35), x1, c)
         for k, t, y, c in (("gun", "electron gun", 3.45, WHITE), ("anode", "anode: 1–30 kV", 2.75, GOLD), ("cond", "condenser lens", 1.95, WHITE),
                            ("scan", "scan coils", 1.1, VIOLET), ("obj", "objective lens", 0.2, WHITE), ("det", "SE detector", -0.85, SE_C),
                            ("samp", "sample", -1.45, WHITE))}
    return P, L


def kikuchi_disc(center, r=2.0, seed=13):
    rng = np.random.default_rng(seed)
    c = np.array(center, float)
    disc = Circle(r, fill_color="#0B3D2E", fill_opacity=1, stroke_color=TEAL, stroke_width=4).move_to(c)
    circle_s = SP(c[0], c[1]).buffer(r * 0.98, resolution=64)
    fill, edges = VGroup(), VGroup()
    k = r / 2.0
    for za in (c + np.array([0.4, 0.5, 0]) * k, c + np.array([-0.9, -0.6, 0]) * k, c + np.array([1.0, -1.0, 0]) * k):
        for ang in rng.uniform(0, PI, 3):
            d = np.array([np.cos(ang), np.sin(ang), 0]) * 5 * k
            nrm = np.array([-np.sin(ang), np.cos(ang), 0]) * 0.13 * k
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
    n = 12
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
    lbl = VGroup(T("001", 20).next_to(A, DL, buff=0.05), T("101", 20).next_to(B, DR, buff=0.05), T("111", 20).next_to(C, UR, buff=0.05))
    return VGroup(tri, lbl)


def ipf_colors(n, seed=5):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        u, v = rng.dirichlet([1.2, 1.2, 1.2])[:2]
        rgb = np.array([1 - u - v, u, v]); rgb = rgb / rgb.max()
        out.append(rgb_to_color(rgb))
    return out


def pixel_grid(img, width, height, cols, rows, seed=1):
    pw, ph = width / cols, height / rows
    off = img[3].get_center()
    rng = np.random.default_rng(seed)
    pix = VGroup()
    for r in range(rows):
        for c in range(cols):
            x, y = -width / 2 + (c + 0.5) * pw, height / 2 - (r + 0.5) * ph
            pt = SP(x, y)
            k = next((i for i, p in enumerate(img.polys) if p.contains(pt)), 0)
            col = ManimColor("#2B2B2B") if img.polys[k].exterior.distance(pt) < 0.06 else ManimColor(img[0][k].get_fill_color())
            col = interpolate_color(col, ManimColor("#000000"), rng.uniform(0, 0.12))
            pix.add(Square(pw, stroke_width=0, fill_color=col, fill_opacity=0).move_to(off + np.array([x, y, 0])))
    return pix


def wave(length, lam, amp, color, y, x0=-3.6):
    return ParametricFunction(lambda u: np.array([x0 + u, y + amp * np.sin(TAU * u / lam), 0]), t_range=[0, length, min(0.01, lam / 20)],
                              color=color, stroke_width=4)


# ==================================================================================================== 1. Optical
class Optical(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 1, "Optical microscopy", "The light microscope"
    QUESTION = "How do we see the grains\ninside a metal?"
    SOURCES = ["ASM Handbook Vol. 9: Metallography and Microstructures, ASM International (2004)",
               "G.F. Vander Voort, Metallography: Principles and Practice, ASM (1999)",
               "D.B. Murphy & M.W. Davidson, Fundamentals of Light Microscopy, Wiley (2012)"]

    def construct(self):
        self.setup_series(5)
        hook_v = micrograph(width=6.4, height=3.6, n=26, seed=9, pearlite_frac=0.25, spacing=0.06)
        self.hook(hook_v)

        # 1 preparation
        self.step("First, polish the sample to a <g>mirror</g>,\nthen <g>etch</g> it: the acid attacks\nthe grain boundaries first")
        puck = VGroup(Circle(2.3, fill_color="#B3B6B7", fill_opacity=1, stroke_color=GREY_A, stroke_width=6),
                      Ellipse(width=2.0, height=0.8, fill_color=WHITE, fill_opacity=0.35, stroke_width=0).shift(UL * 0.8)).move_to(S0)
        lab1 = pill("polished: a featureless mirror", GREY_A, 22).move_to(S0 + DOWN * 2.75)
        self.play(FadeIn(puck, scale=0.9), FadeIn(lab1), run_time=0.6)
        self.wait(0.8)
        mg = micrograph(width=4.6, height=4.6, n=20, seed=4, center=S0)
        disc = Circle(2.3).move_to(S0)
        mgc = VGroup(*[Intersection(cell, disc, fill_color=cell.get_fill_color(), fill_opacity=1, stroke_width=0) for cell in mg[0]],
                     *[Intersection(b, disc, stroke_color="#2B2B2B", stroke_width=2.5, fill_opacity=0) for b in mg[2]])
        lab2 = pill("etched: grain boundaries revealed", GOLD, 22).move_to(lab1)
        self.sfx("sparkle", -18)
        self.play(FadeIn(mgc), FadeOut(puck[1]), FadeOut(lab1), FadeIn(lab2), run_time=1.4)
        self.clear_stage()

        # 2 the microscope
        self.step("A metallographic microscope shines\nlight <g>down</g> through the objective\nand collects what reflects <g>back</g>")
        y = 2.4
        lamp = VGroup(Circle(0.55, fill_color="#F7DC6F", fill_opacity=0.25, stroke_width=0), Circle(0.32, fill_color="#F7DC6F", fill_opacity=1, stroke_width=0)).move_to([-2.9, y, 0])
        split = Line([-0.5, y - 0.5, 0], [0.5, y + 0.5, 0], stroke_color=GREY_A, stroke_width=6)
        eyep = Rectangle(width=0.5, height=1.0, fill_color=METAL, fill_opacity=1, stroke_width=0).move_to([0, 3.6, 0])
        objv = VGroup(Polygon([-0.6, 1.4, 0], [0.6, 1.4, 0], [0.35, 0.6, 0], [-0.35, 0.6, 0], fill_color=METAL, fill_opacity=1, stroke_width=0),
                      Ellipse(width=0.62, height=0.18, fill_color="#AED6F1", fill_opacity=0.9, stroke_width=0).move_to([0, 0.66, 0]))
        stage = Rectangle(width=3.0, height=0.3, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to([0, -0.7, 0])
        samp = Rectangle(width=1.6, height=0.25, fill_color=GREY_B, fill_opacity=1, stroke_width=0).next_to(stage, UP, buff=0)
        r_in = Arrow(lamp.get_right(), split.get_center(), buff=0.12, color="#F7DC6F", stroke_width=6)
        r_dn = Arrow(split.get_center(), samp.get_top(), buff=0.1, color="#F7DC6F", stroke_width=6)
        r_up = Arrow(samp.get_top() + RIGHT * 0.2, eyep.get_bottom() + RIGHT * 0.2, buff=0.1, color=GOLD, stroke_width=5)
        labs = VGroup(leader_label("eyepiece / camera", 3.6, 0.35, 1.3), leader_label("beam splitter", y, 0.6, 1.3),
                      leader_label("objective lens", 1.0, 0.65, 1.3), leader_label("polished sample", -0.45, 0.9, 1.3),
                      T("light source", 24, "#F7DC6F", BOLD).next_to(lamp, UP, buff=0.15))
        self.play(FadeIn(VGroup(lamp, split, eyep, objv, stage, samp)), FadeIn(labs), run_time=0.9)
        self.play(GrowArrow(r_in), run_time=0.5)
        self.play(GrowArrow(r_dn), run_time=0.5)
        self.play(GrowArrow(r_up), run_time=0.5)
        self.clear_stage()

        # 3 contrast
        self.step("Flat grains reflect light straight back:\nthey look <g>bright</g>. Etched grooves\nscatter it away: they look <r>dark</r>")
        xs = np.linspace(-4.0, 4.0, 400)
        grooves = [-2.4, -0.2, 2.0]
        h = lambda x: -sum(0.4 * np.exp(-((x - g) / 0.1) ** 2) for g in grooves)
        by = 0.5
        solid = Polygon(*[np.array([x, by + h(x), 0]) for x in xs], [4.0, by - 1.3, 0], [-4.0, by - 1.3, 0], fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
        down, back = VGroup(), VGroup()
        for x in np.linspace(-3.7, 3.7, 15):
            hit = np.array([x, by + h(x), 0])
            near = min(abs(x - g) for g in grooves)
            down.add(Arrow(np.array([x, 3.9, 0]), hit, buff=0, color="#F7DC6F", stroke_width=3, max_tip_length_to_length_ratio=0.05))
            if near < 0.16:
                sgn = 1 if any(0 < x - g < 0.16 for g in grooves) else -1
                back.add(Arrow(hit, hit + np.array([sgn * 1.2, 0.9, 0]), buff=0, color=XR_C, stroke_width=3, max_tip_length_to_length_ratio=0.15))
            else:
                back.add(Arrow(hit, hit + UP * 2.2, buff=0, color=GOLD, stroke_width=3, max_tip_length_to_length_ratio=0.08))
        strip = VGroup(*[Rectangle(width=8.0 / 100, height=0.45, stroke_width=0, fill_opacity=1,
                                   fill_color=interpolate_color(ManimColor("#202020"), ManimColor("#E6E6E2"), min(1, min(abs(x - g) for g in grooves) / 0.16)))
                         .move_to([x, -1.45, 0]) for x in np.linspace(-4.0, 4.0, 100)])
        strip_l = T("what you see in the eyepiece", 22, GREY_B, BOLD).next_to(strip, DOWN, buff=0.12)
        self.play(FadeIn(solid), run_time=0.5)
        self.play(LaggedStart(*[GrowArrow(a) for a in down], lag_ratio=0.04), run_time=1.0)
        self.play(LaggedStart(*[GrowArrow(a) for a in back], lag_ratio=0.04), run_time=1.2)
        self.play(FadeIn(strip), FadeIn(strip_l), run_time=0.7)
        self.clear_stage()

        # 4 micrograph
        self.step("The result: a <g>map of the grains</g>.\nIn steel: soft ferrite and\nlayered pearlite")
        big = micrograph(width=8.2, height=5.9, n=34, seed=9, pearlite_frac=0.3, spacing=0.06, center=S0)
        cen = big.centers
        fi = min(range(len(cen)), key=lambda i: (big.is_pearlite[i]) * 99 + np.linalg.norm(cen[i] - (S0 + np.array([-2.3, 1.6, 0]))))
        pi = min(range(len(cen)), key=lambda i: (not big.is_pearlite[i]) * 99 + np.linalg.norm(cen[i] - (S0 + np.array([2.0, -1.2, 0]))))
        vx = np.array(big.polys[fi].exterior.coords)
        bpt = min(([x, y_, 0] for x, y_ in vx), key=lambda p: np.linalg.norm(np.array(p) - np.array([-1.0, -1.4, 0]))) + S0
        bar = VGroup(Line(ORIGIN, RIGHT * 1.6, stroke_width=7), T("50 µm", 22, WHITE, BOLD).shift(UP * 0.28 + RIGHT * 0.8))
        bar_bg = BackgroundRectangle(bar, color=BLACK, fill_opacity=0.6, buff=0.12)
        sb = VGroup(bar_bg, bar).move_to(big.get_corner(DR) + np.array([-1.2, 0.45, 0]))
        c1 = callout("ferrite grain", cen[fi], cen[fi] + UP * 0.9 + RIGHT * 0.4, GOLD)
        c2 = callout("pearlite", cen[pi], cen[pi] + UP * 1.1 + LEFT * 0.3, BLUE_L)
        c3 = callout("grain boundary", bpt, bpt + DOWN * 0.8 + LEFT * 0.6, XR_C)
        self.sfx("shutter", -16)
        self.play(FadeIn(big), FadeIn(sb), run_time=0.8)
        self.play(LaggedStart(FadeIn(c1), FadeIn(c2), FadeIn(c3), lag_ratio=0.4), run_time=1.4)
        self.clear_stage()

        # 5 limit
        self.step("But diffraction limits light to details\nof about <g>0.2 µm</g>: closer points\nblur into one")
        sep = ValueTracker(2.8)
        ax = Axes(x_range=[-4, 4, 1], y_range=[0, 1.3, 0.5], x_length=8.0, y_length=2.8, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to(UP * 2.0)
        curve = always_redraw(lambda: ax.plot(lambda x: np.exp(-((x - sep.get_value() / 2) / 0.75) ** 2) + np.exp(-((x + sep.get_value() / 2) / 0.75) ** 2),
                                              x_range=[-4, 4, 0.02], color=GOLD, stroke_width=6))
        st = always_redraw(lambda: T("two points: resolved" if sep.get_value() > 1.3 else "two points: blurred into one", 26,
                                     SE_C if sep.get_value() > 1.3 else XR_C, HEAVY).move_to(UP * 3.85))
        f = MathTex(r"d_{\min} \approx \frac{\lambda}{2} \approx 200\ \text{nm}", font_size=60).move_to(DOWN * 0.45)
        el = T("electrons at 10 kV: λ ≈ 0.012 nm  →  next: the SEM", 24, BEAM, BOLD).move_to(DOWN * 1.75)
        fitw(el, 8.2)
        self.play(Create(ax), FadeIn(curve), FadeIn(st), run_time=0.6)
        self.play(sep.animate.set_value(0.6), run_time=2.6)
        self.play(Write(f), run_time=1.0)
        self.play(FadeIn(el, shift=UP * 0.1), run_time=0.5)

        self.takeaway("Optical microscopy shows\ngrain size, phases and\ninclusions. Fast, cheap,\nthe first step every time.")
        self.end_card()


# ==================================================================================================== 2. SEM
class SEM(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 2, "SEM", "The scanning electron microscope"
    QUESTION = "What if we used electrons\ninstead of light?"
    SOURCES = [GOLDSTEIN, "L. Reimer, Scanning Electron Microscopy, 2nd ed., Springer (1998)"]

    def construct(self):
        self.setup_series(5)
        P, L = sem_column(cx=0.0)
        hv = VGroup(P["gun"], P["anode"], P["cond"], P["scan"], P["obj"], P["samp"], P["beam"]).copy().scale(0.55)
        self.hook(hv)

        cx = -2.0
        P, L = sem_column(cx=cx)
        ph = ValueTracker(0)
        a, b = np.array([cx, 3.2, 0]), np.array([cx, -1.33, 0])
        e_dots = always_redraw(lambda: VGroup(*[Dot(a + ((ph.get_value() + k / 7) % 1) * (b - a), radius=0.05, color=WHITE) for k in range(7)]))

        self.step("An <c>electron gun</c> emits electrons;\nthe anode accelerates them\nwith <g>1–30 kV</g>")
        self.play(FadeIn(P["gun"]), FadeIn(P["anode"]), FadeIn(L["gun"]), FadeIn(L["anode"]), run_time=0.8)
        self.add(e_dots)
        self.sfx("zap", -20)
        self.play(FadeIn(P["beam"]), ph.animate.increment_value(2.0), run_time=3.0, rate_func=linear)

        self.step("<g>Magnetic lenses</g> focus the beam\ninto a spot only a few nanometres\nwide on the sample")
        self.play(FadeIn(P["cond"]), FadeIn(P["obj"]), FadeIn(P["samp"]), FadeIn(L["cond"]), FadeIn(L["obj"]), FadeIn(L["samp"]),
                  ph.animate.increment_value(1.0), run_time=1.5, rate_func=linear)
        self.play(ph.animate.increment_value(2.0), run_time=3.0, rate_func=linear)

        self.step("The whole column is under <g>vacuum</g>;\na <e>detector</e> beside the sample\ncollects the electrons that come out")
        vac = T("vacuum", 22, GREY_B, BOLD).next_to(P["chamber"], DOWN, buff=0.1).align_to(P["chamber"], LEFT)
        self.play(Create(P["chamber"]), FadeIn(vac), FadeIn(P["det"]), FadeIn(L["det"]), ph.animate.increment_value(1.0), run_time=1.5, rate_func=linear)
        self.play(ph.animate.increment_value(2.4), run_time=3.6, rate_func=linear)

        # 4 scanning
        self.step("<v>Scan coils</v> sweep the spot line\nby line. Each point's signal becomes\none <g>pixel</g>: the image builds up")
        e_dots.clear_updaters()
        col = VGroup(P["chamber"], P["gun"], P["anode"], P["cond"], P["scan"], P["obj"], P["samp"], P["det"])
        self.play(FadeOut(e_dots), FadeOut(P["beam"]), FadeOut(VGroup(*L.values())), FadeOut(vac), run_time=0.4)
        self.play(col.animate.scale(0.62).move_to([-2.95, 1.0, 0]), run_time=0.7)
        mon = RoundedRectangle(width=5.0, height=3.6, corner_radius=0.15, fill_color="#111", fill_opacity=1, stroke_color=GREY_B, stroke_width=4).move_to([1.75, 1.2, 0])
        mon_l = T("image on screen", 22, GREY_B, BOLD).next_to(mon, DOWN, buff=0.12)
        img = micrograph(width=4.6, height=3.2, n=22, seed=12, center=mon.get_center())
        pix = pixel_grid(img, 4.6, 3.2, 38, 26)
        self.play(FadeIn(mon), FadeIn(mon_l), run_time=0.4)
        self.add(pix)
        prog = ValueTracker(0)
        st = P["samp"][0]
        ob = P["obj"]

        def spot():
            p = prog.get_value() * 26 * 38
            c = p % 38
            x = st.get_left()[0] + 0.1 + (st.width - 0.2) * c / 38
            return VGroup(Line(ob.get_center(), [x, st.get_top()[1], 0], stroke_color=BEAM, stroke_width=3),
                          Dot([x, st.get_top()[1], 0], radius=0.06, color=WHITE))

        def reveal(m, al):
            n = int(al * len(pix))
            for i, px in enumerate(pix):
                px.set_fill(opacity=1 if i < n else 0)

        sp = always_redraw(spot)
        self.add(sp)
        self.sfx("scan", -16)
        self.play(prog.animate.set_value(1), UpdateFromAlphaFunc(pix, reveal), run_time=4.5, rate_func=linear)
        sp.clear_updaters()
        self.play(FadeIn(img), FadeOut(sp), run_time=0.6)
        self.remove(pix)
        self.clear_stage()

        # 5 wavelength
        self.step("Electrons have a far shorter\n<c>wavelength</c> than light, so the SEM\nreaches <g>~1 nm</g> resolution")
        r1 = T("visible light: λ ≈ 400–700 nm", 26, "#F7DC6F", BOLD).move_to(UP * 3.75)
        w1 = wave(7.2, 2.4, 0.55, "#F7DC6F", 2.75)
        r2 = T("electrons at 10 kV: λ ≈ 0.012 nm (not to scale)", 26, BEAM, BOLD).move_to(UP * 1.4)
        fitw(r2, 8.2)
        w2 = wave(7.2, 0.16, 0.3, BEAM, 0.55)
        big = T("~1 nm", 96, GOLD, HEAVY).move_to(DOWN * 1.25)
        note = T("with a field-emission gun · large depth of field", 22, GREY_B, BOLD).next_to(big, DOWN, buff=0.1)
        self.play(FadeIn(r1), Create(w1), run_time=1.0)
        self.play(FadeIn(r2), Create(w2), run_time=1.0)
        self.sfx("ding", -18)
        self.play(FadeIn(big, scale=1.3), FadeIn(note), run_time=0.7)

        self.takeaway("The SEM is the workhorse\nof materials microscopy:\nsharp, 3D-looking images\nfrom mm down to nm.")
        self.end_card()


# ==================================================================================================== 3. SE vs BSE
class SEvsBSE(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 3, "SE vs BSE", "Two signals, two kinds of contrast"
    QUESTION = "Same spot.\nTwo different images."
    SOURCES = [GOLDSTEIN, "H. Reuter, backscatter coefficient fit, Proc. 6th ICXOM (1972)", "L. Reimer, Scanning Electron Microscopy, 2nd ed., Springer (1998)"]

    def construct(self):
        self.setup_series(6)
        a = micrograph(width=3.6, height=3.6, n=14, seed=7, center=LEFT * 2.0)
        for c in a[0]:
            c.set_fill("#8E9196")
        a[2].set_stroke(WHITE, 6)
        b = micrograph(width=3.6, height=3.6, n=14, seed=7, center=RIGHT * 2.0)
        for i, c in enumerate(b[0]):
            c.set_fill("#E8E8E8" if i % 3 == 0 else "#5D6166")
        b[2].set_stroke("#3A3A3A", 1)
        self.hook(VGroup(a, b))

        # 1 interaction volume
        sy = 3.3
        self.step("Inside the sample, beam electrons\nscatter in a pear-shaped\n<g>interaction volume</g>, ~1 µm deep")
        mat = Rectangle(width=8.6, height=5.55, fill_color="#34495E", fill_opacity=1, stroke_width=0).move_to([0, sy - 2.775, 0])
        surf = Line([-4.3, sy, 0], [4.3, sy, 0], stroke_color=WHITE, stroke_width=4)
        inb = Polygon([-0.25, 4.15, 0], [0.25, 4.15, 0], [0.02, sy, 0], [-0.02, sy, 0], fill_color=BEAM, fill_opacity=0.6, stroke_width=0)
        walks = random_walks(70, [0, sy, 0], sy, scale=1.55, seed=7)
        traj = VGroup(*[VMobject(stroke_color=BSE_C if esc else BEAM, stroke_width=2, stroke_opacity=0.85).set_points_as_corners(p) for p, esc in walks])
        pear = ParametricFunction(lambda u: np.array([1.6 * np.sin(u) * (0.55 + 0.45 * np.sin(u / 2)), sy - 2.3 * (1 - np.cos(u)) / 2 - 0.15 * np.sin(u), 0]),
                                  t_range=[0, TAU], stroke_color=GOLD, stroke_width=4)
        um = VGroup(Line([3.3, sy, 0], [3.3, sy - 2.3, 0]), Line([3.15, sy, 0], [3.45, sy, 0]), Line([3.15, sy - 2.3, 0], [3.45, sy - 2.3, 0])).set_stroke(WHITE, 4)
        um_l = T("~1 µm", 26, WHITE, BOLD).next_to(um, LEFT, buff=0.15)
        iv = pill("interaction volume", GOLD, 24).move_to([0, sy - 3.05, 0])
        self.play(FadeIn(mat), Create(surf), FadeIn(inb), run_time=0.6)
        self.play(LaggedStart(*[Create(t) for t in traj], lag_ratio=0.03), run_time=3.0)
        self.play(Create(pear), FadeIn(iv), FadeIn(um), FadeIn(um_l), run_time=0.9)

        # 2 SE depth
        self.step("<e>Secondary electrons</e> are slow and weak:\nonly those made in the <e>top few nm</e>\ncan escape")
        band = Rectangle(width=3.6, height=0.13, fill_color=SE_C, fill_opacity=0.95, stroke_width=0).move_to([0, sy - 0.065, 0])
        arcs = VGroup(*[CurvedArrow([x, sy, 0], [x * 2.6, sy + 0.75, 0], color=SE_C, stroke_width=5) for x in (-0.45, 0.45)])
        lab = pill("SE: top few nm", SE_C, 22).move_to([-2.8, 3.8, 0])
        self.play(FadeIn(band), *[Create(x) for x in arcs], FadeIn(lab), run_time=0.9)
        self.clear_stage()

        # 3 topography
        self.step("So SE images show <e>topography</e>:\nslopes and edges release more SE\nand look <e>bright</e>")
        xs = np.linspace(-4.2, 4.2, 420)
        prof = lambda x: 0.9 * np.exp(-((x + 0.6) / 0.9) ** 2) + 0.5 * (np.tanh((x - 2.4) * 6) + 1) / 2
        slope = lambda x: (prof(x + 1e-3) - prof(x - 1e-3)) / 2e-3
        sig = lambda x: 1 / np.cos(np.arctan(slope(x))) + 0.9 * np.exp(-((x - 2.4) / 0.12) ** 2)
        py = -0.9
        pf = Polygon(*[np.array([x, py + prof(x), 0]) for x in xs[::4]], [4.2, py - 0.9, 0], [-4.2, py - 0.9, 0], fill_color="#34495E", fill_opacity=1,
                     stroke_color=WHITE, stroke_width=3)
        ax = Axes(x_range=[-4.2, 4.2, 1], y_range=[0, 3.2, 1], x_length=8.4, y_length=1.8, tips=False,
                  axis_config={"color": GREY_C, "include_ticks": False}).move_to(UP * 2.95)
        sl = T("SE signal", 22, SE_C, BOLD).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        xp = ValueTracker(-4.15)
        trace = always_redraw(lambda: ax.plot(sig, x_range=[-4.15, max(-4.1, xp.get_value()), 0.02], color=SE_C, stroke_width=5))
        probe = always_redraw(lambda: VGroup(Line([xp.get_value(), 1.9, 0], [xp.get_value(), py + prof(xp.get_value()), 0], stroke_color=BEAM, stroke_width=4),
                                             Dot([xp.get_value(), py + prof(xp.get_value()), 0], radius=0.07, color=WHITE)))
        strip = VGroup(*[Rectangle(width=8.4 / 105, height=0.4, stroke_width=0, fill_opacity=1,
                                   fill_color=interpolate_color(ManimColor("#222"), ManimColor("#F2F2F2"), np.clip((sig(x) - 1) / 1.2, 0, 1)))
                         .move_to([x, -2.0, 0]) for x in np.linspace(-4.15, 4.15, 105)])
        strip_l = T("SE image of this line", 20, GREY_B, BOLD).next_to(strip, UP, buff=0.06).align_to(strip, LEFT)
        self.play(FadeIn(pf), Create(ax), FadeIn(sl), run_time=0.7)
        self.add(trace, probe)
        self.sfx("scan", -16)
        self.play(xp.animate.set_value(4.15), run_time=3.4, rate_func=linear)
        self.play(FadeIn(strip), FadeIn(strip_l), run_time=0.6)
        self.clear_stage()

        # 4 BSE physics
        self.step("<k>Backscattered electrons</k> are beam\nelectrons bounced back by nuclei.\nHeavy nuclei bounce <k>many more</k>")
        rng = np.random.default_rng(4)

        def atom(r, c, name):
            return VGroup(Circle(1.15, stroke_color=GREY_C, stroke_width=2, stroke_opacity=0.6).move_to(c),
                          Circle(r, fill_color=RED_L, fill_opacity=1, stroke_width=0).move_to(c),
                          T(name, 24, WHITE, BOLD).move_to(c + DOWN * 2.55))

        la, ha = atom(0.12, np.array([-2.15, 1.7, 0]), "light: C (Z = 6)"), atom(0.4, np.array([2.15, 1.7, 0]), "heavy: Au (Z = 79)")

        def shots(at, nb, nt=9):
            c = at[1].get_center()
            g = VGroup()
            for k in range(nt):
                x0 = c[0] + rng.uniform(-0.85, 0.85)
                s, m = np.array([x0, c[1] + 2.3, 0]), np.array([x0 * 0.98 + c[0] * 0.02, c[1] + 0.1, 0])
                e = m + (np.array([rng.uniform(-1.3, 1.3), 2.0, 0]) if k < nb else np.array([rng.uniform(-0.7, 0.7), -1.7, 0]))
                g.add(VMobject(stroke_color=BSE_C if k < nb else BEAM, stroke_width=3).set_points_as_corners([s, m, e]))
            return g

        sl_, sh_ = shots(la, 1), shots(ha, 6)
        cnt = VGroup(pill("1 of 9 back", BSE_C, 22).move_to(la[2].get_center() + DOWN * 0.6), pill("6 of 9 back", BSE_C, 22).move_to(ha[2].get_center() + DOWN * 0.6))
        self.play(FadeIn(la), FadeIn(ha), run_time=0.6)
        self.play(LaggedStart(*[Create(s) for s in sl_], lag_ratio=0.15), LaggedStart(*[Create(s) for s in sh_], lag_ratio=0.15), run_time=2.4)
        self.play(FadeIn(cnt), run_time=0.5)
        self.clear_stage()

        # 5 BSE contrast
        self.step("So BSE images show <k>composition</k>:\nheavy elements look bright,\nlight elements look dark")
        eta = lambda Z: -0.0254 + 0.016 * Z - 1.86e-4 * Z ** 2 + 8.3e-7 * Z ** 3
        axz = Axes(x_range=[0, 85, 20], y_range=[0, 0.6, 0.2], x_length=6.8, y_length=2.4, tips=False,
                   axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": [20, 40, 60, 80]},
                   y_axis_config={"numbers_to_include": [0.2, 0.4]}).move_to([0.45, 2.75, 0])
        cz = axz.plot(eta, x_range=[3, 82], color=BSE_C, stroke_width=5)
        pts = VGroup(*[VGroup(Dot(axz.c2p(Z, eta(Z)), color=WHITE, radius=0.06), T(s, 20, WHITE, BOLD).next_to(axz.c2p(Z, eta(Z)), UL, buff=0.04))
                       for Z, s in ((6, "C"), (13, "Al"), (26, "Fe"), (79, "Au"))])
        xl = T("atomic number Z", 20, GREY_B, BOLD).next_to(axz, DOWN, buff=0.08)
        yl = T("fraction backscattered", 20, GREY_B, BOLD).rotate(PI / 2).next_to(axz, LEFT, buff=0.1)
        img = micrograph(width=4.6, height=2.6, n=20, seed=17, center=[-1.75, -0.75, 0])
        rr = np.random.default_rng(9)
        heavy = set(rr.choice(20, size=6, replace=False).tolist())
        for i, c in enumerate(img[0]):
            c.set_fill("#E8E8E8" if i in heavy else "#5D6166")
        img[2].set_stroke("#3A3A3A", 1)
        key = VGroup(VGroup(Square(0.35, fill_color="#E8E8E8", fill_opacity=1, stroke_width=0), T("heavy phase", 22, WHITE, BOLD)).arrange(RIGHT, buff=0.15),
                     VGroup(Square(0.35, fill_color="#5D6166", fill_opacity=1, stroke_width=0), T("light phase", 22, WHITE, BOLD)).arrange(RIGHT, buff=0.15)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([2.55, -0.75, 0])
        self.play(Create(axz), FadeIn(xl), FadeIn(yl), run_time=0.6)
        self.play(Create(cz), FadeIn(pts), run_time=1.2)
        self.play(FadeIn(img), FadeIn(key), run_time=0.8)
        self.clear_stage()

        # 6 comparison
        self.step("<e>SE</e> answers: what <e>shape</e> is it?\n<k>BSE</k> answers: what is it <k>made of</k>?")
        se = micrograph(width=4.0, height=4.8, n=14, seed=7, center=[-2.1, 0.75, 0])
        for c in se[0]:
            c.set_fill("#8E9196")
        se[2].set_stroke(WHITE, 6)
        bse = micrograph(width=4.0, height=4.8, n=14, seed=7, center=[2.1, 0.75, 0])
        for i, c in enumerate(bse[0]):
            c.set_fill("#E8E8E8" if i % 3 == 0 else "#5D6166")
        bse[2].set_stroke("#3A3A3A", 1)
        ls = VGroup(T("SE: topography", 26, SE_C, HEAVY).next_to(se, UP, buff=0.15), T("BSE: Z contrast", 26, BSE_C, HEAVY).next_to(bse, UP, buff=0.15))
        self.sfx("shutter", -16)
        self.play(FadeIn(se), FadeIn(bse), FadeIn(ls), run_time=0.8)

        self.takeaway("SE for surfaces, fractures\nand morphology.\nBSE for phases and\ncomposition contrast.")
        self.end_card()


# ==================================================================================================== 4. EDS
class EDS(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 4, "EDS", "Chemical analysis in the SEM"
    QUESTION = "Which elements\nare in my sample?"
    SOURCES = [GOLDSTEIN, "X-ray energies: NIST X-ray Transition Energies Database (SRD 128)"]

    def construct(self):
        self.setup_series(6)
        sym = VGroup(*[VGroup(RoundedRectangle(width=1.6, height=1.6, corner_radius=0.15, fill_color=c, fill_opacity=0.25, stroke_color=c, stroke_width=4),
                              T(s, 50, WHITE, HEAVY)) for s, c in (("Cr", GREEN_L), ("Fe", RED_L), ("Ni", BLUE_L))]).arrange(RIGHT, buff=0.45)
        for s in sym:
            s[1].move_to(s[0])
        self.hook(sym)

        ac = np.array([0.4, 1.0, 0])
        shells = VGroup(*[Circle(r, stroke_color=GREY_B, stroke_width=2).move_to(ac) for r in (0.9, 1.75, 2.6)])
        sl = VGroup(*[T(s, 24, GREY_B, BOLD).move_to(ac + RIGHT * r + UP * 0.28) for s, r in (("K", 0.9), ("L", 1.75), ("M", 2.6))])
        nuc = Circle(0.28, fill_color=RED_L, fill_opacity=1, stroke_width=0).move_to(ac)
        eK, eK2 = Dot(ac + LEFT * 0.9, radius=0.1, color=BEAM), Dot(ac + RIGHT * 0.9, radius=0.1, color=BEAM)
        eL = VGroup(*[Dot(ac + 1.75 * np.array([np.cos(t), np.sin(t), 0]), radius=0.1, color=BEAM) for t in np.linspace(0.3, TAU + 0.3, 8)[:-1]])
        inc = Dot(np.array([-3.8, 1.2, 0]), radius=0.11, color=WHITE)
        inc_l = T("beam electron", 22, WHITE, BOLD).next_to(inc, UP, buff=0.15).align_to([-4.15, 0, 0], LEFT)

        self.step("A beam electron knocks out an\nelectron from an <c>inner shell (K)</c>,\nleaving a hole")
        self.play(FadeIn(shells), FadeIn(sl), FadeIn(nuc), FadeIn(eK), FadeIn(eK2), FadeIn(eL), FadeIn(inc), FadeIn(inc_l), run_time=0.8)
        self.play(inc.animate.move_to(eK.get_center()), FadeOut(inc_l), run_time=0.9, rate_func=rush_into)
        hole = Circle(0.14, stroke_color=RED_L, stroke_width=3).move_to(eK.get_center())
        self.sfx("tick", -14)
        self.play(eK.animate.move_to([-3.6, -1.6, 0]).set_opacity(0.4), inc.animate.move_to([-1.6, -1.9, 0]), FadeIn(hole), run_time=0.8)

        self.step("An outer <c>L</c> electron drops into the hole\nand releases the energy difference\nas an <r>X-ray</r>")
        drop = eL[3]
        self.play(drop.animate.move_to(hole.get_center()), FadeOut(hole), run_time=0.8)
        wv = ParametricFunction(lambda u: ac + np.array([1.0 + u, 0.25 * np.sin(u * 9), 0]), t_range=[0, 2.9], color=XR_C, stroke_width=5).rotate(0.4, about_point=ac + RIGHT)
        xl = T("X-ray", 26, XR_C, HEAVY).next_to(wv.get_end(), UP, buff=0.1).shift(LEFT * 0.3)
        self.sfx("zap", -18)
        self.play(Create(wv), FadeIn(xl), run_time=0.9)
        self.clear_stage()

        self.step("Its energy is set by the two shells,\nso it is a <g>fingerprint</g>\nof the element")
        f = MathTex(r"E_{X\text{-ray}} = E_K - E_L", font_size=80, color=XR_C).move_to(UP * 3.3)
        fn = T("difference of the K and L binding energies", 22, GREY_B, BOLD).next_to(f, DOWN, buff=0.2)
        rows = VGroup()
        for el, e, c in (("Cr", "5.41 keV", GREEN_L), ("Fe", "6.40 keV", RED_L), ("Ni", "7.48 keV", BLUE_L)):
            box = RoundedRectangle(width=1.1, height=0.8, corner_radius=0.1, fill_color=c, fill_opacity=0.25, stroke_color=c, stroke_width=3)
            r = VGroup(VGroup(box, T(el, 30, WHITE, HEAVY).move_to(box)), T("Kα  =", 28, GREY_B, BOLD), T(e, 32, WHITE, HEAVY)).arrange(RIGHT, buff=0.35)
            rows.add(r)
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.2, 0])
        self.play(Write(f), FadeIn(fn), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.3), run_time=1.2)
        self.clear_stage()

        self.step("The EDS detector sorts X-rays by\nenergy: each <r>peak</r> is an element.\nHere, a stainless steel")
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 1.15, 0.5], x_length=8.2, y_length=4.6, tips=False,
                  axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": [0, 2, 4, 6, 8, 10]},
                  y_axis_config={"include_ticks": False}).move_to(UP * 1.3)
        lines = [(0.573, 0.12), (0.705, 0.28), (0.851, 0.06), (5.41, 0.36), (5.95, 0.06), (6.40, 1.0), (7.06, 0.15), (7.48, 0.13), (8.26, 0.03)]
        spec = lambda E: 0.04 * np.exp(-E / 4) * (E > 0.3) + sum(h * np.exp(-((E - e0) / (0.045 + 0.012 * e0)) ** 2) for e0, h in lines)
        Ep = ValueTracker(0.2)
        sm = always_redraw(lambda: ax.plot(spec, x_range=[0.2, max(0.25, Ep.get_value()), 0.01], color=XR_C, stroke_width=4))
        xlab = T("X-ray energy (keV)", 22, GREY_B, BOLD).next_to(ax, DOWN, buff=0.12)
        ylab = T("counts", 22, GREY_B, BOLD).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        self.play(Create(ax), FadeIn(xlab), FadeIn(ylab), run_time=0.6)
        self.add(sm)
        self.sfx("scan", -18)
        self.play(Ep.animate.set_value(9.8), run_time=2.8, rate_func=linear)
        sm.clear_updaters()
        pk = VGroup(T("Fe Kα", 26, WHITE, HEAVY).next_to(ax.c2p(6.4, 1.0), UP, buff=0.08),
                    T("Cr Kα", 26, WHITE, HEAVY).next_to(ax.c2p(5.41, 0.36), UP, buff=0.08).shift(LEFT * 0.35),
                    T("Ni Kα", 26, WHITE, HEAVY).next_to(ax.c2p(7.48, 0.13), UP, buff=0.08).shift(RIGHT * 0.35),
                    T("Fe, Cr L", 22, GREY_A, BOLD).next_to(ax.c2p(0.7, 0.28), UP, buff=0.08).shift(RIGHT * 0.35))
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in pk], lag_ratio=0.3), run_time=1.2)
        self.clear_stage()

        self.step("Scan the beam and you get <g>maps</g>:\nhere chromium is enriched\nalong the grain boundaries")
        maps = VGroup()
        for i, (el, c) in enumerate((("Fe", RED_L), ("Cr", GREEN_L), ("Ni", BLUE_L))):
            base = micrograph(width=2.6, height=3.4, n=12, seed=60, boundary_width=1)
            rngm = np.random.default_rng(70 + i)
            for cell in base[0]:
                cell.set_fill(interpolate_color(ManimColor("#000"), ManimColor(c), {0: 0.75, 1: 0.45, 2: 0.25}[i] + rngm.uniform(-0.07, 0.07)), opacity=1)
            base[2].set_stroke(c, width=3 if el == "Cr" else 0.8, opacity=0.95 if el == "Cr" else 0.3)
            maps.add(VGroup(T(el, 30, c, HEAVY), base).arrange(DOWN, buff=0.15))
        maps.arrange(RIGHT, buff=0.25).move_to(S0 + UP * 0.2)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in maps], lag_ratio=0.3), run_time=1.3)
        self.play(Indicate(maps[1][1][2], color=GREEN_L, scale_factor=1.0), run_time=1.0)
        self.clear_stage()

        self.step("Know the <g>limits</g>: EDS is quick and\nversatile, but it is not a trace\nor light-element technique")
        lims = VGroup()
        for icon, txt, c in (("≈0.1 wt%", "best detection limit", GOLD), ("≈1 µm", "spatial resolution", BEAM),
                             ("H · He · Li", "cannot be detected", XR_C)):
            chip = RoundedRectangle(width=2.6, height=0.95, corner_radius=0.15, fill_color=PANEL, fill_opacity=1, stroke_color=c, stroke_width=3)
            row = VGroup(VGroup(chip, T(icon, 28, c, HEAVY).move_to(chip)), fitw(T(txt, 26, WHITE, BOLD), 5.2)).arrange(RIGHT, buff=0.3)
            lims.add(row)
        lims.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(S0)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in lims], lag_ratio=0.35), run_time=1.4)

        self.takeaway("EDS tells you which\nelements are present\nand where they sit,\nin seconds.")
        self.end_card()


# ==================================================================================================== 5. EBSD
class EBSD(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 5, "EBSD", "Electron backscatter diffraction"
    QUESTION = "Every grain is a crystal.\nWhich way is it pointing?"
    SOURCES = ["A.J. Schwartz et al. (eds.), Electron Backscatter Diffraction in Materials Science, Springer (2009)", GOLDSTEIN]

    def construct(self):
        self.setup_series(5)
        mg = micrograph(width=6.4, height=3.8, n=26, seed=33)
        for c, k in zip(mg[0], ipf_colors(26)):
            c.set_fill(k)
        self.hook(mg)

        self.step("Tilt the sample to <g>70°</g> so that\nbackscattered electrons fly towards\na <t>phosphor screen</t>")
        pv = np.array([-1.3, 0.6, 0])
        s = 1.35
        tilted = Rectangle(width=3.2 * s, height=0.25, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(pv).rotate(-70 * DEGREES)
        beam = Line(pv + UP * 3.45, pv, stroke_color=BEAM, stroke_width=6)
        scr = Line(pv + np.array([2.6 * s, 1.6 * s, 0]), pv + np.array([2.6 * s, -1.0 * s, 0]), stroke_color=TEAL, stroke_width=10)
        cone = Polygon(pv, pv + np.array([2.6 * s, 1.4 * s, 0]), pv + np.array([2.6 * s, -0.8 * s, 0]), fill_color=BSE_C, fill_opacity=0.25, stroke_width=0)
        labs = VGroup(T("electron beam", 22, BEAM, BOLD).next_to(beam.get_top(), RIGHT, buff=0.2).shift(DOWN * 0.3),
                      T("sample tilted 70°", 22, WHITE, BOLD).next_to(tilted, DOWN, buff=0.15),
                      T("phosphor screen", 22, TEAL, BOLD).next_to(scr, DOWN, buff=0.15))
        self.play(FadeIn(tilted), Create(beam), FadeIn(labs[:2]), run_time=0.9)
        self.play(FadeIn(cone), Create(scr), FadeIn(labs[2]), run_time=0.9)
        self.clear_stage()

        self.step("The electrons <t>diffract</t> on the crystal\nplanes and draw bands on the screen:\na <t>Kikuchi pattern</t>")
        kd = kikuchi_disc(S0 + UP * 0.25, r=2.7)
        kl = T("Kikuchi pattern", 26, TEAL, HEAVY).next_to(kd, DOWN, buff=0.15)
        self.sfx("shutter", -16)
        self.play(FadeIn(kd[0]), FadeIn(kd[1]), LaggedStart(*[Create(e) for e in kd[2]], lag_ratio=0.04), FadeIn(kl), run_time=1.8)

        self.step("Software indexes the bands and\ncomputes the crystal's <g>orientation</g>\nat that exact point")
        self.play(VGroup(kd, kl).animate.scale(0.6).move_to([-2.4, 1.2, 0]), run_time=0.7)
        arr = Arrow([-0.6, 1.2, 0], [0.6, 1.2, 0], color=GOLD, stroke_width=6)
        uc = unit_cell(0, phi=0.9, tilt=0.5, size=1.9, center=[2.4, 1.3, 0], atom_r=0.17)
        eu = T("orientation (φ₁, Φ, φ₂)", 22, GOLD, BOLD).move_to([2.4, -0.9, 0])
        self.play(GrowArrow(arr), run_time=0.4)
        self.sfx("beep", -20)
        self.play(FadeIn(uc, scale=0.6), FadeIn(eu), run_time=0.8)
        self.play(Rotate(uc, angle=0.6, axis=UP), run_time=1.2)
        self.clear_stage()

        self.step("Repeat point by point across the\nsurface: an <g>orientation map</g>.\nColour = crystal direction")
        ipf = micrograph(width=6.0, height=5.2, n=36, seed=33, center=[-1.1, 0.95, 0], boundary_width=1.5)
        self.play(FadeIn(ipf), run_time=0.4)
        self.sfx("scan", -18)
        self.play(LaggedStart(*[c.animate.set_fill(k) for c, k in zip(ipf[0], ipf_colors(36))], lag_ratio=0.03), run_time=2.4)
        tri = ipf_triangle([3.15, 1.6, 0], 0.62)
        tl = T("colour key", 20, GREY_B, BOLD).next_to(tri, DOWN, buff=0.25)
        self.play(FadeIn(tri), FadeIn(tl), run_time=0.6)

        self.step("From one map: <g>grain size</g>, <g>texture</g>,\n<g>grain boundary</g> types, phases\nand local strain")
        self.play(ipf[2].animate.set_stroke(BLACK, 4), run_time=0.8)
        chips = VGroup(*[pill(t, GOLD, 20) for t in ("grain size", "texture", "boundaries", "phases", "strain")])
        chips.arrange_in_grid(rows=5, cols=1, buff=0.12, col_alignments="l").move_to([3.15, -0.6, 0])
        self.play(FadeOut(tl), tri.animate.shift(UP * 0.7), LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in chips], lag_ratio=0.2), run_time=1.2)

        self.takeaway("EBSD maps how every\ngrain is oriented:\nthe crystallography\nbehind the microstructure.")
        self.end_card()


# ==================================================================================================== 6. TEM
class TEM(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 6, "TEM", "The transmission electron microscope"
    QUESTION = "What if electrons go\nthrough the sample?"
    SOURCES = ["D.B. Williams & C.B. Carter, Transmission Electron Microscopy, 2nd ed., Springer (2009)",
               "J.W. Edington, Practical Electron Microscopy in Materials Science, Macmillan (1976)"]

    def construct(self):
        self.setup_series(5)
        foil = Rectangle(width=5.0, height=0.12, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        arrows = VGroup(*[Arrow(UP * 1.4 + RIGHT * x, DOWN * 1.4 + RIGHT * x, buff=0, color=BEAM, stroke_width=4) for x in np.linspace(-1.8, 1.8, 7)])
        self.hook(VGroup(arrows, foil))

        # 1 column
        self.step("In a TEM, electrons at <g>100–300 kV</g>\npass <c>through</c> the sample; lenses\nbelow it form the image")
        cx = -2.0
        gun = Polygon([cx - 0.5, 4.0, 0], [cx + 0.5, 4.0, 0], [cx + 0.35, 3.45, 0], [cx - 0.35, 3.45, 0], fill_color=METAL, fill_opacity=1, stroke_width=0)
        cond = lens_pair(0.25, 2.75, x=cx)
        spec = Rectangle(width=1.6, height=0.07, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to([cx, 1.9, 0])
        objl = lens_pair(0.2, 1.3, w=1.2, h=0.7, x=cx)
        proj = VGroup(lens_pair(0.25, 0.2, x=cx), lens_pair(0.25, -0.6, x=cx))
        screen = Rectangle(width=2.6, height=0.18, fill_color=GREEN_L, fill_opacity=0.9, stroke_width=0).move_to([cx, -1.6, 0])
        beam = Polygon([cx - 0.08, 3.45, 0], [cx + 0.08, 3.45, 0], [cx + 0.35, 2.75, 0], [cx + 0.45, 1.9, 0], [cx + 0.05, 1.0, 0], [cx + 0.3, 0.2, 0],
                       [cx + 0.15, -0.6, 0], [cx + 1.2, -1.5, 0], [cx - 1.2, -1.5, 0], [cx - 0.15, -0.6, 0], [cx - 0.3, 0.2, 0], [cx - 0.05, 1.0, 0],
                       [cx - 0.45, 1.9, 0], [cx - 0.35, 2.75, 0], fill_color=BEAM, fill_opacity=0.3, stroke_color=BEAM, stroke_width=1.5)
        x0, x1 = cx + 1.0, cx + 2.3
        labs = VGroup(leader_label("electron gun, 100–300 kV", 3.72, cx + 0.6, x1, GOLD), leader_label("condenser lens", 2.75, x0, x1),
                      leader_label("thin specimen (~100 nm)", 1.9, cx + 0.9, x1, GOLD), leader_label("objective lens", 1.3, cx + 1.25, x1),
                      leader_label("projector lenses", -0.2, x0, x1), leader_label("screen / camera", -1.6, cx + 1.35, x1, GREEN_L))
        for lb in labs:
            fitw(lb, 4.2 + (x1 - x0))
        col = VGroup(gun, cond, spec, objl, proj, screen)
        self.play(FadeIn(col), FadeIn(beam), LaggedStart(*[FadeIn(l) for l in labs], lag_ratio=0.15), run_time=1.6)
        self.sfx("zap", -20)
        self.wait(1.0)
        self.clear_stage()

        # 2 thin
        self.step("The catch: the sample must be a foil\nonly <g>~100 nm</g> thick, about 700 times\nthinner than a human hair")
        hair = Rectangle(width=8.2, height=3.0, fill_color="#6E4B2A", fill_opacity=0.7, stroke_width=0).move_to([0, 2.0, 0])
        hl = T("human hair ≈ 70 µm", 26, WHITE, BOLD).move_to(hair)
        thin = Rectangle(width=8.2, height=0.03, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to([0, -0.6, 0])
        tl = T("TEM foil ≈ 0.1 µm, at the same scale", 26, GOLD, BOLD).next_to(thin, DOWN, buff=0.25)
        self.play(FadeIn(hair), FadeIn(hl), run_time=0.6)
        self.play(FadeIn(thin), FadeIn(tl), run_time=0.6)
        self.clear_stage()

        # 3 bright field
        self.step("Inside the foil we see <g>dislocations</g>,\nfine <g>precipitates</g> and grain boundaries,\nfar below the SEM's reach")
        bg = Rectangle(width=8.2, height=5.6, fill_color="#9A9A96", fill_opacity=1, stroke_color=GREY_A, stroke_width=3).move_to(S0 + UP * 0.25)
        rng = np.random.default_rng(4)
        c0 = bg.get_center()
        disl = VGroup(*[VMobject(stroke_color="#2B2B2B", stroke_width=4).set_points_smoothly(
            [c0 + np.array([x0_, y0_, 0]) + np.array([0.45 * k, 0.25 * np.sin(k * 1.3 + i), 0]) for k in range(5)])
            for i in range(9) for x0_, y0_ in [(rng.uniform(-3.7, 1.7), rng.uniform(-2.4, 2.4))]])
        prec = VGroup(*[Ellipse(width=rng.uniform(0.15, 0.32), height=rng.uniform(0.08, 0.18), fill_color="#3A3A3A", fill_opacity=1, stroke_width=0)
                        .rotate(rng.uniform(0, PI)).move_to(c0 + np.array([rng.uniform(-3.8, 3.8), rng.uniform(-2.6, 2.6), 0])) for _ in range(40)])
        gb = Line(bg.get_corner(UL) + RIGHT * 2.6, bg.get_corner(DL) + RIGHT * 4.9, stroke_color="#4A4A4A", stroke_width=10)
        bar = VGroup(Line(ORIGIN, RIGHT * 1.4, stroke_color=BLACK, stroke_width=7), T("200 nm", 20, BLACK, BOLD).shift(UP * 0.25 + RIGHT * 0.7))
        bar.move_to(bg.get_corner(DR) + np.array([-1.1, 0.4, 0]))
        d_t = disl[2].point_from_proportion(0.5)
        p_t = prec[5].get_center()
        g_t = gb.point_from_proportion(0.35)
        cs = VGroup(callout("dislocation", d_t, d_t + UP * 0.8 + RIGHT * 0.3, GOLD), callout("precipitate", p_t, p_t + DOWN * 0.8 + RIGHT * 0.4, BLUE_L),
                    callout("grain boundary", g_t, g_t + RIGHT * 1.6, XR_C))
        for c_ in cs:
            p = c_[2]
            dx = min(0, 4.15 - p.get_right()[0]) + max(0, -4.15 - p.get_left()[0])
            p.shift(RIGHT * dx)
            c_[0].put_start_and_end_on(p.get_center(), c_[0].get_end())
        self.sfx("shutter", -16)
        self.play(FadeIn(bg), FadeIn(gb), Create(disl), FadeIn(prec), FadeIn(bar), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(c_) for c_ in cs], lag_ratio=0.35), run_time=1.2)
        self.clear_stage()

        # 4 HRTEM
        self.step("At high resolution (<g>HRTEM</g>) you see\nthe rows of atoms themselves: the best\ninstruments resolve below 0.1 nm")
        box = Rectangle(width=8.2, height=5.6, fill_color="#151515", fill_opacity=1, stroke_color=GREY_A, stroke_width=3).move_to(S0 + UP * 0.25)
        sp = 0.5
        lat = VGroup()
        for x in np.arange(-3.75, 3.8, sp):
            for y in np.arange(-2.55, 2.6, sp):
                p = box.get_center() + np.array([x, y, 0])
                lat.add(VGroup(Dot(p, radius=0.17, color=WHITE, fill_opacity=0.18), Dot(p, radius=0.1, color=WHITE, fill_opacity=0.9)))
        p1 = box.get_center() + np.array([-3.75 + 3 * sp, 2.55 - 0.0, 0]) + UP * 0.15
        br = VGroup(Line(p1, p1 + RIGHT * sp, stroke_color=GOLD, stroke_width=5), Line(p1 + DOWN * 0.1, p1 + UP * 0.1, stroke_color=GOLD, stroke_width=4),
                    Line(p1 + RIGHT * sp + DOWN * 0.1, p1 + RIGHT * sp + UP * 0.1, stroke_color=GOLD, stroke_width=4))
        brl = pill("≈ 0.2 nm", GOLD, 20).next_to(br, DOWN, buff=0.1)
        self.play(FadeIn(box), LaggedStart(*[FadeIn(d) for d in lat], lag_ratio=0.002), run_time=1.6)
        self.play(FadeIn(br), FadeIn(brl), run_time=0.5)
        self.clear_stage()

        # 5 diffraction
        self.step("Switch to <g>diffraction mode</g>: the spot\npattern reveals the crystal structure\nand orientation of a tiny area")
        disc = Circle(2.9, fill_color=BLACK, fill_opacity=1, stroke_color=GREY_B, stroke_width=3).move_to(S0 + UP * 0.25)
        spots = VGroup()
        for i in range(-5, 6):
            for j in range(-5, 6):
                p = np.array([i * 0.6, j * 0.6, 0])
                if (i + j) % 2 == 0 and np.linalg.norm(p) < 2.7:
                    r = 0.17 if (i, j) == (0, 0) else max(0.04, 0.11 * np.exp(-(i * i + j * j) / 30))
                    spots.add(Dot(disc.get_center() + p, radius=r, color=WHITE))
        c0_ = disc.get_center()
        cs = VGroup(callout("transmitted beam", c0_, c0_ + np.array([-2.2, 2.4, 0]), BEAM),
                    callout("diffracted beams", c0_ + np.array([1.2, 1.2, 0]), c0_ + np.array([2.4, 2.6, 0]), GOLD))
        self.play(FadeIn(disc), LaggedStart(*[GrowFromCenter(s_) for s_ in spots], lag_ratio=0.01), run_time=1.4)
        self.play(FadeIn(cs), run_time=0.6)

        self.takeaway("TEM reaches the atomic\nscale. The price: delicate\nsample preparation and\na very small area.")
        self.end_card()


# ==================================================================================================== 7. XRD
class XRD(LinkedInScene):
    NUM, TOPIC, TOPIC_LONG = 7, "XRD", "X-ray diffraction"
    QUESTION = "Which crystal structures\nare in my material?"
    SOURCES = ["B.D. Cullity & S.R. Stock, Elements of X-Ray Diffraction, 3rd ed., Pearson (2014)",
               "Peak positions (Cu Kα): ICDD Powder Diffraction File, α-Fe and γ-Fe reference patterns"]

    def construct(self):
        self.setup_series(6)
        base = Line(LEFT * 3.2, RIGHT * 3.2, stroke_color=GREY_B, stroke_width=3)
        peaks = VGroup(*[Line(RIGHT * x, RIGHT * x + UP * h, stroke_color=GOLD, stroke_width=8) for x, h in ((-2, 2.4), (-0.6, 1.0), (1.2, 1.6), (2.6, 0.7))])
        self.hook(VGroup(base, peaks))

        # 1 instrument
        self.step("An <r>X-ray tube</r> and a <c>detector</c> rotate\naround the sample, scanning\nthe angle <g>θ</g>")
        sc = np.array([0, -0.9, 0])
        th = ValueTracker(18)
        R = 3.5

        def dif():
            a = th.get_value() * DEGREES
            src, det = sc + R * np.array([-np.cos(a), np.sin(a), 0]), sc + R * np.array([np.cos(a), np.sin(a), 0])
            return VGroup(Line(src, sc, stroke_color=XR_C, stroke_width=5), DashedLine(sc, det, stroke_color=XR_C, stroke_width=5, dash_length=0.15),
                          Rectangle(width=1.1, height=0.6, fill_color=METAL, fill_opacity=1, stroke_color=XR_C, stroke_width=3).rotate(-a).move_to(src),
                          Rectangle(width=0.8, height=0.5, fill_color="#1F618D", fill_opacity=1, stroke_color=BEAM, stroke_width=3).rotate(a).move_to(det),
                          Arc(radius=1.1, start_angle=0, angle=a, arc_center=sc, color=GREY_B),
                          MathTex(r"\theta", font_size=40).move_to(sc + 1.5 * np.array([np.cos(a / 2), np.sin(a / 2), 0])))

        stg = Rectangle(width=2.0, height=0.3, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(sc + DOWN * 0.15)
        circ = DashedVMobject(Arc(radius=R, start_angle=0, angle=PI, arc_center=sc), num_dashes=50).set_stroke(GREY_D, 2)
        dm = always_redraw(dif)
        tags = VGroup(T("X-ray tube", 24, XR_C, BOLD).move_to([-3.0, 3.6, 0]), T("detector", 24, BEAM, BOLD).move_to([3.1, 3.6, 0]),
                      T("powder or solid sample", 22, GREY_B, BOLD).next_to(stg, DOWN, buff=0.2))
        self.play(FadeIn(stg), Create(circ), FadeIn(dm), FadeIn(tags), run_time=0.9)
        self.play(th.animate.set_value(55), run_time=2.4, rate_func=there_and_back_with_pause)
        self.clear_stage()

        # 2 path difference
        self.step("X-rays reflected from neighbouring\natomic planes travel an extra path\nof <g>2d sin θ</g>")
        d_sp = 1.05
        py = [2.3, 2.3 - d_sp, 2.3 - 2 * d_sp]
        atoms = VGroup(*[Dot([x, y, 0], radius=0.13, color="#9AA5B1") for y in py for x in np.arange(-3.4, 4.2, 0.8)])
        planes = VGroup(*[DashedLine([-3.8, y, 0], [4.2, y, 0], color=GREY_D, dash_length=0.1) for y in py])
        thb = ValueTracker(28)

        def rays():
            a = thb.get_value() * DEGREES
            din, dout = np.array([np.cos(a), -np.sin(a), 0]), np.array([np.cos(a), np.sin(a), 0])
            g = VGroup()
            for y in py[:2]:
                hit = np.array([0.0, y, 0])
                g.add(Line(hit - din * 3.4, hit, stroke_color=XR_C, stroke_width=4), Line(hit, hit + dout * 2.9, stroke_color=XR_C, stroke_width=4))
            h2 = np.array([0.0, py[1], 0])
            g.add(Line(h2 - din * d_sp * np.sin(a), h2, stroke_color=GOLD, stroke_width=9), Line(h2, h2 + dout * d_sp * np.sin(a), stroke_color=GOLD, stroke_width=9))
            return g

        rb = always_redraw(rays)
        brace = BraceBetweenPoints([-3.75, py[1], 0], [-3.75, py[0], 0], direction=LEFT, color=WHITE)
        dl = MathTex("d", font_size=42).next_to(brace, LEFT, buff=0.08)
        ex = pill("extra path = 2d sin θ", GOLD, 24).move_to([0, -0.75, 0])
        self.play(FadeIn(atoms), FadeIn(planes), GrowFromCenter(brace), FadeIn(dl), run_time=0.8)
        self.add(rb)
        self.play(thb.animate.set_value(38), run_time=2.0)
        self.play(FadeIn(ex), thb.animate.set_value(33), run_time=1.0)

        # 3 Bragg
        self.step("Only when that extra path is a whole\nnumber of wavelengths do the waves\nadd up: <g>Bragg's law</g>")
        f = MathTex(r"n\lambda", "=", r"2d\sin\theta", font_size=80).move_to([0, -1.75, 0])
        f[2].set_color(GOLD)
        self.sfx("ding", -18)
        self.play(Write(f), run_time=1.2)
        self.play(Circumscribe(f, color=GOLD), run_time=1.0)
        self.clear_stage()

        # 4 pattern
        self.step("Sweep the angle and record intensity:\npeaks appear where Bragg's law holds.\nThis is <g>ferrite</g> (BCC iron)")
        ax = Axes(x_range=[30, 90, 10], y_range=[0, 115, 50], x_length=8.0, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": list(range(30, 91, 10))},
                  y_axis_config={"include_ticks": False}).move_to([0.1, 1.0, 0])
        x2 = MathTex(r"2\theta\ (^\circ)", font_size=34, color=GREY_B).next_to(ax, DOWN, buff=0.08)
        cu = T("Cu Kα, λ = 0.154 nm", 22, GREY_B, BOLD).move_to(ax.get_corner(UL) + np.array([1.3, 0.3, 0]))
        fer = [(44.67, 100, "(110)"), (65.02, 14, "(200)"), (82.33, 26, "(211)")]
        aus = [(43.58, 100, "(111)"), (50.79, 46, "(200)"), (74.68, 26, "(220)")]
        prof = lambda pk: (lambda x: 2 + sum(hh * np.exp(-((x - p) / 0.35) ** 2) for p, hh, _ in pk))
        tw = ValueTracker(30)
        fm = always_redraw(lambda: ax.plot(prof(fer), x_range=[30, max(30.1, tw.get_value()), 0.05], color=GOLD, stroke_width=4))
        fl = VGroup(*[T(hk, 20, GOLD, BOLD).next_to(ax.c2p(p, hh + 2), UP, buff=0.06).shift(RIGHT * (0.38 if p < 45 else 0)) for p, hh, hk in fer])
        self.play(Create(ax), FadeIn(x2), FadeIn(cu), run_time=0.6)
        self.add(fm)
        self.sfx("scan", -18)
        self.play(tw.animate.set_value(90), run_time=2.8, rate_func=linear)
        fm.clear_updaters()
        self.play(FadeIn(fl), run_time=0.5)

        # 5 fingerprint
        self.step("<c>Austenite</c> (FCC iron) gives a different\nset of peaks. Every phase has its\nown <g>fingerprint</g>")
        am = ax.plot(prof(aus), x_range=[30, 90, 0.05], color=BLUE_L, stroke_width=4)
        al = VGroup(*[T(hk, 20, BLUE_L, BOLD).next_to(ax.c2p(p, hh + 2), UP, buff=0.06).shift(LEFT * (0.38 if p < 45 else 0)) for p, hh, hk in aus])
        key = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=GOLD, stroke_width=5), T("ferrite (BCC)", 22, GOLD, BOLD)).arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=BLUE_L, stroke_width=5), T("austenite (FCC)", 22, BLUE_L, BOLD)).arrange(RIGHT, buff=0.15)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(ax.c2p(80, 90))
        self.play(Create(am), FadeIn(al), FadeIn(key), run_time=1.6)
        self.clear_stage()

        # 6 shift & width
        self.step("Peak <g>shift</g> → lattice strain, residual stress.\nPeak <g>width</g> → crystallite size\n(Scherrer) and microstrain")
        ax2 = Axes(x_range=[42, 47, 1], y_range=[0, 1.15, 0.5], x_length=8.0, y_length=3.8, tips=False,
                   axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": [43, 44, 45, 46]},
                   y_axis_config={"include_ticks": False}).move_to([0.1, 1.5, 0])
        x2b = MathTex(r"2\theta\ (^\circ)", font_size=34, color=GREY_B).next_to(ax2, DOWN, buff=0.08)
        ref = DashedVMobject(ax2.plot(lambda x: np.exp(-((x - 44.67) / 0.18) ** 2), x_range=[42, 47, 0.01], color=GREY_B, stroke_width=3), num_dashes=80)
        refl = T("reference", 20, GREY_B, BOLD).next_to(ax2.c2p(44.67, 1.0), UP, buff=0.05).shift(LEFT * 0.7)
        c = ValueTracker(44.67)
        w = ValueTracker(0.18)
        live = always_redraw(lambda: ax2.plot(lambda x: (0.18 / w.get_value()) * np.exp(-((x - c.get_value()) / w.get_value()) ** 2),
                                              x_range=[42, 47, 0.01], color=GOLD, stroke_width=5))
        st = pill("stress → peak moves", GOLD, 22).move_to([0, -1.45, 0])
        sz = pill("tiny crystallites → peak broadens", GOLD, 22).move_to([0, -1.45, 0])
        self.play(Create(ax2), FadeIn(x2b), FadeIn(ref), FadeIn(refl), FadeIn(live), run_time=0.8)
        self.play(c.animate.set_value(45.2), FadeIn(st), run_time=1.6)
        self.play(c.animate.set_value(44.67), run_time=0.8)
        self.play(w.animate.set_value(0.55), FadeOut(st), FadeIn(sz), run_time=1.6)

        self.takeaway("XRD identifies phases\nand measures stress and\ncrystallite size, averaged\nover a large volume.")
        self.end_card()

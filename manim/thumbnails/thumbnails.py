"""Thumbnails for every Science Lantern video.

Long videos (1280x720):   manim -s --config_file landscape.cfg thumbnails.py <Scene>
Shorts covers (1080x1920): manim -s --config_file portrait.cfg  thumbnails.py <Scene>
render_all.sh renders everything into ../../thumbnails/.

Rules of thumb used here: 2-4 big words, one clear visual, high contrast, gold accent,
small logo, no tiny text.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
sys.path.insert(0, str(HERE.parent / "longform"))
sys.path.insert(0, str(HERE.parent / "scenes"))

from manim import *
from branding import logo_mark, GOLD, NAVY
from materials_draw import micrograph, dislocation_lattice
from lantern_mascot import Lantern
from flat_earth import globe, flat_disk, ship
from quantum_computers import bloch

FR = HERE / "frames"
RED_T = "#FF4D4D"
GREEN_T = "#2ECC71"
BLUE_T = "#5DADE2"


# ---------------------------------------------------------------- helpers
def pop(text, size, color=WHITE, stroke=14, arabic=False, weight=HEAVY):
    text = text.replace("&", "&amp;")
    t = MarkupText(text, font="Tajawal" if arabic else "Inter", font_size=size, color=color, weight=weight)
    t.set_stroke(BLACK, stroke, background=True)
    for m in t.family_members_with_points():
        m.joint_type = LineJointType.ROUND      # no miter spikes on W, M, V...
    return t


def fitw(m, w):
    return m.scale_to_fit_width(w) if m.width > w else m


def brand(h=0.9):
    m = logo_mark(h)
    t = MarkupText('<span letter_spacing="1800">THE SCIENCE LANTERN</span>', font="Inter", weight=HEAVY, font_size=24, color=WHITE)
    t.scale_to_fit_height(h * 0.22)
    return VGroup(m, t).arrange(RIGHT, buff=0.2)


def glow(color, r=3.0, center=ORIGIN, strength=0.35):
    return VGroup(*[Circle(r * k, fill_color=color, fill_opacity=strength * (1 - k) ** 1.5 + 0.02, stroke_width=0).move_to(center)
                    for k in np.linspace(0.15, 1.0, 9)])


def image(name, width=None, height=None):
    im = ImageMobject(str(FR / name))
    if width:
        im.scale_to_fit_width(width)
    if height:
        im.scale_to_fit_height(height)
    return im


def chip(text, color=GOLD, size=30, arabic=False):
    t = MarkupText(text.replace("&", "&amp;"), font="Tajawal" if arabic else "Inter", font_size=size, color=BLACK, weight=HEAVY)
    bg = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.3, corner_radius=0.15, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(bg, t.move_to(bg))


class Portrait(Scene):
    """9 x 16 frame. TITLE: list of (text, color). Override visual()."""
    TITLE = []
    ARABIC = False
    SUB = None
    ACCENT = GOLD

    def visual(self):
        return VGroup()

    def construct(self):
        self.add(glow(self.ACCENT, 7.0, UP * 0.5, 0.25))
        vis = self.visual()
        self.add(vis)
        lines = VGroup(*[pop(t, 120 if len(t) <= 8 else 96, c, arabic=self.ARABIC) for t, c in self.TITLE]).arrange(DOWN, buff=0.15)
        fitw(lines, 8.4)
        lines.move_to(UP * 5.6)
        if lines.get_top()[1] > 7.4:
            lines.shift(DOWN * (lines.get_top()[1] - 7.4))
        self.add(lines)
        if self.SUB:
            sub = fitw(pop(self.SUB, 56, GOLD, 10, arabic=self.ARABIC, weight=BOLD), 8.2).move_to(DOWN * 5.3)
            self.add(sub)
        self.add(brand(1.0).move_to(DOWN * 7.1))


class Landscape(Scene):
    """16:9 frame (14.22 x 8). Title on the left, visual on the right."""
    TITLE = []
    SUB = None
    ACCENT = GOLD

    def visual(self):
        return VGroup()

    def construct(self):
        self.add(glow(self.ACCENT, 5.5, RIGHT * 3.2, 0.3))
        self.add(self.visual())
        lines = VGroup(*[pop(t, 110 if len(t) <= 9 else 92, c, 12) for t, c in self.TITLE]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        fitw(lines, 7.2)
        lines.to_edge(LEFT, buff=0.55).shift(UP * 0.5)
        self.add(lines)
        if self.SUB:
            self.add(fitw(chip(self.SUB, size=30), 7.0).next_to(lines, DOWN, buff=0.35, aligned_edge=LEFT))
        self.add(brand(0.75).to_corner(DL, buff=0.35))


# ================================================================ LONG VIDEOS (this session)
class ThumbAlloy(Landscape):
    TITLE = [("INSIDE", WHITE), ("STEEL", GOLD)]
    SUB = "from centimeters to atoms"

    def visual(self):
        mg = micrograph(width=6.6, height=5.6, n=30, seed=8, pearlite_frac=0.35, spacing=0.06, center=RIGHT * 3.6)
        lens_c = RIGHT * 4.2 + DOWN * 0.4
        lat = dislocation_lattice(0.0, a=0.24, cols=17, rows=17, radius=0.085, center=lens_c, highlight=GOLD)
        inside = VGroup(*[d for d in lat if np.linalg.norm(d.get_center() - lens_c) < 1.75])
        disc = Circle(1.95, fill_color=NAVY, fill_opacity=1, stroke_color=GOLD, stroke_width=12).move_to(lens_c)
        handle = Line(lens_c + DL * 1.38, lens_c + DL * 2.6, stroke_color=GOLD, stroke_width=26)
        return VGroup(mg, handle, disc, inside)


class ThumbImaging(Landscape):
    TITLE = [("HOW WE SEE", WHITE), ("INSIDE", WHITE), ("METALS", GOLD)]
    SUB = "SEM · EDS · EBSD · XRD"
    ACCENT = BLUE_T

    def visual(self):
        c = RIGHT * 3.4 + DOWN * 0.2
        sample = Rectangle(width=6.0, height=2.0, fill_color="#34495E", fill_opacity=1, stroke_width=0).move_to(c + DOWN * 1.6)
        beam = Polygon(c + UP * 3.9 + LEFT * 0.5, c + UP * 3.9 + RIGHT * 0.5, c + DOWN * 0.6, fill_color=BLUE_T, fill_opacity=0.7, stroke_width=0)
        rng = np.random.default_rng(7)
        trajs = VGroup()
        for _ in range(40):
            p = c + DOWN * 0.6
            pts = [p.copy()]
            a = -PI / 2
            for k in range(22):
                a += rng.normal(0, 0.6)
                p = p + 0.13 * np.array([np.cos(a), np.sin(a), 0])
                if p[1] > c[1] - 0.6:
                    break
                pts.append(p.copy())
            if len(pts) > 2:
                trajs.add(VMobject(stroke_color=GOLD, stroke_width=2.5, stroke_opacity=0.85).set_points_as_corners(pts))
        halo = glow(GOLD, 1.6, c + DOWN * 1.4, 0.5)
        col = VGroup(*[Rectangle(width=0.7, height=0.4, fill_color="#B9770E", fill_opacity=1, stroke_width=0).move_to(c + UP * y + RIGHT * x)
                       for y in (2.6, 1.6) for x in (-0.75, 0.75)])
        return VGroup(sample, halo, trajs, beam, col)


class ThumbElectricity(Landscape):
    TITLE = [("ELECTRICITY", GOLD), ("FROM", WHITE), ("SCRATCH", WHITE)]
    SUB = "charge · current · resistance · capacitance"

    def visual(self):
        bolt = VMobject(fill_color=GOLD, fill_opacity=1, stroke_color=WHITE, stroke_width=6).set_points_as_corners(
            [[0.4, 2.9, 0], [-1.3, -0.2, 0], [0.1, -0.2, 0], [-0.6, -3.0, 0], [1.5, 0.7, 0], [0.1, 0.7, 0], [0.4, 2.9, 0]]).move_to(RIGHT * 3.6)
        g = glow(GOLD, 3.2, RIGHT * 3.6, 0.45)
        vir = MathTex("V = IR", font_size=90, color=WHITE).set_stroke(BLACK, 10, background=True).move_to(RIGHT * 4.9 + DOWN * 2.7)
        charges = VGroup(*[VGroup(Circle(0.32, fill_color=c, fill_opacity=1, stroke_color=WHITE, stroke_width=3), MathTex(s, font_size=44).set_color(WHITE))
                           for c, s in (("#E74C3C", "+"), ("#3498DB", "-"))])
        for ch in charges:
            ch[1].move_to(ch[0])
        charges[0].move_to(RIGHT * 1.4 + UP * 2.4); charges[1].move_to(RIGHT * 5.9 + UP * 2.2)
        return VGroup(g, bolt, vir, charges)


class ThumbFlatEarth(Landscape):
    TITLE = [("IS THE", WHITE), ("EARTH", WHITE), ("FLAT?", RED_T)]
    SUB = "the evidence + 4 myths"
    ACCENT = BLUE_T

    def visual(self):
        disk = flat_disk(4.6, 1.5).move_to(RIGHT * 1.9 + UP * 1.4)
        xmark = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_T, 18).scale(0.9).move_to(disk)
        g = globe(2.0).move_to(RIGHT * 4.6 + DOWN * 1.2)
        check = VMobject(stroke_color=GREEN_T, stroke_width=20).set_points_as_corners([[-0.5, 0, 0], [-0.1, -0.45, 0], [0.7, 0.55, 0]]).move_to(g.get_corner(UR) + LEFT * 0.4 + DOWN * 0.2)
        return VGroup(disk, xmark, glow(BLUE_T, 2.6, g.get_center(), 0.35), g, check)


class ThumbQuantumPhysics(Landscape):
    TITLE = [("QUANTUM", BLUE_T), ("PHYSICS,", WHITE), ("SIMPLY", GOLD)]
    SUB = "5 ideas, no equations needed"
    ACCENT = BLUE_T

    def visual(self):
        c = RIGHT * 3.6
        stripes = VGroup()
        for k in range(-6, 7):
            inten = np.cos(k * 0.55) ** 2 * np.exp(-(k / 4.5) ** 2)
            stripes.add(Rectangle(width=0.28, height=6.0, fill_color=BLUE_T, fill_opacity=0.15 + 0.85 * inten, stroke_width=0).move_to(c + RIGHT * k * 0.42))
        rng = np.random.default_rng(1)
        dots = VGroup(*[Dot(c + np.array([rng.normal(0, 1.6), rng.uniform(-2.8, 2.8), 0]), radius=0.04, color=WHITE) for _ in range(160)])
        wave = FunctionGraph(lambda x: 0.6 * np.sin(4 * x) * np.exp(-(x / 2.2) ** 2), x_range=[-3.2, 3.2], color=GOLD, stroke_width=10).move_to(c)
        return VGroup(glow(BLUE_T, 3.5, c, 0.3), stripes, dots, wave)


class ThumbQuantumComputers(Landscape):
    TITLE = [("QUANTUM", BLUE_T), ("COMPUTERS,", WHITE), ("SIMPLY", GOLD)]
    SUB = "bits vs qubits, myths busted"
    ACCENT = "#8E44AD"

    def visual(self):
        b = bloch(RIGHT * 3.8 + DOWN * 0.1, 2.6, 1.0, 0.8)
        b[2].set_stroke(width=16)
        for k in (3, 4):
            b[k].scale(1.6)
        return VGroup(glow(GOLD, 2.6, RIGHT * 3.8, 0.35), b)


class ThumbAlAndalus(Landscape):
    TITLE = [("AL-ANDALUS", GOLD), ("711 – 1492", WHITE)]
    SUB = "the full story"
    ACCENT = "#C0392B"

    def visual(self):
        im = image("andalus_crop.png", height=7.4).move_to(RIGHT * 3.7)
        border = Rectangle(width=im.width, height=im.height, stroke_color=GOLD, stroke_width=8).move_to(im)
        return Group(im, border)

    def construct(self):
        self.add(glow(self.ACCENT, 5.5, RIGHT * 3.2, 0.3))
        self.add(self.visual())
        lines = VGroup(*[pop(t, 110, c, 12) for t, c in self.TITLE]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fitw(lines, 6.4).to_edge(LEFT, buff=0.55).shift(UP * 0.5)
        self.add(lines, fitw(chip(self.SUB), 6.0).next_to(lines, DOWN, buff=0.35, aligned_edge=LEFT), brand(0.75).to_corner(DL, buff=0.35))


# ================================================================ SHORTS (this session)
class ThumbBirthday(Portrait):
    TITLE = [("23 PEOPLE", WHITE), ("50% CHANCE", GOLD)]
    SUB = "of a shared birthday"

    def visual(self):
        people = VGroup()
        for i in range(23):
            col = GOLD if i in (6, 16) else "#5DADE2"
            people.add(VGroup(Circle(0.24, fill_color=col, fill_opacity=1, stroke_width=0),
                              Arc(radius=0.4, start_angle=0, angle=PI, fill_color=col, fill_opacity=1, stroke_width=0).shift(DOWN * 0.48)))
        people.arrange_in_grid(rows=5, cols=5, buff=(0.55, 0.55)).move_to(DOWN * 0.2)
        link = ArcBetweenPoints(people[6].get_top(), people[16].get_top(), angle=-PI / 2.5, color=GOLD, stroke_width=10)
        return VGroup(people, link)


class ThumbWhatIfMoon(Portrait):
    TITLE = [("WHAT IF THE", WHITE), ("MOON", GOLD), ("VANISHED?", WHITE)]
    ACCENT = "#5DADE2"

    def visual(self):
        moon = VGroup(Circle(2.3, fill_color="#D5D8DC", fill_opacity=1, stroke_width=0),
                      *[Circle(r, fill_color="#B2BABB", fill_opacity=1, stroke_width=0).move_to(p) for r, p in ((0.45, [-0.7, 0.6, 0]), (0.3, [0.9, -0.3, 0]), (0.25, [-0.2, -1.2, 0]))]).move_to(UP * 0.8)
        fade = VGroup(*[Square(0.35, fill_color=NAVY, fill_opacity=1, stroke_width=0).move_to(moon.get_center() + np.array([x, y, 0]))
                        for x in np.arange(0.4, 2.6, 0.35) for y in np.arange(-2.4, 2.5, 0.35) if np.random.default_rng(int((x + 3) * 100 + y * 10)).random() < (x - 0.2) / 2.2])
        lan = Lantern(height=3.6).move_to(DOWN * 3.0 + RIGHT * 2.2)
        lan.eyes.become(lan._eyes("wide")); lan.mouth.become(lan._mouth("o"))
        return VGroup(glow(WHITE, 3.0, moon.get_center(), 0.2), moon, fade, lan)


class ThumbWhatIfMoonAR(ThumbWhatIfMoon):
    TITLE = [("ماذا لو", WHITE), ("اختفى القمر؟", GOLD)]
    ARABIC = True


def broken_bridge():
    D = 0.0
    towers = VGroup(*[Rectangle(width=0.3, height=4.0, fill_color="#5D6D7E", fill_opacity=1, stroke_width=0).move_to([x, D + 0.9, 0]) for x in (-2.3, 2.3)])
    cable = ParametricFunction(lambda u: np.array([u, D + 0.5 + 2.1 * (u / 2.3) ** 2, 0]), t_range=[-2.3, 2.3], color="#7F8C8D", stroke_width=6)
    deck_l = Line([-4.0, D, 0], [-0.2, D, 0], stroke_color="#A1887F", stroke_width=16)
    deck_r = Line([0.1, D - 0.1, 0], [3.6, D - 2.2, 0], stroke_color="#A1887F", stroke_width=16)
    water = Rectangle(width=9, height=3.5, fill_color="#1B4F72", fill_opacity=0.8, stroke_width=0).move_to([0, D - 3.3, 0])
    soldiers = VGroup()
    for i, x in enumerate(np.linspace(-3.6, -0.6, 7)):
        s = VGroup(Circle(0.11, fill_color=WHITE, fill_opacity=1, stroke_width=0), Line(DOWN * 0.11, DOWN * 0.45, stroke_width=5),
                   Line(DOWN * 0.45, DOWN * 0.75 + LEFT * 0.12, stroke_width=5), Line(DOWN * 0.45, DOWN * 0.75 + RIGHT * 0.12, stroke_width=5)).move_to([x, D + 0.45, 0])
        soldiers.add(s)
    snap = VGroup(*[Line(ORIGIN, 0.6 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=RED_T, stroke_width=8).shift([0, D, 0]) for a in np.linspace(0, TAU, 9)[:-1]])
    return VGroup(water, towers, cable, deck_l, deck_r, soldiers, snap)


class ThumbBridge(Portrait):
    TITLE = [("SOLDIERS", WHITE), ("BROKE", RED_T), ("THIS BRIDGE", WHITE)]
    SUB = "the physics of resonance"
    ACCENT = "#C0392B"

    def visual(self):
        return broken_bridge().scale(0.95).move_to(DOWN * 0.6)


class ThumbBridgeAR(ThumbBridge):
    TITLE = [("خطوات الجنود", WHITE), ("أسقطت الجسر", RED_T)]
    SUB = "فيزياء الرنين"
    ARABIC = True


class ThumbIbnAlHaytham(Portrait):
    TITLE = [("HOW DO", WHITE), ("WE SEE?", GOLD)]
    SUB = "Ibn al-Haytham · c. 965–1040"
    ACCENT = "#F5B041"

    def visual(self):
        name = pop("ابن الهيثم", 120, GOLD, arabic=True).move_to(UP * 2.6)
        room = Rectangle(width=4.4, height=4.0, fill_color="#111318", fill_opacity=1, stroke_color=GREY_B, stroke_width=8).move_to(RIGHT * 1.3 + DOWN * 1.6)
        hole = room.get_left() + UP * 0.2
        cb = room.get_left() + LEFT * 2.1 + DOWN * 1.0
        candle = VGroup(Rectangle(width=0.4, height=1.3, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(cb + UP * 0.65),
                        Ellipse(width=0.3, height=0.6, fill_color="#F5B041", fill_opacity=1, stroke_width=0).move_to(cb + UP * 1.6))
        wx = room.get_right()[0] - 0.1
        thr = lambda p: hole + (hole - p) * (wx - hole[0]) / (hole - p)[0]
        top, bot = cb + UP * 1.85, cb
        rays = VGroup(Line(top, thr(top), stroke_color=GOLD, stroke_width=6), Line(bot, thr(bot), stroke_color=GOLD, stroke_width=6))
        img = candle.copy().rotate(PI).scale(abs(thr(top)[1] - thr(bot)[1]) / 1.85).move_to((thr(top) + thr(bot)) / 2 + LEFT * 0.3)
        return VGroup(name, glow("#F5B041", 1.0, candle[1].get_center(), 0.6), room, candle, rays, img)


class ThumbAlKhwarizmi(Portrait):
    TITLE = [("ALGEBRA &", WHITE), ("ALGORITHMS", GOLD)]
    SUB = "al-Khwarizmi · Baghdad, c. 820"
    ACCENT = "#27AE60"

    def visual(self):
        name = pop("الخوارزمي", 120, GOLD, arabic=True).move_to(UP * 2.6)
        u = 0.62
        o = np.array([-2.5, 1.3, 0])
        X, F = 3 * u, 5 * u
        sq = Square(X, fill_color=BLUE_T, fill_opacity=0.85, stroke_color=WHITE, stroke_width=4).move_to(o + np.array([X / 2, -X / 2, 0]))
        r1 = Rectangle(width=F, height=X, fill_color=GREEN_T, fill_opacity=0.75, stroke_color=WHITE, stroke_width=4).move_to(o + np.array([X + F / 2, -X / 2, 0]))
        r2 = Rectangle(width=X, height=F, fill_color=GREEN_T, fill_opacity=0.75, stroke_color=WHITE, stroke_width=4).move_to(o + np.array([X / 2, -X - F / 2, 0]))
        cr = Square(F, fill_color=GOLD, fill_opacity=0.9, stroke_color=WHITE, stroke_width=4).move_to(o + np.array([X + F / 2, -X - F / 2, 0]))
        eq = MathTex("x^2+10x=39", font_size=96).set_stroke(BLACK, 10, background=True).move_to(DOWN * 4.25)
        return VGroup(name, sq, r1, r2, cr, eq)


class ThumbAlBiruni(Portrait):
    TITLE = [("HE MEASURED", WHITE), ("THE EARTH", GOLD)]
    SUB = "al-Biruni · from one mountain"
    ACCENT = "#5DADE2"

    def visual(self):
        name = pop("البيروني", 120, GOLD, arabic=True).move_to(UP * 3.0)
        oc, R = np.array([0, -3.4, 0]), 2.6
        e = globe(R).move_to(oc)
        top = oc + UP * (R + 1.5)
        th = np.arccos(R / (R + 1.5))
        T = oc + R * np.array([np.sin(th), np.cos(th), 0])
        mtn = Polygon(oc + R * np.array([-0.2, 0.98, 0]), top, oc + R * np.array([0.2, 0.98, 0]), fill_color="#7E5109", fill_opacity=1, stroke_width=0)
        sight = Line(top, T + (T - top) * 0.3, stroke_color=GOLD, stroke_width=10)
        res = pop("≈ 6,340 km", 84, WHITE).move_to(UP * 1.45)
        return VGroup(name, e, mtn, sight, res)


# ================================================================ EARLIER VIDEOS
class _FramePortrait(Portrait):
    IMG = None
    IMG_H = 8.0

    def visual(self):
        im = image(self.IMG, width=9.0)
        if im.height > self.IMG_H:
            im.scale_to_fit_height(self.IMG_H)
        im.move_to(DOWN * 0.3)
        return Group(im)

    def construct(self):
        self.add(glow(self.ACCENT, 7.0, UP * 0.5, 0.25))
        self.add(self.visual())
        top_shade = Rectangle(width=9, height=5.2, fill_color=BLACK, fill_opacity=0.55, stroke_width=0).move_to(UP * 5.4)
        bot_shade = Rectangle(width=9, height=3.6, fill_color=BLACK, fill_opacity=0.55, stroke_width=0).move_to(DOWN * 6.2)
        self.add(top_shade, bot_shade)
        lines = VGroup(*[pop(t, 120 if len(t) <= 8 else 96, c, arabic=self.ARABIC) for t, c in self.TITLE]).arrange(DOWN, buff=0.15)
        fitw(lines, 8.4).move_to(UP * 5.6)
        if lines.get_top()[1] > 7.4:
            lines.shift(DOWN * (lines.get_top()[1] - 7.4))
        self.add(lines)
        if self.SUB:
            self.add(fitw(pop(self.SUB, 56, GOLD, 10, arabic=self.ARABIC, weight=BOLD), 8.2).move_to(DOWN * 5.3))
        self.add(brand(1.0).move_to(DOWN * 7.1))


class ThumbMicrowaveAR(_FramePortrait):
    IMG = "microwave_crop.png"; ARABIC = True
    TITLE = [("كيف يعمل", WHITE), ("الميكروويف؟", GOLD)]


class ThumbPenicillinAR(_FramePortrait):
    IMG = "penicillin_crop.png"; ARABIC = True
    TITLE = [("عفنٌ", WHITE), ("أنقذ الملايين", GOLD)]
    SUB = "قصة البنسلين"


class ThumbPenicillinEN(_FramePortrait):
    IMG = "penicillin_crop.png"
    TITLE = [("THE MOLD", WHITE), ("THAT SAVED", WHITE), ("MILLIONS", GOLD)]
    SUB = "the penicillin story"


class ThumbAnts(_FramePortrait):
    IMG = "ants_crop.png"; ARABIC = True
    TITLE = [("هل يُصدر", WHITE), ("النمل أصواتًا؟", GOLD)]


class ThumbThermo(_FramePortrait):
    IMG = "thermo_crop.png"; ARABIC = True
    TITLE = [("حرارة الشمس", GOLD), ("مخزّنة في الملح", WHITE)]


class ThumbVenus(_FramePortrait):
    IMG = "venus_crop.png"
    TITLE = [("A DAY", WHITE), ("LONGER THAN", WHITE), ("A YEAR", GOLD)]
    SUB = "life on Venus time"


class ThumbBanana(_FramePortrait):
    IMG = "banana_crop.png"
    TITLE = [("YOUR BANANA", WHITE), ("IS RADIOACTIVE", GOLD)]
    SUB = "(and that's fine)"


class ThumbOctopus(_FramePortrait):
    IMG = "octopus_crop.png"; ACCENT = "#8E44AD"
    TITLE = [("3 HEARTS", GOLD), ("BLUE BLOOD", BLUE_T)]
    SUB = "meet the octopus"


class ThumbStainless(_FramePortrait):
    IMG = "stainless_crop.png"; ARABIC = True; ACCENT = BLUE_T
    TITLE = [("لماذا لا يصدأ", WHITE), ("الفولاذ المقاوم؟", GOLD)]


class ThumbLightning(_FramePortrait):
    IMG = "lightning_crop.png"; ACCENT = "#F4D03F"
    TITLE = [("STRUCK BY", WHITE), ("LIGHTNING", GOLD), ("7 TIMES", RED_T)]


class ThumbSkyBlueAR(Portrait):
    TITLE = [("لماذا السماء", WHITE), ("زرقاء؟", BLUE_T)]
    ARABIC = True
    ACCENT = BLUE_T

    def visual(self):
        sky = Rectangle(width=9, height=9, stroke_width=0).set_fill(color=["#1B4F72", "#5DADE2", "#AED6F1"], opacity=1).set_sheen_direction(DOWN).move_to(DOWN * 0.5)
        sun = VGroup(glow("#F4D03F", 1.8, ORIGIN, 0.6), Circle(0.7, fill_color="#F7DC6F", fill_opacity=1, stroke_width=0)).move_to(UP * 2.4 + LEFT * 2.6)
        rng = np.random.default_rng(3)
        scatter = VGroup(*[Arrow(p, p + 0.7 * np.array([np.cos(a), np.sin(a), 0]), buff=0, color="#1F3A93", stroke_width=6, max_tip_length_to_length_ratio=0.35)
                           for p, a in ((np.array([rng.uniform(-3.5, 3.5), rng.uniform(-3.5, 2.0), 0]), rng.uniform(0, TAU)) for _ in range(16))])
        mols = VGroup(*[Dot(a.get_start(), radius=0.12, color=WHITE) for a in scatter])
        return VGroup(sky, sun, scatter, mols)


class ThumbHoney(Portrait):
    TITLE = [("HONEY", GOLD), ("NEVER SPOILS", WHITE)]
    SUB = "3,000-year-old honey?"
    ACCENT = "#F39C12"

    def visual(self):
        pyr = Polygon([-4.0, -2.6, 0], [0.0, 2.2, 0], [4.0, -2.6, 0], fill_color="#7E5109", fill_opacity=0.55, stroke_width=0).shift(LEFT * 1.0)
        jar = VGroup(RoundedRectangle(width=3.0, height=3.4, corner_radius=0.5, fill_color="#F39C12", fill_opacity=0.95, stroke_color=WHITE, stroke_width=6),
                     RoundedRectangle(width=3.3, height=0.6, corner_radius=0.15, fill_color="#6E2C00", fill_opacity=1, stroke_width=0).shift(UP * 1.95),
                     Ellipse(width=0.6, height=1.6, fill_color=WHITE, fill_opacity=0.35, stroke_width=0).shift(LEFT * 0.9 + UP * 0.2)).move_to(RIGHT * 1.6 + DOWN * 1.2)
        return VGroup(pyr, glow("#F39C12", 2.6, jar.get_center(), 0.4), jar)


class ThumbCleopatra(Portrait):
    TITLE = [("CLEOPATRA", GOLD), ("vs THE MOON", WHITE), ("LANDING", WHITE)]
    SUB = "closer in time than you think"
    ACCENT = "#F4D03F"

    def visual(self):
        y = -0.6
        line = Line([-4.0, y, 0], [4.0, y, 0], stroke_color=GREY_B, stroke_width=6)
        pyr = Polygon([-4.0, y + 0.1, 0], [-3.2, y + 1.3, 0], [-2.4, y + 0.1, 0], fill_color="#B7950B", fill_opacity=1, stroke_width=0)
        crown = VGroup(Polygon([-0.5, 0, 0], [0.5, 0, 0], [0.6, 0.6, 0], [0.25, 0.3, 0], [0, 0.7, 0], [-0.25, 0.3, 0], [-0.6, 0.6, 0],
                               fill_color=GOLD, fill_opacity=1, stroke_width=0)).move_to([0.9, y + 0.55, 0])
        moon = Circle(0.6, fill_color="#D5D8DC", fill_opacity=1, stroke_width=0).move_to([3.3, y + 0.75, 0])
        yrs = VGroup(pop("2560 BC", 40, WHITE, 8, weight=BOLD).next_to(pyr, DOWN, buff=0.3), pop("30 BC", 40, GOLD, 8, weight=BOLD).next_to(crown, DOWN, buff=0.45),
                     pop("1969", 40, WHITE, 8, weight=BOLD).next_to(moon, DOWN, buff=0.3))
        gaps = VGroup(BraceBetweenPoints([-3.2, y - 1.3, 0], [0.9, y - 1.3, 0], direction=DOWN, color=RED_T),
                      BraceBetweenPoints([0.9, y - 1.3, 0], [3.3, y - 1.3, 0], direction=DOWN, color=GREEN_T))
        gl = VGroup(pop("~2,500 yrs", 38, RED_T, 8, weight=BOLD).next_to(gaps[0], DOWN, buff=0.15), pop("~2,000", 38, GREEN_T, 8, weight=BOLD).next_to(gaps[1], DOWN, buff=0.15))
        return VGroup(line, pyr, crown, moon, yrs, gaps, gl)


# ================================================================ AL-ANDALUS (enhanced edition)
class ThumbAndalusNew(Landscape):
    TITLE_LINES = [("AL-ANDALUS", GOLD), ("800 YEARS,", WHITE), ("ONE STORY", WHITE)]
    ARABIC = False

    def construct(self):
        from andalus import skyline, mezquita
        city = skyline()
        self.add(city)
        arches = mezquita(3, 0.72).move_to(RIGHT * 4.25 + UP * 0.2)
        self.add(glow(GOLD, 3.2, RIGHT * 4.25 + UP * 0.2, 0.35), arches)
        lines = VGroup(*[pop(t, 120 if i == 0 else 84, c, 12, arabic=self.ARABIC) for i, (t, c) in enumerate(self.TITLE_LINES)]).arrange(DOWN, aligned_edge=LEFT if not self.ARABIC else RIGHT, buff=0.12)
        fitw(lines, 6.2)
        lines.to_edge(LEFT, buff=0.55).shift(UP * 0.6)
        self.add(lines, fitw(chip("711 – 1492", size=34), 4.0).next_to(lines, DOWN, buff=0.35, aligned_edge=LEFT), brand(0.75).to_corner(DL, buff=0.35))


class ThumbAndalusNewAR(ThumbAndalusNew):
    TITLE_LINES = [("الأندلس", GOLD), ("ثمانمئة عام", WHITE), ("في قصة واحدة", WHITE)]
    ARABIC = True


class ThumbIbnAlHaythamAR(ThumbIbnAlHaytham):
    TITLE = [("كيف", WHITE), ("نرى؟", GOLD)]
    SUB = "رائد علم البصريات"
    ARABIC = True


class ThumbAlKhwarizmiAR(ThumbAlKhwarizmi):
    TITLE = [("الجبر", WHITE), ("والخوارزميات", GOLD)]
    SUB = "عالم من بغداد"
    ARABIC = True


class ThumbAlBiruniAR(ThumbAlBiruni):
    TITLE = [("قاس الأرض", WHITE), ("من جبل واحد", GOLD)]
    SUB = "خطأ أقل من واحد بالمئة"
    ARABIC = True

    def visual(self):
        g = super().visual()
        g[4].become(pop("6,340 km", 84, WHITE).move_to(g[4]))
        return g


# ================================================================ METALLURGY LECTURE SERIES
class _MetLectureThumb(Landscape):
    NUM = 1

    def construct(self):
        super().construct()
        tag = VGroup(chip(f"LECTURE {self.NUM:02d}", GOLD, 30),
                     MarkupText("METALLURGY &amp; MATERIALS SCIENCE", font="Inter", weight=HEAVY, font_size=26, color=WHITE)
                     ).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)
        self.add(tag)


class ThumbMet01(_MetLectureThumb):
    NUM = 1
    TITLE = [("WHY METALS", WHITE), ("BEND", GOLD)]
    SUB = "atoms & bonding"
    ACCENT = "#5DADE2"

    def visual(self):
        c = RIGHT * 3.7 + DOWN * 0.1
        sea = RoundedRectangle(width=6.2, height=5.0, corner_radius=0.4, fill_color="#5DADE2", fill_opacity=0.22, stroke_color="#5DADE2", stroke_width=5).move_to(c)
        g = VGroup(sea)
        for j in range(4):
            for i in range(5):
                p = c + np.array([-2.4 + 1.2 * i + (0.6 if j >= 2 else 0), -1.8 + 1.2 * j, 0])
                if abs(p[0] - c[0]) > 2.95:
                    continue
                g.add(Circle(0.38, fill_color="#F5B041", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(p),
                      MarkupText("+", font="Inter", weight=HEAVY, font_size=40, color=BLACK).move_to(p))
        rng = np.random.default_rng(5)
        for _ in range(55):
            g.add(Dot(c + np.array([rng.uniform(-2.9, 2.9), rng.uniform(-2.3, 2.3), 0]), radius=0.06, color=WHITE))
        slip = DashedLine(c + LEFT * 3.1, c + RIGHT * 3.1, color=GOLD, stroke_width=6, dash_length=0.2)
        sh = Arrow(c + LEFT * 0.9 + UP * 2.9, c + RIGHT * 1.6 + UP * 2.9, buff=0, color=GOLD, stroke_width=12)
        g.add(slip, sh)
        return g



# ================================================================ FUN SCIENCE (everyday, non-technical) EN / FR / AR
def _face(c, r, color, angry=False):
    c = np.array(c, float)
    g = VGroup(Circle(r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=4).move_to(c))
    for sx in (-1, 1):
        e = Circle(r * 0.2, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(c + np.array([sx * 0.32 * r, 0.22 * r, 0]))
        g.add(e, Dot(e.get_center() + DOWN * 0.04 * r, radius=r * 0.09, color=BLACK))
    if angry:
        g.add(Arc(radius=0.36 * r, start_angle=PI * 0.2, angle=PI * 0.6, stroke_color=BLACK, stroke_width=8).move_to(c + DOWN * 0.42 * r))
        g.add(*[Line(c + np.array([s * 0.55 * r, 0.62 * r, 0]), c + np.array([s * 0.12 * r, 0.45 * r, 0]), stroke_color=BLACK, stroke_width=8) for s in (-1, 1)])
    else:
        g.add(Arc(radius=0.36 * r, start_angle=PI * 1.2, angle=PI * 0.6, stroke_color=BLACK, stroke_width=8).move_to(c + DOWN * 0.3 * r))
    return g


class _FunThumb(Scene):
    TITLE = []
    SUB = ""
    ARABIC = False
    EP = "FUN SCIENCE · 01"

    def construct(self):
        s = -1 if self.ARABIC else 1          # mirror the layout for Arabic
        vx = 3.4 * s
        self.add(glow(GOLD, 5.0, RIGHT * vx, 0.28))
        # bent spoon
        sc = np.array([vx - 1.6, 0.2, 0])
        handle = RoundedRectangle(width=0.36, height=3.2, corner_radius=0.18, fill_color="#C0C6CC", fill_opacity=1, stroke_width=0)
        handle.move_to(sc + UP * 1.0).rotate(0.35, about_point=sc + DOWN * 0.5)
        bowl = Ellipse(width=1.3, height=1.8, fill_color="#C0C6CC", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(sc + DOWN * 1.2)
        # broken mug
        mc = np.array([vx + 1.5, -0.6, 0])
        pts = [[(-1.0, 1.1), (0.0, 1.1), (-0.25, 0.1), (-1.0, 0.35)], [(0.0, 1.1), (1.0, 1.1), (1.0, 0.0), (-0.25, 0.1)],
               [(-1.0, 0.35), (-0.25, 0.1), (-0.5, -1.1), (-1.0, -1.1)], [(-0.25, 0.1), (1.0, 0.0), (1.0, -1.1), (-0.5, -1.1)]]
        off = [(-0.35, 0.35, 0.3), (0.35, 0.4, -0.3), (-0.3, -0.1, 0.15), (0.3, -0.05, -0.1)]
        shards = VGroup(*[Polygon(*[mc + np.array([x, y, 0]) for x, y in p], fill_color="#F0E6D2", fill_opacity=1, stroke_color="#C9BFA8", stroke_width=3)
                          .shift(np.array([dx, dy, 0])).rotate(a) for p, (dx, dy, a) in zip(pts, off)])
        happy = _face(sc + np.array([0.2, 2.6, 0]), 0.55, "#F5B041")
        angry = _face(mc + np.array([0.0, 1.9, 0]), 0.55, "#A569BD", angry=True)
        vs = pop("VS", 64, GOLD, 10).move_to(np.array([vx, 2.2, 0]))
        self.add(handle, bowl, shards, happy, angry, vs)
        lines = VGroup(*[pop(t, 120, c, 12, arabic=self.ARABIC) for t, c in self.TITLE]).arrange(DOWN, aligned_edge=RIGHT if self.ARABIC else LEFT, buff=0.12)
        fitw(lines, 6.6)
        lines.to_edge(RIGHT if self.ARABIC else LEFT, buff=0.6).shift(UP * 0.55)
        sub = fitw(chip(self.SUB, size=32, arabic=self.ARABIC), 6.6).next_to(lines, DOWN, buff=0.4)
        sub.align_to(lines, RIGHT if self.ARABIC else LEFT)
        ep = chip(self.EP, GOLD, 26, arabic=self.ARABIC).to_corner(UR if self.ARABIC else UL, buff=0.45)
        self.add(lines, sub, ep, brand(0.75).to_corner(DR if self.ARABIC else DL, buff=0.35))


class ThumbFun01EN(_FunThumb):
    TITLE = [("SPOON", WHITE), ("vs MUG", GOLD)]
    SUB = "why one bends, one breaks"


class ThumbFun01FR(_FunThumb):
    TITLE = [("CUILLÈRE", WHITE), ("vs MUG", GOLD)]
    SUB = "l'une se plie, l'autre casse"
    EP = "SCIENCE FUN · 01"


class ThumbFun01AR(_FunThumb):
    TITLE = [("ملعقة", WHITE), ("ضدّ كوب", GOLD)]
    SUB = "لماذا تنحني الملعقة وينكسر الكوب؟"
    EP = "علوم ممتعة · 01"
    ARABIC = True


class ThumbMet02(_MetLectureThumb):
    NUM = 2
    TITLE = [("HOW ATOMS", WHITE), ("STACK", GOLD)]
    SUB = "crystal structures: BCC, FCC, HCP"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([3.7, -0.2, 0])
        th, ph, s = 0.55, 0.42, 3.4

        def P(p):
            x, y, z = np.array(p, float) - 0.5
            xr, yr = x * np.cos(th) - y * np.sin(th), x * np.sin(th) + y * np.cos(th)
            return c + s * np.array([xr, z * np.cos(ph) + yr * np.sin(ph), 0]), yr * np.cos(ph) - z * np.sin(ph)
        V = [np.array([i, j, k]) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
        E = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
        g = VGroup(*[Line(P(V[a])[0], P(V[b])[0], stroke_color=WHITE, stroke_width=5, stroke_opacity=0.8) for a, b in E])
        pts = [(v, "#AEB6BF") for v in V] + [(np.array(f), "#F5B041") for f in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5))]
        balls = []
        for v, col in pts:
            pt, d = P(v)
            b = VGroup(Circle(0.42, fill_color=col, fill_opacity=1, stroke_color=BLACK, stroke_width=3).move_to(pt),
                       Circle(0.14, fill_color=WHITE, fill_opacity=0.5, stroke_width=0).move_to(pt + np.array([-0.14, 0.14, 0])))
            balls.append((d, b))
        for d, b in sorted(balls, key=lambda x: -x[0]):
            g.add(b)
        g.add(Polygon(P([1, 0, 0])[0], P([0, 1, 0])[0], P([0, 0, 1])[0], fill_color=GOLD, fill_opacity=0.25, stroke_color=GOLD, stroke_width=6))
        return g


class _WorkshopThumb(_MetLectureThumb):
    LETTER = "A"

    def construct(self):
        Landscape.construct(self)
        tag = VGroup(chip(f"LECTURE {self.NUM:02d}", GOLD, 30), chip(f"WORKSHOP {self.NUM}{self.LETTER}", "#5DADE2", 30),
                     MarkupText("STEP BY STEP", font="Inter", weight=HEAVY, font_size=26, color=WHITE)).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.45)
        self.add(tag)


class ThumbMet02A(_WorkshopThumb):
    NUM, LETTER = 2, "A"
    TITLE = [("HOW MANY", WHITE), ("ATOMS?", GOLD)]
    SUB = "counting atoms in a unit cell"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([3.7, 0.3, 0])
        th, ph, s = 0.55, 0.42, 3.0

        def P(p):
            x, y, z = np.array(p, float) - 0.5
            xr, yr = x * np.cos(th) - y * np.sin(th), x * np.sin(th) + y * np.cos(th)
            return c + s * np.array([xr, z * np.cos(ph) + yr * np.sin(ph), 0]), yr * np.cos(ph) - z * np.sin(ph)
        V = [np.array([i, j, k]) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
        E = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
        g = VGroup(*[Line(P(V[a])[0], P(V[b])[0], stroke_color=WHITE, stroke_width=5, stroke_opacity=0.8) for a, b in E])
        pts = [(v, "#AEB6BF") for v in V] + [(np.array(f), "#F5B041") for f in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5))]
        items = []
        for v, col in pts:
            pt, d = P(v)
            items.append((d, VGroup(Circle(0.3, fill_color=col, fill_opacity=1, stroke_color=BLACK, stroke_width=3).move_to(pt),
                                    Circle(0.1, fill_color=WHITE, fill_opacity=0.5, stroke_width=0).move_to(pt + np.array([-0.1, 0.1, 0])))))
        for d, b in sorted(items, key=lambda x: -x[0]):
            g.add(b)
        eq = MathTex(r"8\cdot\tfrac18 + 6\cdot\tfrac12 = 4", font_size=64, color=GOLD).move_to(c + DOWN * 2.9)
        eq.set_stroke(BLACK, 8, background=True)
        g.add(eq)
        return g


class ThumbMet02B(_WorkshopThumb):
    NUM, LETTER = 2, "B"
    TITLE = [("a AND R", WHITE), ("MADE EASY", GOLD)]
    SUB = "relating cell size and atomic radius"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([3.7, 0.4, 0])
        a = 4.0
        sq = Square(a, stroke_color=WHITE, stroke_width=6).move_to(c)
        R = np.sqrt(2) * a / 4
        g = VGroup(*[Intersection(Circle(R).move_to(sq.get_corner(cn)), sq, fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
                     for cn in (DL, DR, UL, UR)])
        g.add(Circle(R, fill_color="#F5B041", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(c), sq)
        g.add(Line(sq.get_corner(DL), sq.get_corner(UR), stroke_color="#FF5A36", stroke_width=10))
        eq = MathTex(r"a\sqrt2 = 4R", font_size=72, color=GOLD).move_to(c + DOWN * 2.95)
        eq.set_stroke(BLACK, 8, background=True)
        g.add(eq)
        return g


class ThumbMet02C(_WorkshopThumb):
    NUM, LETTER = 2, "C"
    TITLE = [("PACKING", WHITE), ("FACTOR", GOLD)]
    SUB = "coordination number & APF, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([3.7, 0.25, 0])
        d = 1.15
        g = VGroup()
        for j in range(-2, 3):
            for i in range(-3, 4):
                p = c + d * np.array([i + 0.5 * j, j * np.sqrt(3) / 2, 0])
                r = np.hypot(i + 0.5 * j, j * np.sqrt(3) / 2)
                if r > 2.1:
                    continue
                col = "#F5B041" if r < 0.1 else ("#AEB6BF" if r < 1.1 else "#4A5560")
                g.add(Circle(d / 2 * 0.97, fill_color=col, fill_opacity=1, stroke_color=WHITE if r < 1.1 else GREY_D, stroke_width=3 if r < 1.1 else 1).move_to(p))
        eq = MathTex(r"\text{APF} = 0.74", font_size=80, color=GOLD).move_to(c + DOWN * 2.85)
        eq.set_stroke(BLACK, 8, background=True)
        g.add(eq)
        return g


class ThumbMet02D(_WorkshopThumb):
    NUM, LETTER = 2, "D"
    TITLE = [("DENSITY", WHITE), ("BY HAND", GOLD)]
    SUB = "from crystal structure to g/cm³"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([3.7, 0.3, 0])
        rho = MathTex(r"\rho = \frac{n\,A}{V_C\,N_A}", font_size=110, color=GOLD).move_to(c + UP * 0.9)
        box = SurroundingRectangle(rho, color=GOLD, buff=0.3, corner_radius=0.15, stroke_width=6)
        cu = MathTex(r"\text{Cu} = 8.90\ \text{g/cm}^3", font_size=72, color=WHITE).move_to(c + DOWN * 1.9)
        for m in (rho, cu):
            m.set_stroke(BLACK, 8, background=True)
        return VGroup(box, rho, cu)


def _mini_cube(c, s, th=-2.0, ph=0.42):
    def sp(p):
        x, y, z = np.array(p, float) - 0.5
        xr = x * np.cos(th) - y * np.sin(th)
        yr = x * np.sin(th) + y * np.cos(th)
        return np.array(c, float) + s * np.array([xr, z * np.cos(ph) + yr * np.sin(ph), 0.0])
    V = [(i, j, k) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
    E = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    g = VGroup(*[Line(sp(V[a]), sp(V[b]), stroke_color=WHITE, stroke_width=5) for a, b in E])
    return g, sp


class ThumbMet02E(_WorkshopThumb):
    NUM, LETTER = 2, "E"
    TITLE = [("MILLER", WHITE), ("INDICES", GOLD)]
    SUB = "directions & planes, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        cube, sp = _mini_cube([3.8, 0.4, 0], 3.3)
        pl = Polygon(sp((1, 0, 0)), sp((0, 1, 0)), sp((0, 0, 1)), fill_color="#F5B041", fill_opacity=0.55, stroke_color="#F5B041", stroke_width=6)
        ar = Arrow(sp((0, 0, 0)), sp((1, 1, 1)), buff=0, stroke_width=12, color="#FF5A36", max_tip_length_to_length_ratio=0.12)
        l1 = MathTex(r"(1\,1\,1)", font_size=80, color="#F5B041").move_to([2.2, -2.75, 0])
        l2 = MathTex(r"[1\,1\,1]", font_size=80, color="#FF5A36").move_to([5.4, -2.75, 0])
        for m in (l1, l2):
            m.set_stroke(BLACK, 8, background=True)
        return VGroup(cube, pl, ar, l1, l2)


class ThumbMet02F(_WorkshopThumb):
    NUM, LETTER = 2, "F"
    TITLE = [("ATOMS PER", WHITE), ("PLANE", GOLD)]
    SUB = "linear & planar density, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([4.1, 0.0, 0])
        u = 0.78
        sd = 4.0
        P = [np.array([0, 0, 0]), np.array([sd, 0, 0]), np.array([sd / 2, sd * np.sqrt(3) / 2, 0])]
        cen = sum(P) / 3
        f = lambda q: c + (q - cen) * u
        tri = Polygon(*[f(p) for p in P], stroke_color=WHITE, stroke_width=6)
        pts = P + [(P[i] + P[(i + 1) % 3]) / 2 for i in range(3)]
        g = VGroup()
        for q in pts:
            circ = Circle(u).move_to(f(q))
            g.add(Difference(circ, tri, fill_color="#5D6D7E", fill_opacity=0.5, stroke_width=1, stroke_color=GREY_B))
            g.add(Intersection(circ, tri, fill_color="#F5B041", fill_opacity=1, stroke_color=WHITE, stroke_width=3))
        g.add(tri)
        lab = MathTex(r"(1\,1\,1)", font_size=84, color=GOLD).move_to(c + DOWN * 2.9)
        lab.set_stroke(BLACK, 8, background=True)
        return VGroup(g, lab)


class ThumbMet03(_MetLectureThumb):
    NUM = 3
    TITLE = [("PERFECTLY", WHITE), ("FLAWED", GOLD)]
    SUB = "defects: vacancies, dislocations, grains"
    ACCENT = "#EC7063"

    def visual(self):
        c = RIGHT * 4.15 + DOWN * 0.2
        dl = dislocation_lattice(0.0, a=0.5, cols=13, rows=10, radius=0.17, center=c, highlight="#F5B041")
        dl = VGroup(*[m for m in dl if abs(m.get_center()[0] - c[0]) < 2.55])
        sym = VGroup(Line(LEFT * 0.3, RIGHT * 0.3), Line(ORIGIN, UP * 0.55)).set_stroke("#EC7063", 10).move_to(c + DOWN * 0.15)
        return VGroup(dl, sym)


class ThumbMet03A(_WorkshopThumb):
    NUM, LETTER = 3, "A"
    TITLE = [("VACANCY", WHITE), ("MATHS", GOLD)]
    SUB = "Nv = N exp(−Qv / kT), step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([3.9, 0.15, 0])
        g = VGroup()
        for j in range(5):
            for i in range(5):
                p = c + 0.88 * np.array([i - 2, j - 2, 0])
                if (i, j) == (2, 2):
                    g.add(DashedVMobject(Circle(0.36, stroke_color="#F5B041", stroke_width=6), num_dashes=12).move_to(p))
                else:
                    g.add(Circle(0.36, fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(p))
        eq = MathTex(r"e^{-Q_v/kT}", font_size=96, color=GOLD).move_to(c + DOWN * 2.75)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(g, eq)


class ThumbMet03B(_WorkshopThumb):
    NUM, LETTER = 3, "B"
    TITLE = [("wt% or", WHITE), ("at%?", GOLD)]
    SUB = "converting alloy composition, step by step"
    ACCENT = "#58D68D"

    def visual(self):
        cuset = {(1, 3), (3, 1), (0, 0), (4, 2), (2, 4)}
        c = np.array([3.9, 0.55, 0])
        g = VGroup()
        for j in range(5):
            for i in range(5):
                p = c + 0.88 * np.array([i - 2, j - 2, 0])
                cu = (i, j) in cuset
                g.add(Circle(0.42 if cu else 0.36, fill_color="#E59866" if cu else "#AEB6BF", fill_opacity=1,
                             stroke_color=WHITE, stroke_width=3).move_to(p))
        eq = MathTex(r"C' = \frac{C_1A_2}{C_1A_2 + C_2A_1}", font_size=54, color=GOLD).move_to(c + DOWN * 3.05)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(g, eq)


class ThumbMet03C(_WorkshopThumb):
    NUM, LETTER = 3, "C"
    TITLE = [("GRAIN SIZE", WHITE), ("& |b|", GOLD)]
    SUB = "ASTM number and Burgers vector, step by step"
    ACCENT = "#AF7AC5"

    def visual(self):
        c = np.array([3.9, 0.35, 0])
        mg = micrograph(width=3.8, height=3.8, n=26, seed=8, center=c)
        eq = MathTex(r"N = 2^{\,n-1}", font_size=96, color=GOLD).move_to(c + DOWN * 2.75)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(mg, eq)


class ThumbMet04(_MetLectureThumb):
    NUM = 4
    TITLE = [("ATOMS", WHITE), ("ON THE MOVE", GOLD)]
    SUB = "diffusion: Fick's laws, erf and Arrhenius"
    ACCENT = "#F5B041"

    def visual(self):
        import random
        rnd = random.Random(3)
        c = np.array([4.15, -0.1, 0])
        g = VGroup()
        for j in range(7):
            for i in range(7):
                x = (i - 3) * 0.72
                p = c + np.array([x, (j - 3) * 0.72, 0])
                pcu = 0.5 * (1 - np.tanh(x / 0.9))
                cu = rnd.random() < pcu
                g.add(Circle(0.3, fill_color="#E59866" if cu else "#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(p))
        arr = Arrow(c + LEFT * 2.2 + UP * 2.85, c + RIGHT * 2.2 + UP * 2.85, buff=0, color="#F5B041", stroke_width=14)
        return VGroup(g, arr)


class ThumbMet04A(_WorkshopThumb):
    NUM, LETTER = 4, "A"
    TITLE = [("FICK I &", WHITE), ("ARRHENIUS", GOLD)]
    SUB = "flux and D(T), step by step"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.5, 0.3, 0])
        eq1 = MathTex(r"J = -D\,\frac{dC}{dx}", font_size=76, color=WHITE).move_to(c + UP * 1.2)
        eq2 = MathTex(r"D = D_0\, e^{-Q_d/RT}", font_size=62, color=GOLD).move_to(c + DOWN * 1.4)
        for e in (eq1, eq2):
            e.set_stroke(BLACK, 8, background=True)
            if e.width > 4.8:
                e.scale_to_fit_width(4.8)
        return VGroup(eq1, eq2)


class ThumbMet04B(_WorkshopThumb):
    NUM, LETTER = 4, "B"
    TITLE = [("FICK II &", WHITE), ("ERF", GOLD)]
    SUB = "carburizing problems, step by step"
    ACCENT = "#AF7AC5"

    def visual(self):
        from scipy.special import erfc
        c = np.array([3.9, 0.45, 0])
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 1.05, 0.5], x_length=5.0, y_length=3.2, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 4}).move_to(c)
        cols = ["#F9E79F", "#F5B041", "#E67E22"]
        curves = VGroup(*[ax.plot(lambda x, s=s: 0.1 + 0.85 * erfc(x / s), x_range=[0, 3, 0.02], color=col, stroke_width=8)
                          for s, col in zip((0.5, 1.0, 1.8), cols)])
        eq = MathTex(r"1 - \operatorname{erf}\!\left(\tfrac{x}{2\sqrt{Dt}}\right)", font_size=64, color=GOLD).move_to(c + DOWN * 2.6)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(ax, curves, eq)


def _ss_curve(e):
    if e <= 0.04:
        return 0.62 * e / 0.04
    if e <= 0.55:
        u = (e - 0.04) / 0.51
        return 0.62 + 0.38 * (1 - (1 - u) ** 2.2)
    u = (e - 0.55) / 0.30
    return 1.0 - 0.18 * u ** 1.6


class ThumbMet05(_MetLectureThumb):
    NUM = 5
    TITLE = [("BEND IT.", WHITE), ("BREAK IT.", GOLD)]
    SUB = "stress, strain, strength and ductility"
    ACCENT = "#EC7063"

    def visual(self):
        c = np.array([4.0, 0.0, 0])
        ax = Axes(x_range=[0, 1, 1], y_range=[0, 1.1, 1], x_length=5.4, y_length=4.4, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c)
        cv = ax.plot(_ss_curve, x_range=[0, 0.85, 0.005], color="#F5B041", stroke_width=12)
        x = VGroup(Line(UL * 0.3, DR * 0.3), Line(UR * 0.3, DL * 0.3)).set_stroke("#EC7063", 12).move_to(ax.c2p(0.85, _ss_curve(0.85)))
        return VGroup(ax, cv, x)


class ThumbMet05A(_WorkshopThumb):
    NUM, LETTER = 5, "A"
    TITLE = [("STRESS &", WHITE), ("STRAIN", GOLD)]
    SUB = "Hooke, Poisson and design, step by step"
    ACCENT = "#58D68D"

    def visual(self):
        c = np.array([4.5, 0.3, 0])
        eq1 = MathTex(r"\sigma = \frac{F}{A_0}", font_size=84, color=WHITE).move_to(c + UP * 1.3 + LEFT * 0.9)
        eq2 = MathTex(r"\sigma = E\,\varepsilon", font_size=84, color=GOLD).move_to(c + DOWN * 1.3 + RIGHT * 0.3)
        for e in (eq1, eq2):
            e.set_stroke(BLACK, 8, background=True)
        return VGroup(eq1, eq2)


class ThumbMet05B(_WorkshopThumb):
    NUM, LETTER = 5, "B"
    TITLE = [("READ THE", WHITE), ("CURVE", GOLD)]
    SUB = "E, yield, TS and ductility, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([4.1, 0.35, 0])
        ax = Axes(x_range=[0, 1, 1], y_range=[0, 1.1, 1], x_length=5.0, y_length=4.0, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 4}).move_to(c)
        cv = ax.plot(_ss_curve, x_range=[0, 0.85, 0.005], color=WHITE, stroke_width=9)
        off = Line(ax.c2p(0.012, 0), ax.c2p(0.012 + 0.8 * 0.04 / 0.62, 0.8), stroke_color="#5DADE2", stroke_width=8)
        d1 = Dot(ax.c2p(0.0525, _ss_curve(0.0525)), radius=0.16, color="#5DADE2")
        d2 = Dot(ax.c2p(0.55, 1.0), radius=0.16, color="#F5B041")
        return VGroup(ax, cv, off, d1, d2)



class ThumbMet06(_MetLectureThumb):
    NUM = 6
    TITLE = [("MAKE METALS", WHITE), ("STRONGER", GOLD)]
    SUB = "grain size, alloying and cold work"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.2, 0.1, 0])
        g = VGroup()
        for j in range(6):
            for i in range(7):
                g.add(Circle(0.27, fill_color="#9AA5B1", fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(c + np.array([(i - 3) * 0.72, (j - 2.5) * 0.72, 0])))
        for p in ((-1, 1), (1, -1), (2, 1)):
            g[(p[1] + 2) * 7 + p[0] + 3].set_fill("#EC7063")
        wall = Line(c + UP * 2.3 + RIGHT * 1.08, c + DOWN * 2.3 + RIGHT * 1.08, stroke_color=GOLD, stroke_width=12)
        syms = VGroup(*[VGroup(Line(LEFT * 0.3, RIGHT * 0.3), Line(ORIGIN, UP * 0.5)).set_stroke("#F5B041", 12).move_to(c + np.array([0.6 - k * 0.75, -0.2, 0])) for k in range(3)])
        for m in syms:
            m.set_stroke(BLACK, 22, background=True)
        return VGroup(g, wall, syms)


class ThumbMet06A(_WorkshopThumb):
    NUM, LETTER = 6, "A"
    TITLE = [("SCHMID'S", WHITE), ("LAW", GOLD)]
    SUB = "resolved shear stress, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([4.3, 0.2, 0])
        eq = MathTex(r"\tau_R = \sigma\cos\phi\cos\lambda", font_size=62, color=GOLD).move_to(c + DOWN * 1.7 + LEFT * 0.4)
        eq.set_stroke(BLACK, 8, background=True)
        o = c + UP * 0.2 + LEFT * 0.3
        ax_ = Arrow(o + DOWN * 0.3, o + UP * 2.2, buff=0, color=WHITE, stroke_width=12)
        n = Arrow(o, o + 1.9 * np.array([-0.707, 0.707, 0]), buff=0, color="#5DADE2", stroke_width=12)
        d = Arrow(o, o + 1.9 * np.array([0.816, 0.577, 0]), buff=0, color="#58D68D", stroke_width=12)
        return VGroup(ax_, n, d, eq)


class ThumbMet06B(_WorkshopThumb):
    NUM, LETTER = 6, "B"
    TITLE = [("HALL-PETCH", WHITE), ("& COLD WORK", GOLD)]
    SUB = "grain size and %CW, step by step"
    ACCENT = "#58D68D"

    def visual(self):
        c = np.array([4.2, 0.2, 0])
        ax = Axes(x_range=[0, 1, 1], y_range=[0, 1, 1], x_length=4.6, y_length=3.6, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c + UP * 0.4)
        ln = ax.plot(lambda x: 0.2 + 0.7 * x, x_range=[0, 1], color=GOLD, stroke_width=12)
        eq = MathTex(r"\sigma_y = \sigma_0 + k_y d^{-1/2}", font_size=56, color=WHITE).next_to(ax, DOWN, buff=0.3).shift(LEFT * 0.4)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(ax, ln, eq)



def _pbsn_sketch(c, w=5.2, h=4.0, sw=8):
    ax = Axes(x_range=[0, 100, 100], y_range=[0, 350, 350], x_length=w, y_length=h, tips=False,
              axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c)
    P = ax.c2p
    reg = VGroup(Polygon(P(0, 350), P(0, 327), P(61.9, 183), P(100, 232), P(100, 350), fill_color="#5DADE2", fill_opacity=0.3, stroke_width=0),
                 Polygon(P(0, 0), P(0, 327), P(18.3, 183), P(2, 0), fill_color="#F5B041", fill_opacity=0.35, stroke_width=0),
                 Polygon(P(0, 327), P(61.9, 183), P(18.3, 183), fill_color="#AF7AC5", fill_opacity=0.4, stroke_width=0),
                 Polygon(P(100, 232), P(97.8, 183), P(61.9, 183), fill_color="#AF7AC5", fill_opacity=0.4, stroke_width=0))
    ln = VGroup(Line(P(0, 327), P(61.9, 183)), Line(P(100, 232), P(61.9, 183)), Line(P(0, 327), P(18.3, 183)),
                Line(P(18.3, 183), P(97.8, 183)), Line(P(18.3, 183), P(2, 0)), Line(P(97.8, 183), P(99, 0)), Line(P(100, 232), P(97.8, 183))).set_stroke(WHITE, sw)
    return VGroup(reg, ax, ln), P


class ThumbMet07(_MetLectureThumb):
    NUM = 7
    TITLE = [("READ THE", WHITE), ("ALLOY MAP", GOLD)]
    SUB = "phase diagrams, tie lines, the lever rule"
    ACCENT = "#5DADE2"

    def visual(self):
        g, P = _pbsn_sketch(np.array([4.2, 0.1, 0]))
        e = Dot(P(61.9, 183), radius=0.2, color="#EC7063")
        return VGroup(g, e)


class ThumbMet07A(_WorkshopThumb):
    NUM, LETTER = 7, "A"
    TITLE = [("THE LEVER", WHITE), ("RULE", GOLD)]
    SUB = "tie lines and phase amounts, step by step"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.3, 0.3, 0])
        bar = Line(c + LEFT * 2.6, c + RIGHT * 2.6, stroke_color="#EC7063", stroke_width=18)
        ful = Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(0.45).next_to(c + LEFT * 0.9, DOWN, buff=0.05)
        eq = MathTex(r"W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L}", font_size=64, color=WHITE).move_to(c + DOWN * 1.9)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(bar, ful, eq)


class ThumbMet07B(_WorkshopThumb):
    NUM, LETTER = 7, "B"
    TITLE = [("EUTECTIC", WHITE), ("MATHS", GOLD)]
    SUB = "phases and microconstituents in Pb–Sn"
    ACCENT = "#58D68D"

    def visual(self):
        c = np.array([4.3, 0.1, 0])
        g = VGroup()
        for i in range(13):
            g.add(Rectangle(width=0.36, height=5.2, fill_color="#5D6D7E" if i % 2 == 0 else "#D5D8DC", fill_opacity=1, stroke_width=0).move_to(c + RIGHT * (-2.16 + 0.36 * i)))
        g.rotate(0.5, about_point=c)
        mask = Difference(Square(7).move_to(c), Circle(2.2).move_to(c), fill_color=BLACK, fill_opacity=0, stroke_width=0)
        circ = Circle(2.2, stroke_color=WHITE, stroke_width=8).move_to(c)
        clip = Intersection(Circle(2.2).move_to(c), Square(4.4).move_to(c))
        out = VGroup()
        for r in g:
            x = Intersection(r, Circle(2.2).move_to(c), fill_color=r.get_fill_color(), fill_opacity=1, stroke_width=0)
            out.add(x)
        for p in ((-0.8, 0.6), (0.7, -0.6), (0.6, 0.9)):
            out.add(Circle(0.5, fill_color="#F5B041", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(c + np.array([p[0], p[1], 0])))
        return VGroup(out, circ)


def _fec_sketch(c, w=5.4, h=4.0, sw=8):
    """Steel corner of Fe-Fe3C: 0..2.2 wt% C, 500..1100 C."""
    ax = Axes(x_range=[0, 2.2, 2.2], y_range=[0, 600, 600], x_length=w, y_length=h, tips=False,
              axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c)
    P = lambda x, T: ax.c2p(x, T - 500)
    reg = VGroup(Polygon(P(0, 912), P(0.76, 727), P(1.985, 1100), P(0, 1100), fill_color="#E59866", fill_opacity=0.4, stroke_width=0),
                 Polygon(P(0.022, 727), P(2.2, 727), P(2.2, 500), P(0.01, 500), fill_color="#BB8FCE", fill_opacity=0.3, stroke_width=0))
    ln = VGroup(Line(P(0, 912), P(0.76, 727)), Line(P(0.76, 727), P(1.985, 1100)), Line(P(0.022, 727), P(2.2, 727))).set_stroke(WHITE, sw)
    return VGroup(reg, ax, ln), P


def _pearlite_disc(c, r=2.2, kind="pearlite"):
    g = VGroup()
    for i in range(19):
        g.add(Rectangle(width=2 * r * 1.3 / 19, height=2.6 * r, fill_color="#F8C471" if i % 2 == 0 else "#7D3C98", fill_opacity=1, stroke_width=0)
              .move_to(c + RIGHT * (-1.3 * r + 2.6 * r / 19 * (i + 0.5))))
    g.rotate(0.55, about_point=c)
    out = VGroup(*[Intersection(m, Circle(r).move_to(c), fill_color=m.get_fill_color(), fill_opacity=1, stroke_width=0) for m in g])
    if kind == "hypo":
        for p in ((-0.9, 0.5), (0.8, -0.7), (0.6, 1.0), (-0.5, -1.0)):
            out.add(Circle(0.62, fill_color="#F8C471", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(c + np.array([p[0], p[1], 0])))
    return VGroup(out, Circle(r, stroke_color=WHITE, stroke_width=8).move_to(c))


class ThumbMet08(_MetLectureThumb):
    NUM = 8
    TITLE = [("IRON +", WHITE), ("CARBON", GOLD)]
    SUB = "the Fe–C diagram, pearlite, and steels"
    ACCENT = "#E59866"

    def visual(self):
        g, P = _fec_sketch(np.array([3.9, 0.1, 0]), w=4.8, h=3.8)
        e = Dot(P(0.76, 727), radius=0.2, color="#F5B041")
        return VGroup(g, e)


class ThumbMet08A(_WorkshopThumb):
    NUM, LETTER = 8, "A"
    TITLE = [("STEEL", WHITE), ("LEVER RULE", GOLD)]
    SUB = "pearlite and proeutectoid phases, step by step"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.3, 0.3, 0])
        d = _pearlite_disc(c + UP * 0.35, 1.6)
        eq = MathTex(r"W_p = \frac{C_0 - 0.022}{0.76 - 0.022}", font_size=48, color=WHITE).move_to(c + DOWN * 2.2 + LEFT * 0.35)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(d, eq)


class ThumbMet08B(_WorkshopThumb):
    NUM, LETTER = 8, "B"
    TITLE = [("HOW MUCH", WHITE), ("CARBON?", GOLD)]
    SUB = "from a micrograph to %C, and AISI 10xx names"
    ACCENT = "#58D68D"

    def visual(self):
        c = np.array([4.3, 0.1, 0])
        d = _pearlite_disc(c, 2.2, "hypo")
        q = Text("?", font="Inter", font_size=150, weight=HEAVY, color=WHITE).move_to(c)
        q.set_stroke(BLACK, 10, background=True)
        return VGroup(d, q)


def _tt_curve(c, w=4.8, h=3.6, sw=8):
    ax = Axes(x_range=[0, 10, 10], y_range=[0, 1000, 1000], x_length=w, y_length=h, tips=False,
              axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c)
    return ax


class ThumbMet09(_MetLectureThumb):
    NUM = 9
    TITLE = [("HEAT", WHITE), ("TREATMENT", GOLD)]
    SUB = "anneal, normalize, quench, temper"
    ACCENT = "#EC7063"

    def visual(self):
        ax = _tt_curve(np.array([4.2, 0.1, 0]))
        q = ax.plot(lambda x: 860 if x < 1.0 else (max(25, 860 - 2600 * (x - 1.0)) if x < 3 else (25 + 475 * (x - 3) if x < 4 else (500 if x < 8 else max(25, 500 - 400 * (x - 8))))),
                    x_range=[0.2, 10], color="#EC7063", stroke_width=12, use_smoothing=False)
        return VGroup(ax, q)


class ThumbMet09A(_WorkshopThumb):
    NUM, LETTER = 9, "A"
    TITLE = [("WHICH", WHITE), ("TEMPERATURE?", GOLD)]
    SUB = "A1, A3, Acm: anneal and normalize, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        c = np.array([4.3, 0.4, 0])
        eq = VGroup(MathTex(r"A_3 = 912 - 243.4\,C", font_size=50, color="#5DADE2"), MathTex(r"+\,50\,^\circ\text{C}", font_size=70, color=WHITE)).arrange(DOWN, buff=0.4).move_to(c)
        for m in eq:
            m.set_stroke(BLACK, 8, background=True)
        return eq


class ThumbMet09B(_WorkshopThumb):
    NUM, LETTER = 9, "B"
    TITLE = [("TEMPER", WHITE), ("MATHS", GOLD)]
    SUB = "Hollomon–Jaffe and martensite start, step by step"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.2, 0.4, 0])
        eq = VGroup(MathTex(r"P = T\,(20 + \log t)", font_size=62, color="#F5B041"), MathTex(r"M_s = 539 - 423\,C - \dots", font_size=50, color="#5DADE2")).arrange(DOWN, buff=0.55).move_to(c)
        for m in eq:
            m.set_stroke(BLACK, 8, background=True)
        return eq


class ThumbMet10(_MetLectureThumb):
    NUM = 10
    TITLE = [("PHASE", WHITE), ("CHANGES", GOLD)]
    SUB = "nucleation, Avrami kinetics, TTT diagrams"
    ACCENT = "#58D68D"

    def visual(self):
        ax = _tt_curve(np.array([4.2, 0.1, 0]))
        cs = ax.plot_parametric_curve(lambda s: np.array([2 + 6 * (s - 0.5) ** 2 * 4, 950 - 750 * s, 0]), t_range=[0, 1], color=WHITE, stroke_width=12)
        cf = ax.plot_parametric_curve(lambda s: np.array([4.2 + 6 * (s - 0.5) ** 2 * 4, 950 - 750 * s, 0]), t_range=[0.05, 0.95], color="#F5B041", stroke_width=12)
        return VGroup(ax, cs, cf)


class ThumbMet10A(_WorkshopThumb):
    NUM, LETTER = 10, "A"
    TITLE = [("THE CRITICAL", WHITE), ("NUCLEUS", GOLD)]
    SUB = "r*, ΔG* and atom counts, step by step"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.3, 0.3, 0])
        ax = Axes(x_range=[0, 1.8, 3], y_range=[-0.6, 0.8, 3], x_length=4.6, y_length=3.0, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c)
        g = ax.plot(lambda r: 1.5 * r ** 2 - r ** 3, x_range=[0, 1.7], color=WHITE, stroke_width=12)
        d = Dot(ax.c2p(1, 0.5), radius=0.18, color="#F5B041")
        eq = MathTex(r"r^* = -\frac{2\gamma}{\Delta G_v}", font_size=56, color=WHITE).move_to(c + DOWN * 2.3 + RIGHT * 0.2)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(ax, g, d, eq)


class ThumbMet10B(_WorkshopThumb):
    NUM, LETTER = 10, "B"
    TITLE = [("AVRAMI", WHITE), ("& TTT", GOLD)]
    SUB = "how fast, and what forms, step by step"
    ACCENT = "#58D68D"

    def visual(self):
        c = np.array([4.3, 0.3, 0])
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 1, 1], x_length=4.6, y_length=3.2, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c)
        g = ax.plot(lambda x: 1 - np.exp(-0.0108 * x ** 3), x_range=[0, 10], color="#58D68D", stroke_width=12)
        eq = MathTex(r"y = 1 - e^{-k t^n}", font_size=56, color=WHITE).move_to(c + DOWN * 2.1)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(ax, g, eq)


def _eqs(c, items):
    g = VGroup(*[MathTex(tx, font_size=fs, color=col) for tx, fs, col in items]).arrange(DOWN, buff=0.5).move_to(c)
    for m in g:
        m.set_stroke(BLACK, 8, background=True)
    return g


class ThumbMet11(_MetLectureThumb):
    NUM = 11
    TITLE = [("WHY METALS", WHITE), ("BREAK", GOLD)]
    SUB = "fracture, fatigue and creep"
    ACCENT = "#EC7063"

    def visual(self):
        c = np.array([4.3, 0.2, 0])
        top = Polygon(*[c + np.array(p) for p in [(-0.7, 2.2, 0), (0.7, 2.2, 0), (0.7, 0.15, 0), (0.25, 0.05, 0), (0.0, 0.25, 0), (-0.3, 0.05, 0), (-0.7, 0.15, 0)]],
                      fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=4)
        bot = Polygon(*[c + np.array(p) for p in [(-0.7, -0.35, 0), (-0.3, -0.55, 0), (0.0, -0.35, 0), (0.25, -0.55, 0), (0.7, -0.45, 0), (0.7, -2.4, 0), (-0.7, -2.4, 0)]],
                      fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=4).shift(DOWN * 0.15 + RIGHT * 0.15).rotate(-0.08)
        spark = VGroup(*[Line(c + RIGHT * 0.9, c + RIGHT * 0.9 + 0.6 * np.array([np.cos(a), np.sin(a), 0]), stroke_color="#EC7063", stroke_width=8) for a in (-0.5, 0, 0.5)])
        return VGroup(top, bot, spark)


class ThumbMet11A(_WorkshopThumb):
    NUM, LETTER = 11, "A"
    TITLE = [("HOW BIG A", WHITE), ("CRACK?", GOLD)]
    SUB = "fracture toughness, step by step"
    ACCENT = "#EC7063"

    def visual(self):
        return _eqs(np.array([4.3, 0.4, 0]), [(r"K = Y\sigma\sqrt{\pi a}", 64, "#EC7063"), (r"a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2", 44, WHITE)])


class ThumbMet11B(_WorkshopThumb):
    NUM, LETTER = 11, "B"
    TITLE = [("FATIGUE", WHITE), ("& CREEP", GOLD)]
    SUB = "stress cycles and Larson–Miller, step by step"
    ACCENT = "#F5B041"

    def visual(self):
        c = np.array([4.3, 0.5, 0])
        ax = Axes(x_range=[0, 4 * PI, PI], y_range=[-1.2, 1.2, 1], x_length=4.6, y_length=2.0, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False, "stroke_width": 5}).move_to(c + UP * 0.6)
        w = ax.plot(np.sin, x_range=[0, 4 * PI], color="#F5B041", stroke_width=10)
        eq = MathTex(r"P = T\,(20 + \log t_r)", font_size=50, color=WHITE).move_to(c + DOWN * 1.4)
        eq.set_stroke(BLACK, 8, background=True)
        return VGroup(ax, w, eq)


class ThumbMet12(_MetLectureThumb):
    NUM = 12
    TITLE = [("WHY METALS", WHITE), ("RUST", GOLD)]
    SUB = "corrosion, and how we stop it"
    ACCENT = "#A04000"

    def visual(self):
        c = np.array([4.3, 0.1, 0])
        plate = Rectangle(width=4.4, height=0.9, fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=4).move_to(c + DOWN * 0.8)
        drop = VMobject(fill_color="#5DADE2", fill_opacity=0.5, stroke_color="#5DADE2", stroke_width=6)
        arc = ArcBetweenPoints(plate.get_top() + LEFT * 1.6, plate.get_top() + RIGHT * 1.6, angle=-PI * 0.6)
        drop.set_points(arc.get_points())
        drop.add_line_to(plate.get_top() + LEFT * 1.6)
        rust = VGroup(*[Dot(plate.get_top() + np.array([x, 0.05, 0]), radius=0.16, color="#A04000") for x in (-1.5, -1.1, 1.1, 1.5)])
        fe = MathTex(r"\text{Fe} \rightarrow \text{Fe}^{2+} + 2e^-", font_size=46, color=WHITE).move_to(c + UP * 1.9)
        fe.set_stroke(BLACK, 8, background=True)
        return VGroup(plate, drop, rust, fe)


class ThumbMet12A(_WorkshopThumb):
    NUM, LETTER = 12, "A"
    TITLE = [("WHICH METAL", WHITE), ("CORRODES?", GOLD)]
    SUB = "cell potentials and Nernst, step by step"
    ACCENT = "#5DADE2"

    def visual(self):
        return _eqs(np.array([4.3, 0.4, 0]), [(r"\Delta V = V_c - V_a", 62, "#5DADE2"), (r"-\frac{0.0592}{n}\log\frac{[M_1^{n+}]}{[M_2^{n+}]}", 46, WHITE)])


class ThumbMet12B(_WorkshopThumb):
    NUM, LETTER = 12, "B"
    TITLE = [("HOW FAST", WHITE), ("DOES IT RUST?", GOLD)]
    SUB = "corrosion rates and Faraday, step by step"
    ACCENT = "#A04000"

    def visual(self):
        return _eqs(np.array([4.3, 0.4, 0]), [(r"\text{CPR} = \frac{K W}{\rho A t}", 62, "#E59866"), (r"m = \frac{I t M}{n F}", 62, WHITE)])

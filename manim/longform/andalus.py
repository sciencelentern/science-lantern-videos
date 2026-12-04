"""Al-Andalus: 800 Years in 8 Minutes (enhanced edition), English + Arabic, 16:9.

    cd manim/longform
    manim andalus.py Andalus        # English
    manim andalus.py AndalusAR      # Arabic
    python ../tools/score_mix.py ...  (adds the music score; see README)

Sound effects are placed in the scene with add_sound(); chapter times are written to
media/andalus_marks_<lang>.json so the music can change mood per chapter.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from shapely.geometry import Polygon as SPoly
from lecture_kit import LectureScene, rt, GOLD
from kokoro_service import KokoroService
from halal_audio import halal_sfx
from materials_draw import _shapely_to_vmob
from andalus_strings import STRINGS, WORDS, SOURCES

AUDIO = Path(__file__).resolve().parent / "media" / "andalus_audio"
SEA = "#163A5C"
LAND = "#C9B58C"
ANDALUS = "#1E8449"
CHRIST = "#A9A9A9"
RED_A = "#B03A2E"
CREAM = "#F5E6C8"
NIGHT = "#0B1426"

IBERIA = [(-9.3, 43.0), (-8.0, 43.7), (-6.0, 43.6), (-4.0, 43.45), (-2.0, 43.35), (-1.5, 43.4), (0.0, 42.7), (1.5, 42.5),
          (3.2, 42.4), (3.2, 41.9), (2.2, 41.4), (1.0, 41.0), (0.5, 40.6), (-0.3, 39.5), (0.2, 38.8), (-0.5, 38.3),
          (-0.8, 37.6), (-1.7, 37.0), (-2.2, 36.7), (-3.5, 36.7), (-4.4, 36.7), (-5.3, 36.1), (-5.6, 36.0), (-6.2, 36.4),
          (-6.9, 37.2), (-7.4, 37.2), (-8.0, 37.0), (-8.9, 37.0), (-8.8, 38.0), (-9.2, 38.7), (-9.5, 39.4), (-8.9, 40.2),
          (-8.7, 41.2), (-8.9, 42.1)]
AFRICA = [(-10.5, 35.2), (-6.0, 35.8), (-5.3, 35.9), (-4.0, 35.2), (-2.0, 35.1), (0.0, 35.8), (1.0, 36.5), (3.0, 36.8),
          (5.0, 36.8), (5.0, 33.0), (-10.5, 33.0)]
FRANCE = [(-1.5, 43.4), (-1.3, 46.0), (5.0, 46.0), (5.0, 43.3), (3.2, 42.4), (1.5, 42.5), (0.0, 42.7)]
CITIES = {"cordoba": (-4.78, 37.88), "toledo": (-4.02, 39.86), "seville": (-5.98, 37.39), "granada": (-3.6, 37.18),
          "zaragoza": (-0.88, 41.65)}
# approximate borders of al-Andalus (south of each line)
BORDERS = {
    720: [(-10, 42.9), (-4, 42.8), (0, 42.6), (4, 42.2)],
    1000: [(-10, 41.0), (-4, 41.3), (-1.5, 42.3), (1.0, 41.8), (4, 41.2)],
    1150: [(-10, 38.6), (-4, 39.3), (-1.0, 40.2), (0.5, 40.6), (4, 40.4)],
}
GRANADA = [(-5.7, 36.0), (-5.3, 37.0), (-4.0, 37.55), (-2.6, 37.7), (-1.6, 37.4), (-1.6, 36.4), (-5.7, 35.9)]


def X(lon):
    return -1.75 + (lon + 3.1) * 0.536


def Y(lat):
    return 0.2 + (lat - 39.6) * 0.70


def P(lon, lat):
    return np.array([X(lon), Y(lat), 0])


def geo_poly(pts):
    return SPoly([(X(a), Y(b)) for a, b in pts])


def territory(year):
    ib = geo_poly(IBERIA)
    if year == "granada":
        return ib.intersection(geo_poly(GRANADA))
    line = BORDERS[year]
    south = geo_poly(line + [(4, 34.0), (-10, 34.0)])
    return ib.intersection(south)


def horseshoe_arch(r=0.8, n=14, thick=0.28):
    g = VGroup()
    start, total = -25 * DEGREES, 230 * DEGREES
    for k in range(n):
        g.add(AnnularSector(inner_radius=r, outer_radius=r + thick, angle=total / n, start_angle=start + k * total / n,
                            fill_color=RED_A if k % 2 == 0 else CREAM, fill_opacity=1, stroke_width=0))
    return g


def mezquita(n=5, r=0.62):
    row = VGroup()
    for i in range(n):
        x = (i - (n - 1) / 2) * (2 * r + 0.55)
        low = horseshoe_arch(r, 12, 0.22).move_to([x, 0, 0])
        high = horseshoe_arch(r * 0.9, 12, 0.2).move_to([x, 1.45, 0])
        col = Rectangle(width=0.18, height=1.3, fill_color="#7B7D7D", fill_opacity=1, stroke_width=0).move_to([x - r - 0.25, -1.0, 0])
        row.add(VGroup(col, low, high))
    row.add(Rectangle(width=0.18, height=1.3, fill_color="#7B7D7D", fill_opacity=1, stroke_width=0).move_to([row[-1][1].get_right()[0] + 0.15, -1.0, 0]))
    return row


def palm(h=3.0):
    trunk = VMobject(stroke_color="#7E5109", stroke_width=14).set_points_smoothly([[0, 0, 0], [0.15, h * 0.5, 0], [0.05, h, 0]])
    top = np.array([0.05, h, 0])
    fronds = VGroup(*[ArcBetweenPoints(top, top + 1.4 * np.array([np.cos(a), np.sin(a), 0]) + DOWN * 0.5, angle=-0.6 * np.sign(np.cos(a) + 1e-3),
                                       stroke_color="#1E8449", stroke_width=10) for a in np.linspace(0.2, PI - 0.2, 7)])
    return VGroup(trunk, fronds)


def skyline():
    g = VGroup()
    ground = Rectangle(width=15, height=1.6, fill_color="#05080F", fill_opacity=1, stroke_width=0).move_to(DOWN * 3.3)
    rng = np.random.default_rng(4)
    houses, windows = VGroup(), VGroup()
    x = -7.2
    while x < 7.2:
        w = rng.uniform(0.6, 1.3); h = rng.uniform(0.6, 1.6)
        houses.add(Rectangle(width=w, height=h, fill_color="#0A111E", fill_opacity=1, stroke_width=0).move_to([x + w / 2, -2.5 + h / 2, 0]))
        for _ in range(rng.integers(1, 3)):
            windows.add(Rectangle(width=0.1, height=0.14, fill_color=GOLD, fill_opacity=0.9, stroke_width=0).move_to(
                [x + rng.uniform(0.15, w - 0.15), -2.5 + rng.uniform(0.25, h - 0.15), 0]))
        x += w + 0.05
    dome = VGroup(Arc(radius=1.1, start_angle=0, angle=PI, fill_color="#0A111E", fill_opacity=1, stroke_width=0).move_to([-1.0, -0.6, 0]),
                  Rectangle(width=2.6, height=1.6, fill_color="#0A111E", fill_opacity=1, stroke_width=0).move_to([-1.0, -1.7, 0]))
    minaret = VGroup(Rectangle(width=0.6, height=3.6, fill_color="#0A111E", fill_opacity=1, stroke_width=0).move_to([2.0, -0.7, 0]),
                     Rectangle(width=0.8, height=0.2, fill_color="#0A111E", fill_opacity=1, stroke_width=0).move_to([2.0, 1.15, 0]),
                     Polygon([1.75, 1.25, 0], [2.25, 1.25, 0], [2.0, 1.75, 0], fill_color="#0A111E", fill_opacity=1, stroke_width=0))
    lamps = VGroup(*[VGroup(Circle(0.35, fill_color=GOLD, fill_opacity=0.12, stroke_width=0), Dot(radius=0.06, color=GOLD)).move_to([x, -2.35, 0])
                     for x in np.linspace(-6.4, 6.4, 9)])
    stars = VGroup(*[Dot([rng.uniform(-7, 7), rng.uniform(0.5, 4), 0], radius=rng.uniform(0.01, 0.035), color=WHITE, fill_opacity=rng.uniform(0.3, 0.9)) for _ in range(120)])
    moon = VGroup(Circle(0.45, fill_color="#F7F1DE", fill_opacity=1, stroke_width=0),
                  Circle(0.42, fill_color=NIGHT, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.2 + UP * 0.08)).move_to([-5.0, 2.6, 0])
    sky = Rectangle(width=15, height=9, stroke_width=0).set_fill(color=[NIGHT, "#1B2A4A"], opacity=1).set_sheen_direction(DOWN)
    g.add(sky, stars, moon, dome, minaret, houses, windows, lamps, ground)
    return g


def book(color="#7E5109", w=1.3, h=1.7):
    return VGroup(Rectangle(width=0.15, height=h, fill_color="#4A2C06", fill_opacity=1, stroke_width=0).shift(LEFT * (w / 2 + 0.07)),
                  RoundedRectangle(width=w, height=h, corner_radius=0.06, fill_color=color, fill_opacity=1, stroke_color=GOLD, stroke_width=3),
                  Star(8, outer_radius=0.3, inner_radius=0.14, stroke_color=GOLD, stroke_width=2))


def noria(r=1.3):
    rim = Circle(r, stroke_color="#7E5109", stroke_width=8)
    spokes = VGroup(*[Line(ORIGIN, r * np.array([np.cos(a), np.sin(a), 0]), stroke_color="#7E5109", stroke_width=4) for a in np.linspace(0, TAU, 10, endpoint=False)])
    pots = VGroup(*[Square(0.2, fill_color=RED_A, fill_opacity=1, stroke_width=0).move_to(r * np.array([np.cos(a), np.sin(a), 0])) for a in np.linspace(0, TAU, 10, endpoint=False)])
    return VGroup(rim, spokes, pots)


def star_tiles(rows=4, cols=6, s=0.9):
    g = VGroup()
    for i in range(rows):
        for j in range(cols):
            c = np.array([(j - (cols - 1) / 2) * s, (i - (rows - 1) / 2) * s, 0])
            g.add(VGroup(Square(s * 0.5, stroke_color=GOLD, stroke_width=2).move_to(c), Square(s * 0.5, stroke_color=GOLD, stroke_width=2).rotate(PI / 4).move_to(c)))
    return g


def key_icon():
    return VGroup(Annulus(inner_radius=0.18, outer_radius=0.32, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                  Rectangle(width=1.2, height=0.12, fill_color=GOLD, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.9),
                  Rectangle(width=0.12, height=0.3, fill_color=GOLD, fill_opacity=1, stroke_width=0).shift(RIGHT * 1.3 + DOWN * 0.18),
                  Rectangle(width=0.12, height=0.22, fill_color=GOLD, fill_opacity=1, stroke_width=0).shift(RIGHT * 1.1 + DOWN * 0.14))


def figure(color=CREAM, h=1.2):
    return VGroup(Circle(h * 0.13, fill_color=color, fill_opacity=1, stroke_width=0).move_to(UP * h * 0.85),
                  Polygon([-h * 0.25, 0, 0], [h * 0.25, 0, 0], [h * 0.12, h * 0.7, 0], [-h * 0.12, h * 0.7, 0], fill_color=color, fill_opacity=1, stroke_width=0))


class Andalus(LectureScene):
    LANG = "en"
    VOICE = "af_heart"
    SOURCES = SOURCES

    def voices(self):
        return KokoroService(voice="af_heart", speed=0.97)

    def T(self, key_or_text, size=30, color=WHITE, weight=BOLD, raw=False, **kw):
        txt = key_or_text if raw else self.S[key_or_text]
        cls = MarkupText if self.S["rtl"] else Text
        return cls(txt.replace("&", "&amp;") if cls is MarkupText else txt, font=self.S["font"], font_size=size, color=color, weight=weight, **kw)

    def say(self, key):
        spoken, cap = self.S[key]
        return self.voiceover(text=spoken, subcaption=cap, max_subcaption_len=self.CAP_LEN)

    def sfx(self, name, gain=-6):
        name = halal_sfx(name)
        if name is None:
            return
        p = AUDIO / f"sfx_{name}.wav"
        if p.exists():
            self.add_sound(str(p), gain=gain)

    def mark(self, mood):
        self.marks.append((round(self.renderer.time, 2), mood))

    def chapter_title(self, i):
        name = self.S["ch"][i]
        bar = Rectangle(width=0.12, height=0.7, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        t = self.T(name, 28, WHITE, HEAVY, raw=True)
        g = VGroup(bar.scale(0.8), t).arrange(RIGHT, buff=0.22).to_corner(UL, buff=0.35)
        bg = BackgroundRectangle(g, color=NIGHT, fill_opacity=0.85, buff=0.12)
        return VGroup(bg, g).set_z_index(20)

    def set_ch(self, i):
        new = self.chapter_title(i)
        if self.chap is None:
            self.chap = new
            self.play(FadeIn(new, shift=RIGHT * 0.3), run_time=0.6)
        else:
            self.play(FadeOut(self.chap, shift=LEFT * 0.3), FadeIn(new, shift=RIGHT * 0.3), run_time=0.6)
            self.chap = new
        self.sfx("whoosh", -10)

    def clear_all(self, run_time=0.6):
        mobs = [m for m in self.mobjects if m is not self.chap]
        for m in mobs:
            m.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def label_city(self, key, name_key, direction=RIGHT):
        p = P(*CITIES[key])
        return VGroup(Dot(p, radius=0.08, color=WHITE), self.T(name_key, 22, WHITE).next_to(p, direction, buff=0.12))

    def base_map(self):
        sea = Rectangle(width=9.0, height=6.3, fill_color=SEA, fill_opacity=1, stroke_width=0).move_to([X(-3.1), 0.0, 0])
        ib = _shapely_to_vmob(geo_poly(IBERIA), fill_color=LAND, fill_opacity=1, stroke_color="#8D7B57", stroke_width=2)
        clip = SPoly([(sea.get_left()[0], -3.15), (sea.get_right()[0], -3.15), (sea.get_right()[0], 3.15), (sea.get_left()[0], 3.15)])
        af = _shapely_to_vmob(geo_poly(AFRICA).intersection(clip), fill_color=LAND, fill_opacity=0.85, stroke_width=0)
        fr = _shapely_to_vmob(geo_poly(FRANCE).intersection(clip), fill_color=LAND, fill_opacity=0.6, stroke_width=0)
        frame = Rectangle(width=9.0, height=6.3, stroke_color=GOLD, stroke_width=2).move_to(sea)
        return VGroup(sea, fr, af, ib, frame)

    def construct(self):
        self.S = STRINGS[self.LANG]
        Text.set_default(font=self.S["font"])
        self.set_speech_service(self.voices())
        self.chap = None
        self.marks = []
        S = self.S

        # ---- Cold open: Córdoba at night ------------------------------------------------------------------------
        self.mark("calm")
        city = skyline()
        title = self.T("title", 110, GOLD, HEAVY).move_to(UP * 0.9)
        title.set_stroke(BLACK, 10, background=True)
        sub = self.T("subtitle", 36, WHITE, BOLD).next_to(title, DOWN, buff=0.3)
        with self.say("n0") as t:
            self.play(FadeIn(city[0]), FadeIn(city[1], lag_ratio=0.02), FadeIn(city[2]), run_time=1.5)
            self.play(FadeIn(city[3:6], shift=UP * 0.3), FadeIn(city[8]), run_time=1.2)
            self.sfx("sparkle", -12)
            self.play(LaggedStart(*[FadeIn(w) for w in city[6]], lag_ratio=0.03), LaggedStart(*[FadeIn(l, scale=0.3) for l in city[7]], lag_ratio=0.1),
                      run_time=rt(t.duration * 0.45 - 2.7))
            self.sfx("gong", -8)
            self.play(Write(title), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(0.6)

        # ---- 1. 711 ---------------------------------------------------------------------------------------------------
        self.mark("calm")
        mp = self.base_map()
        strait = P(-5.5, 35.95)
        boats = VGroup(*[VGroup(Polygon([-0.25, 0, 0], [0.25, 0, 0], [0.18, -0.12, 0], [-0.18, -0.12, 0], fill_color="#6E2C00", fill_opacity=1, stroke_width=0),
                                Polygon([0, 0, 0], [0, 0.35, 0], [0.2, 0.05, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0)).move_to(P(-5.6 + 0.25 * k, 35.55 - 0.1 * k))
                         for k in range(3)])
        gib = VGroup(self.T("gib", 34, GOLD, HEAVY), Text("→", font_size=34, color=GOLD), Text("Gibraltar", font_size=34, weight=HEAVY, color=WHITE)).arrange(RIGHT, buff=0.25)
        if S["rtl"]:
            gib = VGroup(self.T("gib", 38, GOLD, HEAVY), Text("Gibraltar", font_size=30, weight=BOLD, color=GREY_A)).arrange(DOWN, buff=0.15)
        if gib.width > 4.2:
            gib.scale_to_fit_width(4.2)
        gib.move_to([4.7, 1.2, 0])
        tariq = self.T("tariq", 30, WHITE, HEAVY).move_to([4.6, 2.3, 0])
        with self.say("n1") as t:
            self.clear_all()
            self.set_ch(0)
            self.play(FadeIn(mp), run_time=1.0)
            self.sfx("waves", -10)
            self.play(FadeIn(boats, shift=UP * 0.2), FadeIn(tariq), run_time=0.8)
            self.play(*[b.animate.move_to(P(-5.35 + 0.2 * k, 36.25 + 0.05 * k)) for k, b in enumerate(boats)], run_time=rt(t.duration * 0.35), rate_func=smooth)
            self.play(Flash(strait + UP * 0.25, color=GOLD, flash_radius=0.4), FadeIn(gib, shift=LEFT * 0.2), run_time=1.0)

        t711 = _shapely_to_vmob(territory(720), fill_color=ANDALUS, fill_opacity=0.78, stroke_color="#145A32", stroke_width=2)
        swords = VGroup(Line(DL * 0.5, UR * 0.5, stroke_color=GREY_A, stroke_width=8), Line(DR * 0.5, UL * 0.5, stroke_color=GREY_A, stroke_width=8)).move_to(P(-5.8, 36.6))
        gua = self.T("guadalete", 26, WHITE).move_to([4.6, 0.0, 0])
        named = self.T("title", 56, GOLD, HEAVY).move_to([4.6, -1.0, 0])
        with self.say("n2") as t:
            self.play(FadeOut(boats), FadeOut(gib), run_time=0.4)
            self.sfx("sword", -6)
            self.play(GrowFromCenter(swords), FadeIn(gua), run_time=0.6)
            self.sfx("gallop", -10)
            self.play(FadeOut(swords), FadeIn(t711), run_time=rt(t.duration * 0.45))
            self.play(Write(named), run_time=1.0)
        self.wait(0.3)

        # ---- 2. 756: the escape ----------------------------------------------------------------------------------------------
        self.mark("tense")
        MX = lambda lon: -6.4 + (lon + 10) * 0.255
        MY = lambda lat: -1.2 + (lat - 36) * 0.36
        MP = lambda lon, lat: np.array([MX(lon), MY(lat), 0])
        med_pts = [(-5.4, 36.1), (-4.4, 36.7), (-2.1, 36.7), (-0.5, 38.3), (0.2, 39.0), (0.9, 40.8), (3.2, 41.9), (3.2, 43.2), (6.0, 43.1), (8.8, 44.4),
                   (10.5, 43.5), (12.4, 41.8), (15.6, 40.1), (16.0, 38.0), (18.5, 40.2), (19.5, 41.8), (19.4, 40.0), (21.0, 38.0), (22.5, 36.5),
                   (23.5, 38.0), (26.0, 40.5), (26.5, 38.5), (27.3, 37.0), (28.5, 36.7), (30.5, 36.5), (32.5, 36.2), (36.0, 36.7), (36.0, 35.0),
                   (35.5, 33.5), (34.7, 32.0), (34.2, 31.3), (32.3, 31.3), (29.9, 31.2), (25.0, 31.6), (19.5, 30.3), (15.5, 31.5), (11.2, 33.5),
                   (10.2, 36.8), (9.0, 37.2), (5.0, 36.8), (3.0, 36.8), (0.0, 35.8), (-2.0, 35.1), (-5.3, 35.9)]
        land = Rectangle(width=14.0, height=6.0, fill_color=LAND, fill_opacity=1, stroke_width=0).move_to([MX(15), MY(37), 0])
        med = Polygon(*[MP(a, b) for a, b in med_pts], fill_color=SEA, fill_opacity=1, stroke_width=0)
        atl = Polygon(MP(-10, 44.5), MP(-9, 44.5), MP(-9.3, 43), MP(-8.7, 41.2), MP(-9.5, 39.4), MP(-8.9, 37), MP(-6.2, 36.4), MP(-5.6, 36.0),
                      MP(-6.0, 35.8), MP(-10, 34.5), fill_color=SEA, fill_opacity=1, stroke_width=0)
        dam = VGroup(Dot(MP(36.3, 33.5), color=RED_A, radius=0.1), self.T("damascus", 24, BLACK).next_to(MP(36.3, 33.5), DOWN, buff=0.1))
        euph = VMobject(stroke_color=BLUE_C, stroke_width=6).set_points_smoothly([MP(38.5, 37.5), MP(39.5, 36), MP(40.5, 35)])
        route = VMobject(stroke_color=GOLD, stroke_width=6).set_points_smoothly([MP(39.3, 36.1), MP(36.3, 33.5), MP(34.0, 31.0), MP(29.9, 30.6),
                                                                               MP(20.0, 30.0), MP(10.0, 34.5), MP(0.0, 35.0), MP(-5.3, 35.6), MP(-3.7, 36.7)])
        route_d = DashedVMobject(route, num_dashes=60)
        rider = Dot(MP(39.3, 36.1), radius=0.13, color=GOLD)
        esc = self.T("escape", 28, WHITE, HEAVY).move_to([2.4, 2.55, 0])
        yrs = self.T("years", 28, GOLD, HEAVY).move_to([0, -3.0, 0]) if False else self.T("years", 28, GOLD, HEAVY).move_to([-1.0, -2.55, 0])
        with self.say("n3") as t:
            self.clear_all()
            self.set_ch(1)
            self.play(FadeIn(land), FadeIn(med), FadeIn(atl), run_time=0.9)
            self.play(FadeIn(dam), Write(esc), run_time=0.9)
            self.sfx("crowd", -12)
            self.wait(rt(t.duration * 0.4 - 1.8, 0))
            self.play(Create(euph), FadeIn(rider, scale=2), run_time=0.8)
            self.sfx("waves", -8)
            self.play(Indicate(rider, scale_factor=1.8, color=WHITE), run_time=1.2)
        with self.say("n4") as t:
            self.sfx("wind", -10)
            self.play(Create(route_d), MoveAlongPath(rider, route), FadeIn(yrs), run_time=rt(t.duration * 0.6), rate_func=linear)
            em = self.T("emirate", 30, GOLD, HEAVY).move_to([2.4, 2.55, 0])
            self.sfx("gong", -8)
            self.play(Transform(esc, em), Flash(rider.get_center(), color=GOLD, flash_radius=0.5), run_time=1.0)

        tree = palm(3.0).move_to([-3.6, -0.6, 0])
        poem = self.T("palm", 30, CREAM, BOLD, line_spacing=1.3).move_to([2.4, 1.6, 0])
        if poem.width > 7.5:
            poem.scale_to_fit_width(7.5)
        psrc = self.T("palm_src", 22, GREY_A, NORMAL).next_to(poem, DOWN, buff=0.25)
        arches = mezquita(5, 0.5).scale(0.85).move_to([2.4, -1.3, 0])
        mq = self.T("mosque", 26, GOLD, BOLD).next_to(arches, DOWN, buff=0.2)
        with self.say("n5") as t:
            self.clear_all()
            self.play(GrowFromEdge(tree, DOWN), run_time=1.2)
            self.play(FadeIn(poem, lag_ratio=0.05), FadeIn(psrc), run_time=rt(t.duration * 0.35))
            self.sfx("sparkle", -10)
            self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.2) for a in arches], lag_ratio=0.15), FadeIn(mq), run_time=rt(t.duration * 0.3))

        # ---- 3. 929: the caliphate ----------------------------------------------------------------------------------------------
        self.mark("grand")
        big_arches = mezquita(7, 0.62).move_to(DOWN * 0.4)
        cal = self.T("caliph", 30, WHITE, HEAVY).move_to(UP * 2.45)
        if cal.width > 9.5:
            cal.scale_to_fit_width(9.5)
        terr = VGroup(*[Rectangle(width=w, height=0.6, fill_color=CREAM, fill_opacity=0.9, stroke_color=GOLD, stroke_width=2).move_to([0, y, 0])
                        for w, y in ((9.0, -2.1), (6.5, -1.5), (4.0, -0.9))])
        zahra = self.T("zahra", 24, GOLD).next_to(terr, DOWN, buff=0.15)
        with self.say("n6") as t:
            self.clear_all()
            self.set_ch(2)
            self.sfx("gong", -6)
            self.play(Write(cal), run_time=1.0)
            self.sfx("crowd", -14)
            self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.3) for a in big_arches], lag_ratio=0.12), run_time=rt(t.duration * 0.45))
            self.play(FadeOut(big_arches), LaggedStart(*[GrowFromEdge(r, DOWN) for r in terr], lag_ratio=0.3), FadeIn(zahra), run_time=rt(t.duration * 0.3))

        shelf = VGroup()
        rng = np.random.default_rng(2)
        for row in range(5):
            x = -4.5
            while x < 4.5:
                w = rng.uniform(0.12, 0.25)
                shelf.add(Rectangle(width=w, height=rng.uniform(0.55, 0.8), fill_color=rng.choice([RED_A, "#1F618D", "#7E5109", "#145A32", "#B7950B"]),
                                    fill_opacity=1, stroke_width=0).move_to([x + w / 2, 1.5 - row * 0.9, 0], aligned_edge=DOWN))
                x += w + 0.03
        planks = VGroup(*[Line([-4.7, 1.5 - r * 0.9, 0], [4.7, 1.5 - r * 0.9, 0], stroke_color="#4A2C06", stroke_width=8) for r in range(5)])
        lib = self.T("library", 32, GOLD, HEAVY).move_to(UP * 2.55 + RIGHT * 1.0)
        cnt = ValueTracker(0)
        counter = always_redraw(lambda: Text(f"{int(cnt.get_value()):,}", font="Inter", font_size=72, weight=HEAVY, color=WHITE)
                                .set_stroke(BLACK, 8, background=True).move_to(DOWN * 1.0))
        books_l = self.T("books", 26, CREAM).move_to(DOWN * 2.2)
        with self.say("n7") as t:
            self.play(FadeOut(VGroup(cal, terr, zahra)), FadeIn(lib), run_time=0.6)
            self.play(Create(planks), run_time=0.5)
            for k in range(3):
                self.sfx("page", -8)
            self.play(LaggedStart(*[FadeIn(b) for b in shelf], lag_ratio=0.004), run_time=rt(t.duration * 0.4))
            self.add(counter)
            self.play(cnt.animate.set_value(400000), FadeIn(books_l), run_time=rt(t.duration * 0.3), rate_func=rush_from)
        counter.clear_updaters()

        # ---- 4. The age of knowledge -------------------------------------------------------------------------------------------
        self.mark("calm")
        tower = Rectangle(width=1.0, height=3.4, fill_color="#7B7D7D", fill_opacity=1, stroke_width=0).move_to([-5.0, -1.2, 0])
        man = VGroup(figure(CREAM, 0.7), Polygon([-0.9, 0.45, 0], [0, 0.55, 0], [0, 0.35, 0], fill_color="#D4AC0D", fill_opacity=1, stroke_width=0),
                     Polygon([0.9, 0.45, 0], [0, 0.55, 0], [0, 0.35, 0], fill_color="#D4AC0D", fill_opacity=1, stroke_width=0)).move_to(tower.get_top() + UP * 0.45)
        glide = VMobject().set_points_smoothly([tower.get_top() + UP * 0.45, [-2.5, 1.4, 0], [0.5, 0.6, 0], [2.5, -1.2, 0], [3.2, -2.1, 0]])
        trail = DashedVMobject(glide.copy().set_stroke(GOLD, 3), num_dashes=40)
        firnas = self.T("firnas", 30, GOLD, HEAVY).move_to([2.6, 2.4, 0])
        tail = self.T("tail", 40, RED_A, HEAVY).move_to([3.4, -0.5, 0]).rotate(8 * DEGREES)
        with self.say("n8") as t:
            self.clear_all()
            self.set_ch(3)
            self.play(FadeIn(tower), FadeIn(man), FadeIn(firnas), run_time=0.8)
            self.wait(rt(t.duration * 0.25 - 1.4, 0))
            self.sfx("whoosh", -4)
            self.play(MoveAlongPath(man, glide), Create(trail), run_time=rt(t.duration * 0.3), rate_func=smooth)
            self.sfx("boom", -10)
            self.play(Rotate(man, -PI / 2), man.animate.shift(DOWN * 0.1), run_time=0.4)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeIn(tail, scale=1.6), run_time=0.5)
            self.play(Wiggle(tail), run_time=0.8)

        tools_ = VGroup(
            VGroup(Line(LEFT * 0.6, RIGHT * 0.3, stroke_width=6), Polygon([0.3, 0.06, 0], [0.7, 0, 0], [0.3, -0.06, 0], fill_color=GREY_A, fill_opacity=1, stroke_width=0)),
            VGroup(Arc(radius=0.5, start_angle=PI / 2, angle=PI, stroke_width=6), Line(UP * 0.5, UP * 0.5 + RIGHT * 0.6, stroke_width=6)),
            VGroup(Line(DOWN * 0.6, UP * 0.6, stroke_width=6), Arc(radius=0.2, start_angle=0, angle=-PI, stroke_width=6).shift(DOWN * 0.6 + RIGHT * 0.2)),
            VGroup(Line(LEFT * 0.6, RIGHT * 0.6, stroke_width=5), VMobject(stroke_width=4).set_points_as_corners([[-0.5 + 0.1 * k, -0.08 * (k % 2), 0] for k in range(11)]).shift(DOWN * 0.1)),
        ).set_color(GREY_A).arrange(RIGHT, buff=0.6).scale(1.7).move_to([-3.4, 0.9, 0])
        zl = self.T("zahrawi", 26, GOLD, HEAVY).next_to(tools_, DOWN, buff=0.35)
        cards = VGroup(*[VGroup(RoundedRectangle(width=3.4, height=1.1, corner_radius=0.15, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=2),
                                self.T(k, 26, WHITE, HEAVY)) for k in ("rushd", "maimo")])
        for c in cards:
            c[1].move_to(c[0])
            if c[1].width > 3.1:
                c[1].scale_to_fit_width(3.1)
        cards.arrange(DOWN, buff=0.35).move_to([3.6, 0.3, 0])
        with self.say("n9") as t:
            self.clear_all()
            self.sfx("ding", -10)
            self.play(LaggedStart(*[Create(x) for x in tools_], lag_ratio=0.2), FadeIn(zl), run_time=rt(t.duration * 0.3))
            self.sfx("page", -8)
            self.play(FadeIn(cards[0], shift=LEFT * 0.3), run_time=rt(t.duration * 0.25))
            self.play(FadeIn(cards[1], shift=LEFT * 0.3), run_time=0.8)

        faiths = VGroup(*[VGroup(Circle(0.55, fill_color=c, fill_opacity=0.9, stroke_color=WHITE, stroke_width=3), sym.scale(0.5))
                          for c, sym in ((ANDALUS, VGroup(Arc(radius=0.35, start_angle=PI / 3, angle=4 * PI / 3, stroke_color=WHITE, stroke_width=6))),
                                         (RED_A, VGroup(Line(UP * 0.4, DOWN * 0.4, stroke_width=7), Line(LEFT * 0.25 + UP * 0.12, RIGHT * 0.25 + UP * 0.12, stroke_width=7)).set_color(WHITE)),
                                         ("#1F618D", Star(6, outer_radius=0.4, inner_radius=0.23, stroke_color=WHITE, stroke_width=4)))])
        for f in faiths:
            f[1].move_to(f[0])
        faiths.arrange(RIGHT, buff=0.5).move_to([-3.6, 1.6, 0])
        arb, lat = book("#7E5109"), book("#4A235A")
        trans = VGroup(arb, Arrow(LEFT * 0.7, RIGHT * 0.7, color=GOLD, stroke_width=8), lat).arrange(RIGHT, buff=0.4).move_to([2.4, 1.0, 0])
        tl = self.T("toledo_tr", 28, GOLD, HEAVY).next_to(trans, UP, buff=0.3)
        alm = self.T("almagest", 24, CREAM).next_to(trans, DOWN, buff=0.3)
        europe = VGroup(*[Arrow(trans.get_right(), trans.get_right() + 1.6 * np.array([np.cos(a), np.sin(a), 0]), buff=0.1, color=GOLD, stroke_width=4)
                          for a in (0.6, 0.1, -0.4)])
        with self.say("n10") as t:
            self.clear_all()
            self.play(LaggedStart(*[GrowFromCenter(f) for f in faiths], lag_ratio=0.3), run_time=rt(t.duration * 0.25))
            self.sfx("page", -8)
            self.play(FadeIn(arb), FadeIn(tl), run_time=0.7)
            self.play(GrowArrow(trans[1]), FadeIn(lat, shift=LEFT * 0.3), FadeIn(alm), run_time=rt(t.duration * 0.25))
            self.sfx("sparkle", -12)
            self.play(LaggedStart(*[GrowArrow(a) for a in europe], lag_ratio=0.2), run_time=1.0)

        wheel = noria(1.4).move_to([-4.2, 0.4, 0])
        water = Rectangle(width=4.0, height=0.6, fill_color=SEA, fill_opacity=1, stroke_width=0).move_to([-4.2, -1.3, 0])
        crops = self.T("crops", 26, GOLD, HEAVY).move_to([-4.2, -2.3, 0])
        rows = VGroup()
        for es, ar_, mean in WORDS:
            if S["rtl"]:
                rows.add(VGroup(MarkupText(ar_, font="Tajawal", font_size=34, color=GOLD, weight=BOLD), Text("→", font_size=30, color=GREY_B),
                                Text(es, font="Inter", font_size=34, weight=HEAVY, color=WHITE)).arrange(RIGHT, buff=0.3))
            else:
                rows.add(VGroup(MarkupText(ar_, font="Tajawal", font_size=34, color=GOLD, weight=BOLD), Text("→", font_size=30, color=GREY_B),
                                Text(es, font="Inter", font_size=34, weight=HEAVY, color=WHITE), Text(f"({mean})", font="Inter", font_size=22, color=GREY_A)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([2.8, -0.1, 0])
        wt = self.T("words_t", 28, WHITE, HEAVY).next_to(rows, UP, buff=0.45)
        with self.say("n11") as t:
            self.clear_all()
            self.sfx("waves", -16)
            self.play(FadeIn(water), FadeIn(wheel), FadeIn(crops), run_time=0.8)
            self.play(Rotate(wheel, -PI / 2), run_time=rt(t.duration * 0.25 - 0.8), rate_func=linear)
            self.play(Rotate(wheel, -PI / 2), FadeIn(wt), run_time=1.0, rate_func=linear)
            per = rt(t.duration * 0.55 / len(rows), 0.4)
            for r in rows:
                self.sfx("ding", -14)
                self.play(FadeIn(r, shift=RIGHT * 0.2), Rotate(wheel, -PI / 6), run_time=per, rate_func=linear)

        # ---- 5. 1031: cracks ----------------------------------------------------------------------------------------------
        self.mark("tense")
        mp2 = self.base_map()
        t1000 = territory(1000)
        pieces = VGroup()
        cuts = [-10, -6.2, -4.0, -2.0, 4]
        colors = ["#1E8449", "#239B56", "#28B463", "#196F3D"]
        for k in range(4):
            box = geo_poly([(cuts[k], 34), (cuts[k + 1], 34), (cuts[k + 1], 44), (cuts[k], 44)])
            part = t1000.intersection(box)
            if not part.is_empty:
                pieces.add(_shapely_to_vmob(part, fill_color=colors[k], fill_opacity=0.85, stroke_color=WHITE, stroke_width=3))
        ta = self.T("taifas", 30, WHITE, HEAVY).move_to([4.75, 2.4, 0])
        tf = self.T("toledo_fall", 28, RED_A, HEAVY).move_to([4.7, 1.4, 0])
        tol = self.label_city("toledo", "toledo")
        approx = self.T("approx", 18, GREY_B, NORMAL).next_to(mp2, DOWN, buff=0.08).align_to(mp2, RIGHT)
        with self.say("n12") as t:
            self.clear_all()
            self.set_ch(4)
            self.play(FadeIn(mp2), FadeIn(approx), run_time=0.8)
            self.play(FadeIn(pieces), run_time=0.8)
            self.sfx("sword", -8)
            self.play(*[p.animate.shift(0.15 * (p.get_center() - pieces.get_center()) / max(np.linalg.norm(p.get_center() - pieces.get_center()), 1e-3)) for p in pieces],
                      FadeIn(ta), run_time=rt(t.duration * 0.35))
            self.play(FadeIn(tol), run_time=0.5)
            self.sfx("boom", -10)
            self.play(FadeIn(tf), Flash(tol[0].get_center(), color=RED_A), run_time=0.8)

        t1150 = _shapely_to_vmob(territory(1150), fill_color=ANDALUS, fill_opacity=0.8, stroke_color="#145A32", stroke_width=2)
        tgr = _shapely_to_vmob(territory("granada"), fill_color=ANDALUS, fill_opacity=0.85, stroke_color="#145A32", stroke_width=2)
        nv = self.T("navas", 28, RED_A, HEAVY).move_to([4.7, 0.4, 0])
        cf = self.T("cities_fall", 26, WHITE, BOLD).move_to([4.75, -0.5, 0])
        for m_ in (ta, tf, nv, cf):
            if m_.width > 4.3:
                m_.scale_to_fit_width(4.3)
            m_.move_to([4.75, m_.get_center()[1], 0])
        cords = VGroup(self.label_city("cordoba", "cordoba", LEFT), self.label_city("seville", "seville", LEFT))
        with self.say("n13") as t:
            self.sfx("gallop", -10)
            self.play(FadeOut(pieces), FadeIn(t1150), FadeOut(tf), run_time=rt(t.duration * 0.3))
            self.sfx("boom", -6)
            self.sfx("sword", -8)
            self.play(FadeIn(nv), Flash(P(-3.6, 38.3), color=RED_A, flash_radius=0.6), run_time=0.8)
            self.play(FadeIn(cords), run_time=0.6)
            self.play(FadeOut(t1150), FadeIn(tgr), FadeIn(cf), run_time=rt(t.duration * 0.3))

        # ---- 6. Granada & the Alhambra --------------------------------------------------------------------------------------
        self.mark("calm")
        tiles = star_tiles(4, 13, 1.1).set_stroke(GOLD, 2, opacity=0.3).move_to(UP * 1.2)
        hill = Polygon([-7.2, -2.6, 0], [-4, -1.2, 0], [0, -0.7, 0], [4, -1.0, 0], [7.2, -2.2, 0], [7.2, -3.4, 0], [-7.2, -3.4, 0], fill_color="#3E4A3D", fill_opacity=1, stroke_width=0)
        walls = VGroup(Rectangle(width=7.0, height=1.0, fill_color="#B9770E", fill_opacity=1, stroke_width=0).move_to([0, -0.3, 0]),
                       *[Rectangle(width=w, height=h, fill_color="#A04000", fill_opacity=1, stroke_width=0).move_to([x, -0.8 + h / 2, 0])
                         for x, w, h in ((-3.2, 0.9, 2.2), (-1.0, 1.1, 2.8), (1.6, 0.8, 1.9), (3.2, 0.9, 2.3))])
        crenels = VGroup(*[Square(0.18, fill_color="#B9770E", fill_opacity=1, stroke_width=0).move_to([x, 0.29, 0]) for x in np.arange(-3.4, 3.5, 0.4)])
        nas = self.T("nasrid", 30, GOLD, HEAVY).move_to(UP * 2.5 + RIGHT * 1.0)
        motto = MarkupText("ولا غالب إلا الله", font="Tajawal", font_size=56, color=GOLD, weight=HEAVY).move_to(DOWN * 1.9)
        motto_tr = self.T("motto_tr", 24, CREAM, NORMAL).next_to(motto, DOWN, buff=0.1)
        with self.say("n14") as t:
            self.clear_all()
            self.set_ch(5)
            self.add(tiles)
            self.play(LaggedStart(*[Create(tl_) for tl_ in tiles], lag_ratio=0.02), FadeIn(nas), run_time=rt(t.duration * 0.35))
            self.sfx("sparkle", -10)
            self.play(FadeIn(hill), FadeIn(walls, shift=UP * 0.3), FadeIn(crenels), run_time=1.2)
            self.play(Write(motto), run_time=1.2)
            if not S["rtl"]:
                self.play(FadeIn(motto_tr), run_time=0.6)

        # ---- 7. 1492 -----------------------------------------------------------------------------------------------------------
        self.mark("sad")
        fireglow = VGroup(*[Circle(r, fill_color="#E67E22", fill_opacity=0.12, stroke_width=0) for r in (2.5, 1.8, 1.1)]).move_to([0, -0.6, 0])
        tents = VGroup(*[Polygon([x - 0.45, -2.3, 0], [x + 0.45, -2.3, 0], [x, -1.6, 0], fill_color=CREAM, fill_opacity=0.9, stroke_width=0) for x in (-5.5, -4.4, 4.4, 5.5)])
        sg = self.T("siege", 30, RED_A, HEAVY).move_to([3.6, 2.5, 0])
        king = figure(GOLD, 1.5).move_to([-2.2, -1.7, 0])
        queen = VGroup(figure(CREAM, 1.5).move_to([2.0, -1.7, 0]), figure(CREAM, 1.5).move_to([3.0, -1.7, 0]))
        k_ = key_icon().scale(0.8).next_to(king, RIGHT, buff=0.1).shift(UP * 0.3)
        date = self.T("surrender", 40, GOLD, HEAVY).move_to(UP * 2.0)
        kl = self.T("keys", 24, CREAM, NORMAL).next_to(date, DOWN, buff=0.2)
        with self.say("n15") as t:
            self.play(FadeOut(VGroup(tiles, nas, motto, motto_tr)), walls.animate.set_opacity(0.6), run_time=0.6)
            self.sfx("fire", -8)
            self.sfx("crowd", -14)
            self.play(FadeIn(fireglow), FadeIn(tents), FadeIn(sg), run_time=rt(t.duration * 0.3))
            self.set_ch(6)
            self.play(FadeIn(king), FadeIn(queen), FadeIn(k_), FadeIn(date), run_time=1.0)
            self.sfx("gong", -10)
            self.play(k_.animate.next_to(queen, LEFT, buff=0.1).shift(UP * 0.3), FadeIn(kl), run_time=rt(t.duration * 0.3))

        mts = VGroup(Polygon([-7.2, -2.4, 0], [-4.5, 0.6, 0], [-2.0, -1.0, 0], [0.5, 1.2, 0], [3.0, -0.6, 0], [5.5, 0.9, 0], [7.2, -1.2, 0], [7.2, -3.4, 0], [-7.2, -3.4, 0],
                             fill_color="#4A235A", fill_opacity=1, stroke_width=0))
        sunset = Rectangle(width=15, height=8, stroke_width=0).set_fill(color=["#E67E22", "#2C1E3D"], opacity=1).set_sheen_direction(UP)
        city_far = VGroup(*[Rectangle(width=0.25, height=h, fill_color="#1B1B1B", fill_opacity=1, stroke_width=0).move_to([4.6 + 0.3 * i, -1.0 + h / 2, 0])
                            for i, h in enumerate((0.5, 0.8, 0.4, 0.9, 0.6))])
        rider2 = figure(BLACK, 0.7).move_to([-1.0, -1.25, 0])
        sigh = self.T("sigh", 34, WHITE, HEAVY).move_to(UP * 2.5 + RIGHT * 1.0)
        with self.say("n16") as t:
            self.clear_all()
            self.sfx("wind", -8)
            self.play(FadeIn(sunset), FadeIn(mts), FadeIn(city_far), FadeIn(rider2), run_time=1.2)
            self.play(rider2.animate.shift(LEFT * 2.0), run_time=rt(t.duration * 0.4))
            self.play(rider2.animate.flip(), FadeIn(sigh), run_time=1.0)

        # ---- 8. Legacy -------------------------------------------------------------------------------------------------------------
        self.mark("grand")
        icons = VGroup(book("#7E5109"), horseshoe_arch(0.45, 10, 0.18),
                       VGroup(RoundedRectangle(width=1.3, height=0.9, corner_radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                              Polygon([-0.3, -0.4, 0], [0.0, -0.4, 0], [-0.4, -0.75, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0),
                              Text("ojalá", font="Inter", font_size=22, weight=BOLD, color=BLACK)),
                       VGroup(Circle(0.5, fill_color="#E67E22", fill_opacity=1, stroke_width=0), Ellipse(width=0.3, height=0.15, fill_color=ANDALUS, fill_opacity=1, stroke_width=0).shift(UP * 0.5 + RIGHT * 0.1)))
        names = VGroup(*[self.T(s, 26, GOLD, HEAVY, raw=True) for s in S["legacy"]])
        cells = VGroup(*[VGroup(i.scale_to_fit_height(1.2), n).arrange(DOWN, buff=0.35) for i, n in zip(icons, names)]).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.2)
        glow800 = VGroup(*[Circle(r, fill_color=GOLD, fill_opacity=0.06, stroke_width=0) for r in (4.5, 3.5, 2.5)]).move_to(DOWN * 0.2)
        with self.say("n17") as t:
            self.clear_all()
            self.set_ch(7)
            self.sfx("sparkle", -8)
            self.play(FadeIn(glow800), LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cells], lag_ratio=0.3), run_time=rt(t.duration * 0.6))
            final = self.T("title", 80, GOLD, HEAVY).move_to(UP * 2.4).set_stroke(BLACK, 8, background=True)
            self.sfx("gong", -6)
            self.play(Write(final), run_time=1.2)

        self.mark("outro")
        out = Path(__file__).resolve().parent / "media" / f"andalus_marks_{self.LANG}.json"
        self.chap = None
        self.outro(hold=8.0)
        self.marks.append((round(self.renderer.time, 2), "end"))
        out.write_text(json.dumps(self.marks))


class AndalusAR(Andalus):
    LANG = "ar"
    CAP_LEN = 44

    def voices(self):
        from edge_service import EdgeTTSService
        return EdgeTTSService(voice="ar-SA-HamedNeural", rate="+0%")

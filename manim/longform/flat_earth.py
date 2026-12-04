"""The Earth Is Flat… or Is It? Claims, evidence, and four misconceptions (16:9 long-form).

    cd manim/longform
    manim flat_earth.py FlatEarth
    python ../tools/finish_video.py ../../videos/2026-12-13_is-the-earth-flat_EN_16x9.mp4 \
        --clips media/videos/flat_earth/1080p30/FlatEarth.mp4 --srt media/videos/flat_earth/1080p30/FlatEarth.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from lecture_kit import LectureScene, label, rt, boxed, stamp, GOLD, RED_M, GREEN_M, BLUE_M

OCEAN = "#1F618D"
LAND = "#58B368"
SKY = "#1B2A41"


def globe(r=2.0, shade=True):
    ocean = Circle(r, fill_color=OCEAN, fill_opacity=1, stroke_width=0)
    blobs = [((-0.35, 0.35), (0.9, 0.55), 20), ((0.35, -0.25), (0.55, 0.85), -15), ((0.2, 0.62), (0.45, 0.22), 0),
             ((-0.45, -0.45), (0.35, 0.5), 30)]
    lands = VGroup()
    for (x, y), (w, h), a in blobs:
        e = Ellipse(width=w * r, height=h * r).rotate(a * DEGREES).move_to([x * r, y * r, 0])
        lands.add(Intersection(e, Circle(r * 0.999), fill_color=LAND, fill_opacity=1, stroke_width=0))
    atm = Circle(r * 1.035, stroke_color="#AED6F1", stroke_width=5, stroke_opacity=0.45)
    g = VGroup(ocean, lands, atm)
    if shade:
        g.add(Sector(radius=r, angle=PI, start_angle=-PI / 2, fill_color=BLACK, fill_opacity=0.35, stroke_width=0))
    return g


def flat_disk(w=7.0, h=2.2):
    disk = Ellipse(width=w, height=h, fill_color=OCEAN, fill_opacity=1, stroke_width=0)
    lands = VGroup(*[Ellipse(width=w * a, height=h * b, fill_color=LAND, fill_opacity=1, stroke_width=0).move_to([w * x, h * y, 0])
                     for a, b, x, y in ((0.16, 0.3, -0.18, 0.05), (0.12, 0.35, 0.08, -0.1), (0.1, 0.2, 0.25, 0.12), (0.08, 0.15, 0.02, 0.25))])
    ice = Ellipse(width=w, height=h, stroke_color=WHITE, stroke_width=10)
    rim = Rectangle(width=w, height=0.35, fill_color="#566573", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.18)
    rim_bot = Ellipse(width=w, height=h, fill_color="#566573", fill_opacity=1, stroke_width=0).shift(DOWN * 0.35)
    dome = DashedVMobject(Arc(radius=w / 2, start_angle=0, angle=PI).stretch(0.55, 1), num_dashes=40).set_stroke(GREY_B, 2)
    sun = VGroup(Circle(0.28, fill_color=YELLOW, fill_opacity=1, stroke_width=0),
                 Circle(0.5, fill_color=YELLOW, fill_opacity=0.2, stroke_width=0)).move_to(UP * 1.3 + RIGHT * 1.2)
    return VGroup(rim_bot, rim, disk, lands, ice, dome, sun)


def ship(scale=1.0):
    hull = Polygon([-0.6, 0, 0], [0.6, 0, 0], [0.45, -0.25, 0], [-0.45, -0.25, 0], fill_color="#6E2C00", fill_opacity=1, stroke_width=0)
    mast = Line([0, 0, 0], [0, 1.1, 0], stroke_color=GREY_A, stroke_width=4)
    sail = Polygon([0.03, 1.0, 0], [0.03, 0.15, 0], [0.5, 0.15, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0)
    flag = Polygon([0, 1.1, 0], [0, 0.95, 0], [-0.25, 1.02, 0], fill_color=RED_M, fill_opacity=1, stroke_width=0)
    return VGroup(hull, mast, sail, flag).scale(scale)


def person(h=0.6, color=WHITE):
    head = Circle(h * 0.12, fill_color=color, fill_opacity=1, stroke_width=0).move_to(UP * h * 0.88)
    body = Line(UP * h * 0.76, UP * h * 0.35, stroke_color=color, stroke_width=4)
    legs = VGroup(Line(UP * h * 0.35, LEFT * h * 0.12, stroke_color=color, stroke_width=4),
                  Line(UP * h * 0.35, RIGHT * h * 0.12, stroke_color=color, stroke_width=4))
    return VGroup(head, body, legs)


class FlatEarth(LectureScene):
    N = {
        "intro": "The Earth is flat. Look outside: the horizon is perfectly straight. Water always lies level. And if we "
                 "were really spinning at more than sixteen hundred kilometers per hour, surely we'd feel it. Convincing? "
                 "Let's put each claim to the test, the way scientists do.",
        "horizon": "First, the flat horizon. The Earth is enormous: its radius is about six thousand three hundred and "
                   "seventy kilometers. Standing on a beach, you see the horizon only about five kilometers away. Over "
                   "such a short distance, the curve is far too gentle to notice. Even from an airliner, eleven kilometers "
                   "up, the horizon is almost four hundred kilometers away, and the curve is only just visible.",
        "ships": "But here is a simple test. Watch a ship sailing away. It doesn't just shrink into a dot. It disappears "
                 "from the bottom up: first the hull, then the mast. The sea itself is bulging up between you and the ship.",
        "eclipse": "Here's another clue, noticed by Aristotle more than two thousand three hundred years ago. During a lunar "
                   "eclipse, Earth's shadow falls on the Moon, and its edge is always a circular arc. Every eclipse, from "
                   "every angle. Only a sphere casts a round shadow in every direction. A flat disk would sometimes cast "
                   "a thin line.",
        "stars": "Travel north or south, and the sky changes. The North Star, Polaris, sits higher in the sky the farther "
                 "north you go. Its height above the horizon equals your latitude. At the equator, it touches the "
                 "horizon. Go farther south, and it disappears, while new constellations rise. On a flat Earth, everyone "
                 "would see the same stars.",
        "time": "And the Sun can't be up everywhere at once. When it's noon in Algiers, it's eight in the evening in Tokyo, "
                "and six in the morning in New York. Half of the globe is always in daylight, and half in night. A sun "
                "shining over a flat plane would be visible from everywhere at the same time.",
        "erat": "In fact, the Earth was measured more than two thousand years ago. Eratosthenes heard that at noon on the "
                "summer solstice, the Sun shone straight down a well in Syene. At the same moment in Alexandria, to the "
                "north, a vertical stick cast a short shadow, at an angle of about seven degrees: one fiftieth of a full "
                "circle. So the distance between the two cities had to be one fiftieth of Earth's circumference. His "
                "answer was close to the modern value of about forty thousand kilometers.",
        "around": "Since then, the evidence has only piled up. Ships have sailed all the way around the world, starting "
                  "with the Magellan and Elcano expedition, five hundred years ago. Planes fly around it every day. "
                  "And since the nineteen-forties, we've photographed it from space.",
        "gravity": "Why a ball? Because of gravity. Every piece of a planet pulls on every other piece, toward the center. "
                   "Anything that massive gets squeezed into the most compact shape possible: a sphere.",
        "spin": "So why don't we feel the spin? Because we move with it, at a nearly constant speed. You don't feel motion, "
                "only changes in motion, like sipping coffee on a smooth flight. And Earth turns only once a day, so the "
                "effect of its rotation is tiny: about a third of a percent of gravity. But it can be measured. In "
                "eighteen fifty-one, Léon Foucault showed it with a giant pendulum, whose swing slowly turns as the "
                "Earth rotates beneath it.",
        "level": "And water lying level? Level simply means at right angles to gravity. Since gravity points toward "
                 "Earth's center, a level surface curves gently around the planet.",
        "myths": "Now, let's clear up a few common misconceptions.",
        "myth1": "Myth one: in Columbus's time, people believed the Earth was flat. In fact, educated Europeans had known "
                 "it was round since the ancient Greeks. The real debate was about its size, and Columbus badly "
                 "underestimated it.",
        "myth2": "Myth two: the Earth is a perfect sphere. It's actually slightly squashed by its spin. The equator bulges "
                 "out about twenty-one kilometers more than the poles. That's why the point farthest from Earth's center "
                 "isn't the summit of Everest, but Chimborazo, in Ecuador.",
        "myth3": "Myth three: summer happens when we're closest to the Sun. Actually, Earth is closest to the Sun in early "
                 "January, during the northern winter. Seasons come from Earth's tilt of about twenty-three and a half "
                 "degrees, which changes how directly sunlight hits each hemisphere.",
        "myth4": "Myth four: there's no gravity in space. On the International Space Station, gravity is still about "
                 "ninety percent as strong as on the ground. Astronauts float because they're constantly falling around "
                 "the Earth, together with their station.",
        "end": "So the Earth isn't flat. And the best part: you don't have to take anyone's word for it. A ship, an eclipse, "
               "a star, a shadow. The evidence is all around you. This is The Science Lantern.",
    }
    CAPS = {
        "intro": "The Earth is flat? The horizon looks straight, water lies level, and we'd surely feel a 1,670 km/h spin…",
        "horizon": "Earth's radius: ~6,370 km. From a beach the horizon is only ~5 km away; from an airliner (11 km up), ~400 km.",
        "erat": "Eratosthenes (~240 BC): the shadow angle in Alexandria was ~7.2°, 1/50 of a circle, so Earth ≈ 50 × the distance from Syene.",
        "spin": "We move with Earth at constant speed, so we feel nothing; rotation changes gravity by only ~0.3%. Foucault's pendulum (1851) shows it.",
        "time": "Noon in Algiers = 8 pm in Tokyo = 6 am in New York. Half the globe is always in night.",
        "myth2": "Myth 2: Earth is a perfect sphere. It bulges ~21 km at the equator; the farthest point from the center is Chimborazo.",
        "myth3": "Myth 3: seasons come from distance to the Sun. Earth is closest in early January; seasons come from the 23.4° tilt.",
        "myth4": "Myth 4: no gravity in space. On the ISS, gravity is ~90%; astronauts float because they're in free fall.",
    }
    SOURCES = [
        "Aristotle, On the Heavens (De Caelo), Book II, ch. 14 (~350 BC)",
        "Cleomedes, On the Circular Motions of the Celestial Bodies (account of Eratosthenes' measurement)",
        "J. B. Russell, Inventing the Flat Earth: Columbus and Modern Historians (Praeger, 1991)",
        "NASA Goddard Space Flight Center, Earth Fact Sheet (nssdc.gsfc.nasa.gov)",
        "NASA, Apollo 17 'Blue Marble' photograph AS17-148-22727 (1972)",
        "L. Foucault, Comptes rendus de l'Académie des sciences, 32 (1851): pendulum demonstration of Earth's rotation",
    ]

    def construct(self):
        self.setup_lecture()

        # ---- Intro: the flat-Earth pitch ------------------------------------------------------------
        title = Text("The Earth Is Flat…", font_size=64, weight=HEAVY, color=GOLD).move_to(UP * 2.9 + LEFT * 1.2)
        disk = flat_disk().move_to(DOWN * 0.3 + LEFT * 2.2)
        claims = VGroup(*[label(s, 28, WHITE, BOLD) for s in ("✓ the horizon looks flat", "✓ water lies level", "✓ we don't feel any spin")])
        claims.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.7 + DOWN * 0.3)
        q = Text("…or is it?", font_size=64, weight=HEAVY, color=WHITE).next_to(title, RIGHT, buff=0.3)
        with self.say("intro") as t:
            self.play(Write(title), run_time=1.2)
            self.play(FadeIn(disk, shift=UP * 0.3), run_time=1.2)
            for c in claims:
                self.play(FadeIn(c, shift=LEFT * 0.2), run_time=rt(t.duration * 0.12))
            self.wait(rt(t.duration * 0.5 - 3.6, 0))
            self.play(Write(q), run_time=0.8)
            self.play(Indicate(q, color=GOLD), run_time=0.8)

        # ---- 1. The horizon ---------------------------------------------------------------------------
        R, cy = 22.0, -24.6
        arc = Arc(radius=R, start_angle=PI / 2 - 0.33, angle=0.66, arc_center=[0, cy, 0], stroke_color=LAND, stroke_width=8)
        sea = Arc(radius=R, start_angle=PI / 2 - 0.33, angle=0.66, arc_center=[0, cy, 0]).set_stroke(width=0)
        ground = VGroup(arc)
        top = np.array([0, cy + R, 0])
        man = person(0.7).move_to(top + UP * 0.35 + LEFT * 0.0)
        eye = top + UP * 0.62
        th = np.arccos(R / (R + 0.62 + 1.2))  # exaggerated eye height for visibility
        hz = np.array([0, cy, 0]) + R * np.array([np.sin(th * 1.0), np.cos(th * 1.0), 0])
        sight = DashedLine(eye, hz + (hz - eye) * 0.35, color=GOLD, dash_length=0.12)
        hz_dot = Dot(hz, color=GOLD)
        table = VGroup(
            VGroup(label("eye height", 24, GREY_B, BOLD), label("horizon distance", 24, GREY_B, BOLD)).arrange(RIGHT, buff=0.8),
            VGroup(label("1.7 m (beach)", 26), label("≈ 5 km", 26, GOLD, BOLD)).arrange(RIGHT, buff=1.2),
            VGroup(label("100 m (cliff)", 26), label("≈ 36 km", 26, GOLD, BOLD)).arrange(RIGHT, buff=1.2),
            VGroup(label("11 km (airliner)", 26), label("≈ 370 km", 26, GOLD, BOLD)).arrange(RIGHT, buff=1.0),
        ).arrange(DOWN, buff=0.28).move_to(LEFT * 3.4 + UP * 1.6)
        for row in table[1:]:
            row[0].align_to(table[0][0], LEFT); row[1].align_to(table[0][1], LEFT)
        radius_l = VGroup(label("Earth's radius", 26, GREY_A), label("≈ 6,370 km", 40, WHITE, BOLD)).arrange(DOWN, buff=0.1).move_to(RIGHT * 3.3 + UP * 1.9)
        formula = MathTex(r"d \approx 3.57\sqrt{h}", font_size=40, color=GOLD).next_to(radius_l, DOWN, buff=0.35)
        f_note = label("(d in km, h in m)", 20, GREY_B).next_to(formula, DOWN, buff=0.08)
        with self.say("horizon") as t:
            self.play(FadeOut(VGroup(title, q, disk, claims)), run_time=0.6)
            self.set_chapter(1, "The horizon")
            self.play(Create(arc), FadeIn(man), run_time=1.0)
            self.play(FadeIn(radius_l), run_time=0.7)
            self.play(Create(sight), FadeIn(hz_dot), run_time=1.0)
            self.play(FadeIn(table[0]), FadeIn(table[1]), run_time=0.7)
            self.wait(rt(t.duration * 0.45 - 4.0, 0))
            self.play(FadeIn(table[2]), Write(formula), FadeIn(f_note), run_time=0.9)
            self.play(FadeIn(table[3]), run_time=0.7)

        # ---- 2. Ships over the horizon -----------------------------------------------------------------
        R2, c2 = 12.0, np.array([0.0, -14.2, 0])
        arc2 = Arc(radius=R2, start_angle=PI / 2 - 0.55, angle=1.1, arc_center=c2, stroke_color=OCEAN, stroke_width=10)
        th0 = 0.38
        obs_pt = c2 + R2 * np.array([-np.sin(th0), np.cos(th0), 0])
        watcher = person(0.55).rotate(th0, about_point=ORIGIN).move_to(obs_pt + rotate_vector(UP * 0.3, th0))
        eye2 = obs_pt + rotate_vector(UP * 0.5, th0)
        dt = ValueTracker(0)

        def side_ship():
            a = -0.25 + dt.get_value() * 0.7
            p = c2 + R2 * np.array([np.sin(a), np.cos(a), 0])
            return ship(0.55).rotate(-a, about_point=ORIGIN).move_to(p + rotate_vector(UP * 0.22, -a))

        s_side = always_redraw(side_ship)
        tang_a = -th0 + 2 * np.arccos(R2 / np.linalg.norm(eye2 - c2))
        tang_pt = c2 + R2 * np.array([np.sin(tang_a), np.cos(tang_a), 0])
        sight2 = DashedLine(eye2, tang_pt + (tang_pt - eye2) * 0.9, color=GOLD, dash_length=0.12)
        # inset: what the watcher sees
        box_c = np.array([-3.6, 1.1, 0])
        sky = Rectangle(width=5.2, height=2.6, fill_color=SKY, fill_opacity=1, stroke_width=0).move_to(box_c)
        sea_r = Rectangle(width=5.2, height=1.0, fill_color=OCEAN, fill_opacity=1, stroke_width=0).move_to(box_c + DOWN * 0.8)
        frame_r = Rectangle(width=5.2, height=2.6, stroke_color=GREY_B, stroke_width=3).move_to(box_c)
        hl = box_c + UP * -0.3

        def inset_ship():
            d = dt.get_value()
            s = ship(1.0 - 0.55 * d)
            sink = max(0.0, (d - 0.35) / 0.65) * 1.35 * (1.0 - 0.55 * d)
            s.move_to(hl + RIGHT * 0.4, aligned_edge=DOWN).shift(DOWN * (sink + 0.0) + UP * 0.08)
            return s

        s_in = always_redraw(inset_ship)
        inset_l = label("what you see", 22, GREY_B).next_to(frame_r, UP, buff=0.1)
        bulge = label("the sea bulges in between", 28, GOLD, BOLD).move_to(RIGHT * 3.2 + UP * 2.2)
        with self.say("ships") as t:
            self.play(FadeOut(VGroup(arc, man, sight, hz_dot, table, radius_l, formula, f_note)), run_time=0.6)
            self.set_chapter(2, "Ships over the horizon")
            self.play(Create(arc2), FadeIn(watcher), FadeIn(s_side), run_time=1.0)
            self.add(sky, s_in, sea_r, frame_r)
            self.play(FadeIn(VGroup(sky, sea_r, frame_r)), FadeIn(inset_l), Create(sight2), run_time=0.8)
            self.bring_to_front(s_in, sea_r, frame_r)
            self.play(dt.animate.set_value(1), run_time=rt(t.duration * 0.7), rate_func=linear)
            self.play(FadeIn(bulge), run_time=0.7)
        s_side.clear_updaters(); s_in.clear_updaters()

        # ---- 3. Lunar eclipse ----------------------------------------------------------------------------
        sun = VGroup(Circle(0.9, fill_color=YELLOW, fill_opacity=1, stroke_width=0), Circle(1.3, fill_color=YELLOW, fill_opacity=0.15, stroke_width=0)).move_to(LEFT * 6.0 + DOWN * 0.2)
        earth_s = globe(0.45).move_to(LEFT * 3.0 + DOWN * 0.2)
        umbra = Polygon(earth_s.get_center() + UP * 0.45, earth_s.get_center() + DOWN * 0.45, LEFT * 0.3 + DOWN * 0.2 + DOWN * 0.25,
                        LEFT * 0.3 + DOWN * 0.2 + UP * 0.25, fill_color=BLACK, fill_opacity=0.55, stroke_width=0)
        moon_s = Circle(0.14, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(LEFT * 0.6 + DOWN * 0.2)
        mc = np.array([3.6, -0.1, 0])
        moon = Circle(1.6, fill_color="#D5D8DC", fill_opacity=1, stroke_width=0).move_to(mc)
        craters = VGroup(*[Circle(r_, fill_color="#B2BABB", fill_opacity=1, stroke_width=0).move_to(mc + np.array(p))
                           for r_, p in ((0.3, (-0.5, 0.4, 0)), (0.22, (0.6, -0.2, 0)), (0.18, (-0.1, -0.8, 0)), (0.12, (0.5, 0.7, 0)))])
        sx = ValueTracker(-4.2)
        shadow = always_redraw(lambda: Intersection(Circle(1.6).move_to(mc), Circle(4.4).move_to(mc + RIGHT * sx.get_value()),
                                                     fill_color="#3B1F1A", fill_opacity=0.85, stroke_width=0))
        arc_l = label("always a circular edge", 26, GOLD, BOLD).next_to(moon, DOWN, buff=0.25)
        line_sh = Rectangle(width=0.35, height=4.0, fill_color="#3B1F1A", fill_opacity=0.85, stroke_width=0).move_to(mc)
        line_l = label("a flat disk seen edge-on: a line", 24, RED_M, BOLD).next_to(moon, DOWN, buff=0.25)
        with self.say("eclipse") as t:
            self.play(FadeOut(VGroup(arc2, watcher, s_side, sky, s_in, sea_r, frame_r, inset_l, sight2, bulge)), run_time=0.6)
            self.set_chapter(3, "Lunar eclipses")
            self.play(FadeIn(sun), FadeIn(earth_s), FadeIn(moon_s), FadeIn(umbra), run_time=1.0)
            self.play(FadeIn(moon), FadeIn(craters), run_time=0.7)
            self.add(shadow)
            self.play(sx.animate.set_value(-2.6), run_time=rt(t.duration * 0.35), rate_func=linear)
            self.play(FadeIn(arc_l), sx.animate.set_value(-2.2), run_time=1.0)
            self.wait(rt(t.duration * 0.25 - 1.0, 0))
            shadow.clear_updaters()
            self.play(FadeOut(shadow), FadeOut(arc_l), FadeIn(line_sh), FadeIn(line_l), run_time=0.8)

        # ---- 4. The stars change with latitude ----------------------------------------------------------
        gc, gr = np.array([-3.0, -0.5, 0]), 2.1
        g4 = globe(gr, shade=False).move_to(gc)
        axis = DashedLine(gc + DOWN * (gr + 0.4), gc + UP * (gr + 0.6), color=GREY_B)
        n_l = label("N", 26, WHITE, BOLD).next_to(axis, UP, buff=0.05)
        obs = VGroup()
        for lat, col, name in ((60, GOLD, "60° N: Polaris 60° up"), (30, BLUE_M, "30° N: Polaris 30° up"), (0, RED_M, "equator: on the horizon")):
            a = lat * DEGREES
            p = gc + gr * np.array([np.cos(a), np.sin(a), 0])
            tangent = Line(p - rotate_vector(UP, a) * 0.9, p + rotate_vector(UP, a) * 0.9, stroke_color=col, stroke_width=3)
            to_pol = Arrow(p, p + UP * 1.3, buff=0, color=col, stroke_width=5, max_tip_length_to_length_ratio=0.2)
            ang = Angle(Line(p, p + UP), Line(p, p + rotate_vector(UP, a)), radius=0.45, color=col) if lat > 0 else VGroup()
            obs.add(VGroup(Dot(p, color=col), tangent, to_pol, ang))
        legend = VGroup(*[label(s, 26, c, BOLD) for s, c in (("60° N: Polaris 60° up", GOLD), ("30° N: Polaris 30° up", BLUE_M),
                                                             ("equator: on the horizon", RED_M), ("south: invisible", GREY_B))])
        legend.arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(RIGHT * 3.4 + DOWN * 0.3)
        rule = VGroup(label("height of Polaris", 30, WHITE, BOLD), label("= your latitude", 30, GOLD, BOLD)).arrange(DOWN, buff=0.08).move_to(RIGHT * 3.4 + UP * 2.0)
        pol = VGroup(Star(5, outer_radius=0.18, fill_color=WHITE, fill_opacity=1, stroke_width=0), label("Polaris (far away, straight above the North Pole)", 20, GREY_B)).arrange(RIGHT, buff=0.15).move_to(gc + UP * 3.1 + RIGHT * 1.6)
        with self.say("stars") as t:
            self.play(FadeOut(VGroup(sun, earth_s, moon_s, umbra, moon, craters, line_sh, line_l)), run_time=0.6)
            self.set_chapter(4, "The sky changes")
            self.play(FadeIn(g4), Create(axis), FadeIn(n_l), FadeIn(pol), run_time=1.0)
            for i in range(3):
                self.play(FadeIn(obs[i]), FadeIn(legend[i]), run_time=rt(t.duration * 0.12))
            self.play(FadeIn(rule), run_time=0.8)
            self.wait(rt(t.duration * 0.25, 0))
            self.play(FadeIn(legend[3]), run_time=0.6)

        # ---- 5. Time zones ---------------------------------------------------------------------------------
        mw, mh = 12.0, 4.2
        mc5 = np.array([0, 0.2, 0])
        mapbg = Rectangle(width=mw, height=mh, fill_color=OCEAN, fill_opacity=1, stroke_color=GREY_B, stroke_width=2).move_to(mc5)
        conts = VGroup(*[Ellipse(width=w, height=h, fill_color=LAND, fill_opacity=1, stroke_width=0).move_to(mc5 + np.array([x, y, 0]))
                         for x, y, w, h in ((-3.3, 0.7, 2.4, 1.4), (-2.6, -0.9, 1.2, 1.6), (0.2, 0.9, 1.6, 1.0), (0.4, -0.6, 1.3, 1.8),
                                            (2.8, 0.9, 3.2, 1.5), (4.2, -1.1, 1.2, 0.8))])

        def lonx(lon):
            return mc5[0] + lon / 180 * mw / 2

        sub = ValueTracker(15.0)  # sub-solar longitude (11:00 UTC)

        def night():
            g = VGroup()
            s = sub.get_value()
            for lo in np.arange(-180, 180, 3):
                d = ((lo + 1.5 - s + 180) % 360) - 180
                if abs(d) > 90:
                    g.add(Rectangle(width=mw / 120 + 0.01, height=mh, fill_color=BLACK, fill_opacity=0.55, stroke_width=0).move_to([lonx(lo + 1.5), mc5[1], 0]))
            return g

        nt = always_redraw(night)
        cities = [("Algiers", 3, 0.9, 1), ("Tokyo", 140, 0.7, 9), ("New York", -74, 0.75, -5)]

        def city_marks():
            g = VGroup()
            for name, lon, yy, off in cities:
                utc = 12 - sub.get_value() / 15 - 1 + 1  # UTC hour when sub-solar longitude = s
                utc = (12 - sub.get_value() / 15) % 24
                h = (utc + off) % 24
                hh, mm = int(h), int(round((h - int(h)) * 60)) % 60
                p = np.array([lonx(lon), mc5[1] + yy, 0])
                g.add(VGroup(Dot(p, color=GOLD, radius=0.09),
                             VGroup(label(name, 22, WHITE, BOLD), label(f"{hh:02d}:{mm:02d}", 24, GOLD, BOLD)).arrange(DOWN, buff=0.04).next_to(p, DOWN, buff=0.1)))
            return g

        cm = always_redraw(city_marks)
        tz_note = label("noon in Algiers = 20:00 in Tokyo = 06:00 in New York", 28, WHITE, BOLD).move_to(UP * 2.75 + LEFT * 0.6)
        with self.say("time") as t:
            self.play(FadeOut(VGroup(g4, axis, n_l, obs, legend, rule, pol)), run_time=0.6)
            self.set_chapter(5, "Day and night")
            self.play(FadeIn(mapbg), FadeIn(conts), FadeIn(nt), FadeIn(cm), run_time=1.0)
            self.play(FadeIn(tz_note), run_time=0.8)
            self.wait(rt(t.duration * 0.35 - 1.8, 0))
            self.play(sub.animate.set_value(15 - 120), run_time=rt(t.duration * 0.4), rate_func=linear)
            self.play(sub.animate.set_value(15), run_time=rt(t.duration * 0.2))
        nt.clear_updaters(); cm.clear_updaters()

        # ---- 6. Eratosthenes ----------------------------------------------------------------------------------
        Rc, cc = 5.0, np.array([-3.2, -6.0, 0])
        exag = 16 * DEGREES  # drawn larger than the real 7.2° so it can be seen
        earc = Arc(radius=Rc, start_angle=PI / 2 - 0.55, angle=1.1, arc_center=cc, stroke_color=LAND, stroke_width=8)
        p_sy = cc + Rc * UP
        p_al = cc + Rc * np.array([-np.sin(exag), np.cos(exag), 0])
        well = VGroup(Rectangle(width=0.35, height=0.5, stroke_color=WHITE, stroke_width=3).move_to(p_sy + DOWN * 0.15),
                      label("Syene: no shadow", 24, GOLD, BOLD).next_to(p_sy, DR, buff=0.3))
        stick_top = p_al + rotate_vector(UP * 1.0, exag)
        stick = Line(p_al, stick_top, stroke_color=WHITE, stroke_width=6)
        shadow_end = p_al + rotate_vector(LEFT * 0.0 + UP * 0.0, 0)
        sh = Line(p_al, p_al + rotate_vector(LEFT * 1.0 * np.tan(exag), exag), stroke_color=BLACK, stroke_width=8)
        al_l = label("Alexandria: short shadow", 24, GOLD, BOLD).next_to(stick_top, UP, buff=0.55)
        rays = VGroup(*[Arrow([x, 2.9, 0], [x, cc[1] + np.sqrt(max(Rc ** 2 - (x - cc[0]) ** 2, 0)) + 0.15, 0], buff=0, color=YELLOW,
                              stroke_width=3, max_tip_length_to_length_ratio=0.05) for x in np.linspace(cc[0] - 2.6, cc[0] + 1.6, 6)])
        r1 = DashedLine(cc, p_sy, color=GREY_C); r2 = DashedLine(cc, p_al, color=GREY_C)
        ang_c = Angle(r1, r2, radius=1.0, color=GOLD)
        ang_t = Angle(Line(p_al, p_al + UP), Line(p_al, stick_top), radius=0.6, color=GOLD)
        a7 = MathTex(r"7.2^\circ", font_size=40, color=GOLD).next_to(stick_top, RIGHT, buff=0.2)
        calc = VGroup(MathTex(r"7.2^\circ = \tfrac{1}{50}\ \text{of a circle}", font_size=40),
                      MathTex(r"50 \times 5000\ \text{stadia} = 250\,000\ \text{stadia}", font_size=40),
                      label("≈ 39,000–46,000 km (the stadion's length is uncertain)", 24, GREY_A),
                      label("modern value: 40,075 km", 28, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if calc.width > 6.2:
            calc.scale_to_fit_width(6.2)
        calc.move_to(RIGHT * 3.6 + UP * 0.2)
        with self.say("erat") as t:
            self.play(FadeOut(VGroup(mapbg, conts, nt, cm, tz_note)), run_time=0.6)
            self.set_chapter(6, "Eratosthenes measures Earth")
            self.play(Create(earc), LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.08), run_time=1.2)
            self.play(FadeIn(well), run_time=0.8)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(Create(stick), Create(sh), FadeIn(al_l), run_time=0.9)
            self.play(Create(ang_t), FadeIn(a7), run_time=0.8)
            self.play(Create(r1), Create(r2), Create(ang_c), run_time=1.0)
            self.play(FadeIn(calc[0]), run_time=0.7)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeIn(calc[1]), run_time=0.7)
            self.play(FadeIn(calc[2]), FadeIn(calc[3]), run_time=0.8)

        # ---- 7. Around the world / from space -----------------------------------------------------------------
        g7 = globe(2.2).move_to(LEFT * 3.0 + DOWN * 0.3)
        route_path = Ellipse(width=4.9, height=1.5).rotate(-12 * DEGREES).move_to(g7)
        route = DashedVMobject(route_path.copy().set_stroke(GOLD, 4), num_dashes=50)
        shp = Dot(color=WHITE, radius=0.09)
        mag = VGroup(label("Magellan–Elcano", 28, GOLD, BOLD), label("1519–1522: first circumnavigation", 24, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(RIGHT * 3.4 + UP * 1.6)
        photo = VGroup(Square(2.1, fill_color=BLACK, fill_opacity=1, stroke_color=WHITE, stroke_width=6), globe(0.85, shade=False))
        photo_l = label("Apollo 17 'Blue Marble', 1972", 22, GREY_A).next_to(photo, DOWN, buff=0.12)
        photo_g = VGroup(photo, photo_l).move_to(RIGHT * 3.4 + DOWN * 1.1)
        with self.say("around") as t:
            self.play(FadeOut(VGroup(earc, rays, well, stick, sh, al_l, r1, r2, ang_c, ang_t, a7, calc)), run_time=0.6)
            self.set_chapter(7, "Around the world")
            self.play(FadeIn(g7), Create(route), run_time=1.0)
            self.play(MoveAlongPath(shp, route_path), FadeIn(mag), run_time=rt(t.duration * 0.45), rate_func=linear)
            self.play(FadeIn(photo_g, shift=UP * 0.2), run_time=0.9)

        # ---- 8. Why a sphere: gravity --------------------------------------------------------------------------
        rng = np.random.default_rng(6)
        angs = np.linspace(0, TAU, 14, endpoint=False)
        blob = Polygon(*[np.array([np.cos(a), np.sin(a), 0]) * (1.6 + rng.uniform(-0.7, 0.7)) for a in angs],
                       fill_color="#7E5109", fill_opacity=1, stroke_color=GOLD, stroke_width=3).move_to(LEFT * 2.6 + DOWN * 0.2)
        sphere = Circle(1.55, fill_color="#7E5109", fill_opacity=1, stroke_color=GOLD, stroke_width=3).move_to(blob)
        pulls = VGroup(*[Arrow(blob.get_center() + 2.6 * np.array([np.cos(a), np.sin(a), 0]),
                               blob.get_center() + 1.9 * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=GOLD, stroke_width=4)
                         for a in np.linspace(0, TAU, 10, endpoint=False)])
        g_txt = VGroup(label("gravity pulls everything", 30, WHITE, BOLD), label("toward the center", 30, WHITE, BOLD),
                       label("→ the most compact shape:", 28, GREY_A), label("a sphere", 40, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 3.2 + DOWN * 0.2)
        with self.say("gravity") as t:
            self.play(FadeOut(VGroup(g7, route, shp, mag, photo_g)), run_time=0.6)
            self.set_chapter(8, "Why a ball?")
            self.play(FadeIn(blob), LaggedStart(*[GrowArrow(p) for p in pulls], lag_ratio=0.08), FadeIn(g_txt[:2]), run_time=1.4)
            self.play(Transform(blob, sphere), FadeIn(g_txt[2:]), run_time=rt(t.duration * 0.5))

        # ---- 9. Why we don't feel the spin --------------------------------------------------------------------
        cabin = VGroup(RoundedRectangle(width=5.6, height=2.2, corner_radius=0.9, stroke_color=GREY_B, stroke_width=4),
                       *[RoundedRectangle(width=0.5, height=0.5, corner_radius=0.15, stroke_color=BLUE_M, stroke_width=3).move_to(np.array([x, 0.45, 0]))
                         for x in (-1.8, -0.6, 0.6, 1.8)]).move_to(LEFT * 3.2 + UP * 1.3)
        cup = VGroup(Polygon([-0.25, 0.35, 0], [0.25, 0.35, 0], [0.18, -0.25, 0], [-0.18, -0.25, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0),
                     Rectangle(width=0.44, height=0.05, fill_color="#6E2C00", fill_opacity=1, stroke_width=0).shift(UP * 0.28)).move_to(cabin.get_center() + DOWN * 0.45)
        vel = Arrow(LEFT * 1.2, RIGHT * 1.2, color=GOLD, stroke_width=6).next_to(cabin, DOWN, buff=0.15)
        vel_l = label("900 km/h, steady: the coffee doesn't move", 24, GREY_A).next_to(vel, DOWN, buff=0.08)
        spin_nums = VGroup(label("equator speed: 1,670 km/h", 26, WHITE, BOLD), label("but only 1 turn per day", 26, WHITE, BOLD),
                           label("effect ≈ 0.3% of gravity", 26, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(RIGHT * 3.3 + UP * 1.6)
        pc = np.array([3.3, -1.25, 0])
        ring = Circle(1.3, stroke_color=GREY_C, stroke_width=3).move_to(pc)
        swing = ValueTracker(0)
        plane = always_redraw(lambda: Line(pc + rotate_vector(LEFT * 1.25, swing.get_value()), pc + rotate_vector(RIGHT * 1.25, swing.get_value()),
                                           stroke_color=GOLD, stroke_width=5))
        bob = always_redraw(lambda: Dot(pc + rotate_vector(RIGHT * 1.25 * np.sin(swing.get_value() * 40), swing.get_value()), radius=0.12, color=WHITE))
        fou_l = label("Foucault's pendulum (1851), seen from above", 22, GREY_A).next_to(ring, LEFT, buff=0.3)
        with self.say("spin") as t:
            self.play(FadeOut(VGroup(blob, pulls, g_txt)), run_time=0.6)
            self.set_chapter(9, "Why don't we feel it?")
            self.play(FadeIn(cabin), FadeIn(cup), GrowArrow(vel), FadeIn(vel_l), run_time=1.0)
            self.wait(rt(t.duration * 0.2 - 1.0, 0))
            self.play(LaggedStart(*[FadeIn(s) for s in spin_nums], lag_ratio=0.4), run_time=rt(t.duration * 0.25))
            self.play(Create(ring), FadeIn(plane), FadeIn(bob), FadeIn(fou_l), run_time=0.8)
            self.play(swing.animate.set_value(0.9), run_time=rt(t.duration * 0.45 - 0.8), rate_func=linear)
        plane.clear_updaters(); bob.clear_updaters()

        # ---- 10. Level water --------------------------------------------------------------------------------
        cl, Rl = np.array([0, -5.6, 0]), 4.6
        larc = Arc(radius=Rl, start_angle=PI / 2 - 0.75, angle=1.5, arc_center=cl, stroke_color=OCEAN, stroke_width=10)
        levels = VGroup()
        for a in np.linspace(-0.6, 0.6, 5):
            p = cl + Rl * np.array([np.sin(a), np.cos(a), 0])
            levels.add(VGroup(Line(p + rotate_vector(LEFT * 0.6, -a), p + rotate_vector(RIGHT * 0.6, -a), stroke_color=GOLD, stroke_width=5),
                              Arrow(p + rotate_vector(UP * 0.1, -a), p + rotate_vector(DOWN * 1.0, -a), buff=0, color=RED_M, stroke_width=4,
                                    max_tip_length_to_length_ratio=0.25)))
        lv_l = VGroup(label("level", 28, GOLD, BOLD), label("= at right angles to gravity", 28, WHITE), label("gravity points to the center", 26, RED_M)).arrange(DOWN, buff=0.1).move_to(UP * 2.3)
        with self.say("level") as t:
            self.play(FadeOut(VGroup(cabin, cup, vel, vel_l, spin_nums, ring, plane, bob, fou_l)), run_time=0.6)
            self.set_chapter(10, "Level water")
            self.play(Create(larc), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(l) for l in levels], lag_ratio=0.25), FadeIn(lv_l), run_time=rt(t.duration * 0.5))

        # ---- Misconceptions --------------------------------------------------------------------------------------
        mtitle = Text("4 common misconceptions", font_size=54, weight=HEAVY, color=GOLD)
        with self.say("myths") as t:
            self.play(FadeOut(VGroup(larc, levels, lv_l, self.chap)), run_time=0.6)
            self.chap = None
            self.play(Write(mtitle), run_time=rt(t.duration - 0.6))

        def myth_card(num, myth):
            m = VGroup(stamp("MYTH", RED_M, 40), label(f"{num}. {myth}", 32, WHITE, BOLD)).arrange(RIGHT, buff=0.5)
            return m.move_to(UP * 2.4)

        # Myth 1: Columbus
        m1 = myth_card(1, "Medieval people thought Earth was flat")
        f1 = VGroup(stamp("FACT", GREEN_M, 34),
                    VGroup(label("Educated Europeans knew it was round since the ancient Greeks.", 26),
                           label("The debate was about its SIZE, and Columbus underestimated it.", 26, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(DOWN * 0.15)
        small_g = globe(0.75).move_to(LEFT * 1.2 + DOWN * 2.05)
        big_g = globe(1.05).move_to(RIGHT * 1.6 + DOWN * 1.95)
        cmp_l = VGroup(label("Columbus's Earth", 20, GREY_B).next_to(small_g, LEFT, buff=0.2), label("real Earth", 20, GREY_B).next_to(big_g, RIGHT, buff=0.2))
        with self.say("myth1") as t:
            self.play(FadeOut(mtitle), FadeIn(m1, shift=DOWN * 0.2), run_time=0.8)
            self.wait(rt(t.duration * 0.25 - 0.8, 0))
            self.play(FadeIn(f1), run_time=0.8)
            self.wait(rt(t.duration * 0.25, 0))
            self.play(FadeIn(small_g), FadeIn(big_g), FadeIn(cmp_l), run_time=0.8)

        # Myth 2: perfect sphere
        m2 = myth_card(2, "Earth is a perfect sphere")
        ell = Ellipse(width=4.4, height=3.6, fill_color=OCEAN, fill_opacity=0.9, stroke_color=BLUE_M, stroke_width=3).move_to(LEFT * 3.2 + DOWN * 0.7)
        circ = DashedVMobject(Circle(1.8).move_to(ell), num_dashes=40).set_stroke(WHITE, 2)
        ex_l = label("(exaggerated)", 20, GREY_B).next_to(ell, DOWN, buff=0.1)
        f2 = VGroup(stamp("FACT", GREEN_M, 34),
                    VGroup(label("equatorial radius: 6,378 km", 26), label("polar radius: 6,357 km", 26),
                           label("→ a 21 km bulge from the spin", 26, GOLD, BOLD),
                           label("farthest point from the center: Chimborazo, not Everest", 24, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        if f2.width > 6.6:
            f2.scale_to_fit_width(6.6)
        f2.move_to(RIGHT * 3.3 + DOWN * 0.6)
        with self.say("myth2") as t:
            self.play(FadeOut(VGroup(m1, f1, small_g, big_g, cmp_l)), FadeIn(m2, shift=DOWN * 0.2), run_time=0.8)
            self.play(Create(circ), run_time=0.6)
            self.play(FadeIn(ell), FadeIn(ex_l), run_time=rt(t.duration * 0.2))
            self.play(FadeIn(f2), run_time=0.9)

        # Myth 3: seasons and distance
        m3 = myth_card(3, "Summer = closer to the Sun")
        oc = np.array([-3.4, -0.6, 0])
        orbit = Ellipse(width=4.4, height=2.4, stroke_color=GREY_C, stroke_width=2).move_to(oc)
        sun3 = Circle(0.35, fill_color=YELLOW, fill_opacity=1, stroke_width=0).move_to(oc + LEFT * 0.35)
        e_peri = globe(0.25, shade=False).move_to(oc + LEFT * 2.2)
        e_aph = globe(0.25, shade=False).move_to(oc + RIGHT * 2.2)
        tilt_p = Line(e_peri.get_center() + rotate_vector(UP * 0.5, 23.4 * DEGREES), e_peri.get_center() + rotate_vector(DOWN * 0.5, 23.4 * DEGREES), stroke_color=WHITE, stroke_width=3)
        tilt_a = tilt_p.copy().move_to(e_aph)
        lp = label("early January: closest", 22, GOLD, BOLD).next_to(e_peri, DOWN, buff=0.35).align_to(e_peri, LEFT).shift(LEFT * 0.2)
        lp2 = label("(winter in the north)", 20, GREY_B).next_to(lp, DOWN, buff=0.05)
        la = label("early July: farthest", 22, GREY_A).next_to(e_aph, UP, buff=0.35).align_to(e_aph, RIGHT)
        f3 = VGroup(stamp("FACT", GREEN_M, 34), label("Seasons come from the 23.4° tilt:", 26, GOLD, BOLD),
                    label("sunlight hits each hemisphere", 24), label("more or less directly.", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(RIGHT * 3.6 + DOWN * 0.4)
        with self.say("myth3") as t:
            self.play(FadeOut(VGroup(m2, ell, circ, ex_l, f2)), FadeIn(m3, shift=DOWN * 0.2), run_time=0.8)
            self.play(Create(orbit), FadeIn(sun3), FadeIn(e_peri), FadeIn(e_aph), Create(tilt_p), Create(tilt_a), run_time=1.0)
            self.play(FadeIn(lp), FadeIn(lp2), FadeIn(la), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(f3), run_time=0.9)

        # Myth 4: no gravity in space
        m4 = myth_card(4, "There's no gravity in space")
        e4 = globe(1.7).move_to(LEFT * 3.0 + DOWN * 0.7)
        iss_orbit = DashedVMobject(Circle(2.35).move_to(e4), num_dashes=50).set_stroke(GREY_B, 2)
        iss = VGroup(Rectangle(width=0.5, height=0.12, fill_color=GREY_A, fill_opacity=1, stroke_width=0),
                     Rectangle(width=0.1, height=0.5, fill_color=BLUE_M, fill_opacity=1, stroke_width=0).shift(LEFT * 0.28),
                     Rectangle(width=0.1, height=0.5, fill_color=BLUE_M, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.28))
        iss_t = ValueTracker(0.1)
        iss_m = always_redraw(lambda: iss.copy().move_to(e4.get_center() + 2.35 * np.array([np.cos(iss_t.get_value() * TAU), np.sin(iss_t.get_value() * TAU), 0])))
        g_ar = always_redraw(lambda: Arrow(iss_m.get_center(), iss_m.get_center() + (e4.get_center() - iss_m.get_center()) * 0.28, buff=0.05, color=RED_M, stroke_width=4))
        f4 = VGroup(stamp("FACT", GREEN_M, 34), label("ISS, ~400 km up: gravity ≈ 90%", 26, GOLD, BOLD),
                    label("astronauts float because they're", 24), label("constantly falling around Earth", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 3.2 + DOWN * 0.5)
        with self.say("myth4") as t:
            self.play(FadeOut(VGroup(m3, orbit, sun3, e_peri, e_aph, tilt_p, tilt_a, lp, lp2, la, f3)), FadeIn(m4, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(e4), Create(iss_orbit), FadeIn(iss_m), FadeIn(g_ar), run_time=0.9)
            self.play(iss_t.animate.increment_value(0.6), FadeIn(f4), run_time=rt(t.duration - 1.7), rate_func=linear)
        iss_m.clear_updaters(); g_ar.clear_updaters()

        # ---- Ending ---------------------------------------------------------------------------------------------------
        icons = VGroup(ship(0.6), Circle(0.45, fill_color="#D5D8DC", fill_opacity=1, stroke_width=0),
                       Star(5, outer_radius=0.4, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                       VGroup(Line(DOWN * 0.5, UP * 0.5, stroke_width=6), Line(DOWN * 0.5, DOWN * 0.5 + LEFT * 0.5, stroke_color=BLACK, stroke_width=8)))
        names = ["a ship", "an eclipse", "a star", "a shadow"]
        row = VGroup(*[VGroup(ic, label(n, 26, GOLD, BOLD)).arrange(DOWN, buff=0.25) for ic, n in zip(icons, names)]).arrange(RIGHT, buff=1.2).move_to(DOWN * 0.2)
        final = Text("The Earth is not flat.", font_size=56, weight=HEAVY, color=WHITE).move_to(UP * 2.2)
        with self.say("end") as t:
            self.play(FadeOut(VGroup(m4, e4, iss_orbit, iss_m, g_ar, f4)), run_time=0.6)
            self.play(Write(final), run_time=1.0)
            self.wait(rt(t.duration * 0.35 - 1.6, 0))
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in row], lag_ratio=0.35), run_time=rt(t.duration * 0.35))

        self.outro()

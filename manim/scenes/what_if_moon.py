"""WHAT IF...? Episode 1: What if the Moon disappeared?

    manim what_if_moon.py WhatIfMoon
    python ../tools/finish_video.py ../../videos/2026-12-08_what-if-moon-disappeared_EN.mp4 \
        --clips media/videos/what_if_moon/1920p30/WhatIfMoon.mp4 \
        --srt   media/videos/what_if_moon/1920p30/WhatIfMoon.srt

Narrator: Kokoro af_heart.  Mascot (Lantern): Kokoro am_puck.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService
from lantern_mascot import Lantern, GLOW

Text.set_default(font="Inter")
CAP = dict(max_subcaption_len=34)
OCEAN, LAND, MOON, MOON_DARK, BG = "#2E86C1", "#58B368", "#D9D9D9", "#B0B0B0", "#0E1117"


def rt(x, lo=0.3):
    return max(lo, x)


def earth(r=1.3):
    ocean = Circle(r, fill_color=OCEAN, fill_opacity=1, stroke_width=0)
    lands = VGroup(
        Ellipse(width=0.9 * r, height=0.6 * r).shift(LEFT * 0.35 * r + UP * 0.3 * r),
        Ellipse(width=0.5 * r, height=0.8 * r).shift(RIGHT * 0.4 * r + DOWN * 0.25 * r),
        Ellipse(width=0.4 * r, height=0.25 * r).shift(RIGHT * 0.2 * r + UP * 0.62 * r),
    ).set_fill(LAND, 1).set_stroke(width=0)
    return VGroup(ocean, lands)


def moon(r=0.4):
    body = Circle(r, fill_color=MOON, fill_opacity=1, stroke_width=0)
    craters = VGroup(*[
        Circle(r * k, fill_color=MOON_DARK, fill_opacity=1, stroke_width=0).move_to(r * np.array(p))
        for k, p in ((0.22, (-0.3, 0.25, 0)), (0.15, (0.35, -0.1, 0)), (0.12, (-0.05, -0.42, 0)))
    ])
    return VGroup(body, craters)


def phase_icon(shift, r=0.27):
    lit = Circle(r, fill_color=MOON, fill_opacity=1, stroke_width=0)
    shadow = Circle(r * 1.02, fill_color=BG, fill_opacity=1, stroke_width=0).shift(RIGHT * shift * r)
    outline = Circle(r, stroke_color=GREY_D, stroke_width=2)
    return VGroup(lit, shadow, outline)


class WhatIfMoon(VoiceoverScene):
    def narr(self, text, sub=None):
        self.set_speech_service(self.narrator)
        return self.voiceover(text=text, subcaption=sub or text, **CAP)

    def lan_says(self, text, sub=None):
        self.set_speech_service(self.lan_voice)
        return self.voiceover(text=text, subcaption=sub or text, **CAP)

    def construct(self):
        self.narrator = KokoroService(voice="af_heart", speed=1.0)
        self.lan_voice = KokoroService(voice="am_puck", speed=1.05)
        lan = Lantern(height=2.6).move_to(RIGHT * 2.85 + DOWN * 4.15)
        self.lan = lan
        self.add_foreground_mobject(lan)

        # 0. Intro ------------------------------------------------------------------
        title = Text("WHAT IF…?", font_size=96, weight=HEAVY, color=GLOW).move_to(UP * 6.5)
        sub = Text("the Moon disappeared", font_size=50).next_to(title, DOWN, buff=0.3)
        with self.lan_says("Hey! Lantern here. Ready for a weird one?") as t:
            self.play(lan.enter(), FadeIn(title, shift=DOWN * 0.3), run_time=0.7)
            self.play(lan.talk(rt(t.duration - 1.0)))
            self.play(lan.face("happy", "smile"), run_time=0.3)

        # 1. The Moon vanishes ----------------------------------------------------
        ec = UP * 1.4
        e = earth().move_to(ec)
        m = moon().move_to(ec + RIGHT * 3)
        orbit = DashedVMobject(Circle(3, stroke_color=GREY_D, stroke_width=2).move_to(ec), num_dashes=60)
        m.add_updater(lambda mob, dt: mob.rotate(0.7 * dt, about_point=ec))
        with self.narr("What if, one night, the Moon just... disappeared?") as t:
            self.play(Write(sub), GrowFromCenter(e), Create(orbit), FadeIn(m), lan.face("normal", "smile"), run_time=1.2)
            self.play(lan.blink())
            self.wait(rt(t.duration - 2.4, 0))
            m.clear_updaters()
            self.play(Flash(m.get_center(), color=WHITE, line_length=0.5, num_lines=14, flash_radius=0.6),
                      m.animate.scale(0.01), FadeOut(orbit), lan.face("wide", "o", run_time=0.25), run_time=0.6)
        self.remove(m)

        with self.lan_says("Wait, what?!") as t:
            self.play(lan.shake(), run_time=rt(t.duration * 0.5))
            self.play(lan.talk(rt(t.duration * 0.5)))
            self.play(lan.face("wide", "o"), run_time=0.2)

        # 2. Werewolves -------------------------------------------------------------
        wolf = Text("WEREWOLVES", font_size=72, weight=HEAVY).move_to(UP * 2.6)
        stamp_txt = Text("CANCELLED", font_size=70, weight=HEAVY, color=RED)
        stamp = VGroup(stamp_txt, SurroundingRectangle(stamp_txt, color=RED, buff=0.2, stroke_width=8)).rotate(10 * DEGREES).next_to(wolf, DOWN, buff=0.5)
        with self.narr("First, the bad news. For werewolves.") as t:
            self.play(FadeOut(VGroup(title, sub, e), shift=UP * 0.5), run_time=0.5)
            self.play(FadeIn(wolf, scale=0.8), run_time=0.5)
            self.wait(rt(t.duration * 0.5 - 1.0, 0))
            self.play(FadeIn(stamp, scale=3), run_time=0.25)
            self.play(lan.face("happy", "laugh"), run_time=0.25)
            self.play(lan.bounce())
            self.play(lan.bounce(height=0.3))

        # 3. Darker nights -------------------------------------------------------------
        rng = np.random.default_rng(7)
        stars = VGroup(*[Dot([rng.uniform(-4.4, 4.4), rng.uniform(-1, 7.8), 0], radius=rng.uniform(0.015, 0.05),
                             color=WHITE, fill_opacity=0.25) for _ in range(160)])
        hills = Polygon([-5, -8, 0], [-5, -1.6, 0], [-3, -0.8, 0], [-1, -1.7, 0], [1.5, -0.6, 0], [3.5, -1.5, 0],
                        [5, -1.0, 0], [5, -8, 0], fill_color="#05070A", fill_opacity=1, stroke_width=0)
        moonlight = Rectangle(width=10, height=17, fill_color="#30406A", fill_opacity=0.35, stroke_width=0)
        sky_moon = moon(0.7).move_to(LEFT * 2 + UP * 4.5)
        sky_glow = Circle(1.5, fill_color=WHITE, fill_opacity=0.08, stroke_width=0).move_to(sky_moon)
        with self.narr("Every night would be as dark as a new moon. Only the stars would be left.") as t:
            self.play(FadeOut(VGroup(wolf, stamp)), lan.face("normal", "smile"), run_time=0.4)
            self.play(FadeIn(VGroup(moonlight, stars, hills, sky_glow, sky_moon)), run_time=0.8)
            self.wait(rt(t.duration * 0.35 - 1.2, 0))
            self.play(FadeOut(sky_moon), FadeOut(sky_glow), moonlight.animate.set_opacity(0),
                      stars.animate.set_opacity(1), lan.face("normal", "frown"), run_time=rt(t.duration * 0.45))

        with self.lan_says("Good news for lanterns, though!") as t:
            self.play(lan.glow_to(0.4, scale=1.45), lan.face("happy", "laugh"), run_time=0.6)
            self.play(lan.talk(rt(t.duration - 0.9)))
            self.play(lan.face("happy", "smile"), run_time=0.3)

        # 4. Tides ------------------------------------------------------------------
        ec = UP * 1.6
        e = earth().move_to(ec)
        bulge = Ellipse(width=2.6 + 1.3, height=2.6 + 0.1, fill_color=OCEAN, fill_opacity=0.45, stroke_width=0).move_to(ec)
        tm = moon(0.35).move_to(ec + RIGHT * 3.6)
        pull = Arrow(tm.get_left(), ec + RIGHT * 2.1, buff=0.1, color=MOON, stroke_width=5)
        tide_lbl = Text("tides", font_size=40, color=BLUE_B).next_to(bulge, DOWN, buff=0.5)
        with self.narr("Then there's the ocean. The Moon's gravity pulls the seas into bulges, "
                       "and that's what makes most of our tides.",
                       "The Moon's gravity pulls the seas into bulges: that's most of our tides.") as t:
            self.play(FadeOut(VGroup(stars, hills, moonlight)), lan.glow_to(0.14, scale=1 / 1.45),
                      lan.face("normal", "smile"), run_time=0.6)
            self.play(GrowFromCenter(e), FadeIn(tm), run_time=0.8)
            self.add(bulge); self.bring_to_front(e)
            self.play(GrowArrow(pull), GrowFromCenter(bulge), run_time=1.2)
            self.play(Write(tide_lbl), lan.blink(), run_time=0.8)
            self.play(bulge.animate.stretch(1.06, 0), rate_func=there_and_back, run_time=rt(t.duration - 3.6))

        sun = Circle(0.6, fill_color=YELLOW, fill_opacity=1, stroke_width=0).move_to(ec + LEFT * 4.2)
        half = Text("Tides: less than half", font_size=54, weight=BOLD).move_to(UP * 5.4)
        with self.narr("Without it, only the Sun's pull would remain, and tides would shrink to less than half their size.",
                       "Without it, only the Sun's pull remains: tides shrink to less than half.") as t:
            self.play(FadeOut(tm), FadeOut(pull), FadeIn(sun, shift=RIGHT), run_time=0.8)
            self.play(bulge.animate.stretch_to_fit_width(2.6 + 0.55), Write(half), lan.face("wide", "o"),
                      run_time=rt(t.duration * 0.6))

        # 5. Corals -------------------------------------------------------------------
        # new -> waxing -> full -> waning; shadow disc slides across the lit disc
        shifts = [0, -0.5, -1.0, -1.5, 9, 1.5, 1.0, 0.5]  # waxing lit on the right, waning on the left
        phases = VGroup(*[phase_icon(s) for s in shifts])
        for i, ph in enumerate(phases):  # place by the lit disc, not the bounding box
            ph.shift(UP * 1.8 + RIGHT * (i - 3.5) * 1.0 - ph[0].get_center())
        for ph in phases:  # a fully shifted shadow (full moon) would cover its neighbour
            if abs(ph[1].get_center()[0] - ph[0].get_center()[0]) > 1:
                ph[1].set_opacity(0)
        cal = Text("the coral calendar", font_size=46, color=GREY_A).next_to(phases, UP, buff=0.7)
        q = Text("?", font_size=200, weight=HEAVY, color=GLOW).move_to(phases)
        with self.narr("And many corals, which time their spawning to the moonlight, would lose their calendar.",
                       "Corals that time their spawning to the moonlight would lose their calendar.") as t:
            self.play(FadeOut(VGroup(e, bulge, sun, tide_lbl, half)), run_time=0.5)
            self.play(Write(cal), LaggedStartMap(FadeIn, phases, lag_ratio=0.12), lan.face("normal", "smile"), run_time=1.6)
            self.wait(rt(t.duration * 0.55 - 2.1, 0))
            self.play(phases.animate.set_opacity(0.12), FadeIn(q, scale=0.5), lan.face("normal", "frown"), run_time=0.8)

        # 6. The wobble --------------------------------------------------------------------
        ec = UP * 1.6
        e = earth(1.5).move_to(ec)
        tilt = ValueTracker(23.4)
        axis = always_redraw(lambda: Line(ec + rotate_vector(UP * 2.4, -tilt.get_value() * DEGREES),
                                          ec - rotate_vector(UP * 2.4, -tilt.get_value() * DEGREES),
                                          color=WHITE, stroke_width=5))
        upright = DashedLine(ec + UP * 2.4, ec + DOWN * 2.4, color=GREY_C, dash_length=0.15)
        deg = always_redraw(lambda: Text(f"tilt: {tilt.get_value():.0f}°", font_size=50, weight=BOLD)
                            .move_to(ec + DOWN * 3.1))
        steady = Text("the Moon keeps it steady", font_size=40, color=GREY_A).move_to(UP * 5.4)
        wild = Text("seasons: chaos", font_size=56, weight=HEAVY, color=RED).move_to(UP * 5.4)
        with self.narr("But the biggest change is slow. The Moon keeps Earth's tilt steady. "
                       "Without it, over millions of years, our planet could wobble far more, and the seasons could go wild.",
                       "The Moon keeps Earth's tilt steady. Without it, over millions of years, Earth could wobble far more.") as t:
            self.play(FadeOut(VGroup(cal, phases, q)), lan.face("normal", "smile"), run_time=0.5)
            self.play(GrowFromCenter(e), Create(upright), Create(axis), FadeIn(deg), FadeIn(steady), run_time=1.2)
            self.wait(rt(t.duration * 0.4 - 1.7, 0))
            self.play(FadeOut(steady), FadeIn(wild, scale=1.3), lan.face("dizzy", "flat"), run_time=0.5)
            seg = rt(t.duration * 0.6 - 0.5) / 5
            for v in (45, 8, 60, 15, 50):
                self.play(tilt.animate.set_value(v), Wiggle(lan, scale_value=1.04, rotation_angle=0.04 * TAU),
                          run_time=seg, rate_func=smooth)

        # 7. Day length ------------------------------------------------------------------------
        e2 = earth(1.3).move_to(UP * 2)
        brake = Text("The Moon is slowly braking Earth's spin", font_size=34, color=GREY_A).move_to(UP * 4.6)
        gain = Text("+0.002 s", font_size=130, weight=HEAVY, color=GLOW).move_to(DOWN * 0.9)
        per = Text("per century, without the Moon", font_size=38).next_to(gain, DOWN, buff=0.25)
        with self.narr("On the bright side, the Moon has been slowly braking Earth's spin. "
                       "Without it, days would stop getting longer, by about two milliseconds every century.",
                       "Bright side: without the Moon's brake, days stop getting longer, by about 2 ms per century.") as t:
            deg.clear_updaters(); axis.clear_updaters()
            self.play(FadeOut(VGroup(e, axis, upright, deg, wild)), lan.face("normal", "smile"), run_time=0.5)
            self.play(GrowFromCenter(e2), Write(brake), run_time=1.0)
            self.play(Rotate(e2[1], angle=-TAU, about_point=e2.get_center()), run_time=rt(t.duration * 0.45 - 1.5), rate_func=linear)
            self.play(FadeIn(gain, scale=0.6), FadeIn(per), lan.face("wide", "o"), run_time=0.7)

        with self.lan_says("Wow. Worth it.") as t:
            self.play(lan.face("half", "flat"), run_time=0.3)
            self.play(lan.talk(rt(t.duration - 0.6), speed=7))
            self.play(lan.face("half", "flat"), run_time=0.2)
        self.wait(0.6)

        # 8. Outro -------------------------------------------------------------------------------
        ec = UP * 2.0
        e3 = earth().move_to(ec)
        m3 = moon().move_to(ec + RIGHT * 2.8)
        nxt = Text("Next time:\nwhat if Earth\nstopped spinning?", font_size=48, line_spacing=1.1).move_to(DOWN * 2.3 + LEFT * 1.4)
        brand = Text("The Science Lantern", font_size=52, weight=BOLD, color=GLOW).move_to(UP * 6.2)
        with self.narr("So, let's keep the Moon. Next time: what if Earth stopped spinning? This is The Science Lantern.",
                       "So, let's keep the Moon. Next time: what if Earth stopped spinning?") as t:
            self.play(FadeOut(VGroup(e2, brake, gain, per)), run_time=0.5)
            self.play(GrowFromCenter(e3), FadeIn(m3, scale=0.2), Flash(m3.get_center(), color=WHITE), lan.face("happy", "laugh"), run_time=0.9)
            m3.add_updater(lambda mob, dt: mob.rotate(0.8 * dt, about_point=ec))
            self.play(lan.bounce())
            self.play(Write(nxt), lan.face("normal", "smile"), run_time=1.2)
            self.wait(rt(t.duration * 0.7 - 2.6, 0))
            self.play(FadeIn(brand, shift=DOWN * 0.3), lan.blink(), run_time=0.6)
        self.play(lan.bounce(height=0.3))
        self.wait(0.8)

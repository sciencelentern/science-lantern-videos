"""Youth-style Shorts, batch 8. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth08.py ShortCloserInWinter

ShortCloserInWinter   in (northern) winter, Earth is CLOSEST to the Sun: seasons come from the tilt
Facts: perihelion 3 Jan 2027 02:33 UTC, 147,104,598 km (EarthSky); aphelion early July ~152 million km;
axial tilt ~23.4 deg (NASA Space Place, "What causes the seasons?").
"""
from youth_kit import *


class ShortCloserInWinter(YouthShort):
    ACCENT = SUN
    N = {
        "hook": "Here's something weird. Right now, in the middle of winter, Earth is getting closer to the Sun.",
        "fact": "In early January, Earth reaches its closest point: about a hundred and forty-seven million kilometres. "
                "In early July, it's about a hundred and fifty-two million. That's only about three percent difference.",
        "real": "So distance isn't what makes winter. The real reason is the tilt. Earth's axis leans by about "
                "twenty-three and a half degrees.",
        "tilt": "In December, the northern half leans away from the Sun. Sunlight arrives at a low angle and spreads out, "
                "and the days are short. Less energy, so it gets cold.",
        "south": "Meanwhile, in Australia, it's summer right now! Same planet, same distance, opposite season.",
        "end": "So winter isn't when we're far from the Sun. It's when we lean away. Follow for more space science!",
    }
    CAPS = {}
    SOURCES = [
        "EarthSky, \"Earth comes closest to the Sun every year in early January\": perihelion 3 Jan 2027, 147,104,598 km",
        "timeanddate.com, perihelion and aphelion: aphelion in early July, about 152 million km",
        "NASA Space Place, \"What causes the seasons?\": axial tilt of about 23.4°",
    ]

    def earth(self, r=0.55, tilt=23.4):
        g = VGroup(Circle(radius=r, fill_color="#2E86DE", fill_opacity=1, stroke_color=WHITE, stroke_width=3),
                   Line(UP * (r + 0.35), DOWN * (r + 0.35), stroke_width=4, color=WHITE),
                   Line(LEFT * r, RIGHT * r, stroke_width=2, color=WHITE).set_opacity(0.6))
        return g.rotate(-tilt * DEGREES)

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            sn = self.emo("snowflake", 2.0).move_to(UP * 1.2 + LEFT * 2.0)
            su = self.emo("sun", 2.4).move_to(UP * 1.2 + RIGHT * 2.0)
            self.pop(sn, sound="pop_hard")
            self.slam("WINTER = CLOSER?!", SUN, UP * 4.4, 86, sound="whoosh_air")
            self.until(tr, 0.55)
            self.pop(su, sound="pop_long")
            self.play(sn.animate.shift(RIGHT * 1.2), run_time=0.6)
            q = self.emo("exploding_head", 1.6).move_to(DOWN * 2.4)
            self.pop(q, sound="pop_bubble")
        self.wipe()

        with self.say("fact") as tr:
            sun = Circle(radius=1.0, fill_color=SUN, fill_opacity=1, stroke_width=0).move_to(UP * 1.0)
            orbit = Ellipse(width=7.4, height=5.6, stroke_color=WHITE, stroke_width=2, fill_opacity=0).set_stroke(opacity=0.45).move_to(UP * 1.0 + RIGHT * 0.25)
            self.play(FadeIn(sun), Create(orbit), run_time=0.6)
            e1 = self.earth(0.32).move_to(orbit.point_from_proportion(0.5))
            self.pop(e1, sound="pop_long")
            jan = self.chip("January: 147 million km", SKY, BLACK, 38, DOWN * 2.6)
            self.pop(jan, sound=None)
            self.until(tr, 0.55)
            e2 = self.earth(0.32).move_to(orbit.point_from_proportion(0.0))
            self.pop(e2, sound="pop_long")
            jul = self.chip("July: 152 million km", HOT, BLACK, 38, DOWN * 3.5)
            self.pop(jul, sound=None)
            self.until(tr, 0.85)
            t = self.T("only ~3% difference", 52, SUN, BOLD).move_to(UP * 4.5)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(t, scale=1.4), run_time=0.3)
        self.wipe()

        with self.say("real") as tr:
            x = self.T("distance", 70, WHITE).move_to(UP * 3.6)
            cross = Line(x.get_left(), x.get_right(), stroke_width=10, color=HOT)
            self.play(FadeIn(x), run_time=0.3)
            self.sfx("whoosh_fast", -8)
            self.play(Create(cross), run_time=0.3)
            self.until(tr, 0.35)
            e = self.earth(1.2, 0).move_to(DOWN * 0.3)
            self.play(FadeIn(e), run_time=0.3)
            self.sfx("whoosh_air", -8)
            self.play(Rotate(e, -23.4 * DEGREES), run_time=0.9)
            d = self.chip("tilt ≈ 23.5°", SUN, BLACK, 56, DOWN * 2.8)
            self.pop(d, sound="pop_hard")
        self.wipe()

        with self.say("tilt") as tr:
            sun = Circle(radius=1.4, fill_color=SUN, fill_opacity=1, stroke_width=0).move_to(LEFT * 4.2 + UP * 0.8)
            e = self.earth(1.1).move_to(RIGHT * 1.6 + UP * 0.8)
            self.play(FadeIn(sun), FadeIn(e), run_time=0.4)
            n = self.T("North leans away", 46, SKY, BOLD).move_to(UP * 3.6)
            self.play(FadeIn(n), run_time=0.3)
            self.until(tr, 0.3)
            rays = VGroup(*[Arrow(LEFT * 2.6 + UP * (0.8 + y), RIGHT * 0.4 + UP * (0.8 + y), buff=0, stroke_width=4,
                                  color=SUN, max_tip_length_to_length_ratio=0.12) for y in (-0.8, -0.3, 0.2, 0.7)])
            self.sfx("whoosh_fast", -10)
            self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.15), run_time=0.7)
            self.until(tr, 0.5)
            l = self.chip("low sun + short days", SKY, BLACK, 42, DOWN * 2.2)
            self.pop(l, sound=None)
            self.until(tr, 0.8)
            c = self.emo("cold_face", 1.4).move_to(DOWN * 3.6)
            self.pop(c, sound="pop_bubble")
        self.wipe()

        with self.say("south") as tr:
            g = self.emo("globe", 2.4).move_to(UP * 1.6)
            self.pop(g, sound="pop_long")
            a = self.chip("Australia: SUMMER", HOT, BLACK, 52, DOWN * 0.8)
            self.pop(a, sound="pop_hard")
            self.until(tr, 0.5)
            s = self.emo("sun", 1.4).move_to(DOWN * 2.6 + RIGHT * 1.6)
            sn = self.emo("snowflake", 1.4).move_to(DOWN * 2.6 + LEFT * 1.6)
            self.pop(sn, s, sound="pop_long")
        self.wipe()

        with self.say("end") as tr:
            t1 = self.T("winter ≠ far away", 64, WHITE).move_to(UP * 2.6)
            t2 = self.chip("winter = leaning away", SUN, BLACK, 56, UP * 0.9)
            self.play(FadeIn(t1), run_time=0.3)
            self.until(tr, 0.3)
            self.pop(t2, sound="pop_hard")
            self.until(tr, 0.6)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)

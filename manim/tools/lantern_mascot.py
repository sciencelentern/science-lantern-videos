"""The Science Lantern mascot: a little lantern with a face.

    import sys; sys.path.insert(0, "../tools")
    from lantern_mascot import Lantern

    lan = Lantern(height=2.6).to_corner(DR)
    self.play(lan.enter())
    self.play(lan.face("wide", "o"))           # shocked
    self.play(lan.talk(2.0))                   # mouth flaps for 2 s
    self.play(lan.face("happy", "laugh"), lan.bounce())  # (face and bounce: run one after the other)
    self.play(lan.glow_to(0.35, scale=1.5))    # glow brighter

Eyes:  normal, wide, happy, dizzy, half (unimpressed)
Mouth: smile, laugh, o, frown, flat
The halo flickers on its own while the lantern is on screen.
"""
from manim import *
import numpy as np

GLOW = "#FFC94D"
METAL = "#4A5060"
INK = "#2A2118"
CHEEK = "#FF8A65"

EYE_X, EYE_Y, MOUTH_Y = 0.3, 0.14, -0.33


class Lantern(VGroup):
    def __init__(self, height=2.6, **kwargs):
        super().__init__(**kwargs)
        self.halo = Circle(radius=1.5, stroke_width=0, fill_color=GLOW, fill_opacity=0.14)
        self.handle = Arc(radius=0.32, start_angle=0, angle=PI, stroke_color=METAL, stroke_width=10).move_to(UP * 1.42)
        self.cap = Polygon([-0.85, 0.9, 0], [0.85, 0.9, 0], [0.45, 1.27, 0], [-0.45, 1.27, 0],
                           fill_color=METAL, fill_opacity=1, stroke_width=0)
        self.glass = RoundedRectangle(width=1.5, height=1.8, corner_radius=0.4, fill_color=GLOW,
                                      fill_opacity=1, stroke_color=METAL, stroke_width=8)
        self.base = RoundedRectangle(width=1.8, height=0.32, corner_radius=0.12, fill_color=METAL,
                                     fill_opacity=1, stroke_width=0).move_to(DOWN * 1.0)
        self.cheeks = VGroup(*[Ellipse(width=0.28, height=0.15, fill_color=CHEEK, fill_opacity=0.55,
                                       stroke_width=0).move_to([x * 0.52, -0.2, 0]) for x in (-1, 1)])
        self.eyes = self._eyes("normal")
        self.mouth = self._mouth("smile")
        self.add(self.halo, self.handle, self.cap, self.glass, self.base, self.cheeks, self.eyes, self.mouth)
        self.scale(height / 3.0)

        self.halo_level = 0.14
        self._t = 0.0

        def flicker(m, dt):
            self._t += dt
            m.set_fill(opacity=self.halo_level * (1 + 0.18 * np.sin(self._t * 9) + 0.08 * np.sin(self._t * 23)))

        self.halo.add_updater(flicker)

    # -- geometry helpers -------------------------------------------------------
    def _place(self, mob):
        """Move a shape built in unit (local) coordinates onto the current lantern."""
        if not hasattr(self, "glass") or not self.submobjects:
            return mob
        s = self.glass.width / 1.5
        return mob.scale(s, about_point=ORIGIN).shift(self.glass.get_center())

    def _eyes(self, kind):
        eyes = VGroup()
        for x in (-1, 1):
            p = np.array([x * EYE_X, EYE_Y, 0])
            if kind in ("normal", "wide"):
                k = 1.0 if kind == "normal" else 1.35
                ball = Ellipse(width=0.24 * k, height=0.34 * k, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(p)
                shine = Dot(p + np.array([0.04, 0.07, 0]) * k, radius=0.045 * k, color=WHITE)
                eye = VGroup(ball, shine)
            elif kind == "happy":
                eye = VGroup(Arc(radius=0.13, start_angle=0, angle=PI, stroke_color=INK, stroke_width=7).move_to(p),
                             Dot(p, radius=0.001, fill_opacity=0))
            elif kind == "dizzy":
                eye = VGroup(Line(p + [-0.12, -0.12, 0], p + [0.12, 0.12, 0], stroke_color=INK, stroke_width=7),
                             Line(p + [-0.12, 0.12, 0], p + [0.12, -0.12, 0], stroke_color=INK, stroke_width=7))
            elif kind == "half":
                eye = VGroup(Ellipse(width=0.26, height=0.12, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(p + DOWN * 0.04),
                             Line(p + [-0.16, 0.03, 0], p + [0.16, 0.03, 0], stroke_color=INK, stroke_width=6))
            else:
                raise ValueError(kind)
            eyes.add(eye)
        return self._place(eyes)

    def _mouth(self, kind):
        p = np.array([0, MOUTH_Y, 0])
        if kind == "smile":
            m = Arc(radius=0.22, start_angle=PI + 0.45, angle=PI - 0.9, stroke_color=INK, stroke_width=7)
            m.move_to(p)
        elif kind == "laugh":
            m = Arc(radius=0.26, start_angle=PI, angle=PI, stroke_color=INK, stroke_width=4,
                    fill_color=INK, fill_opacity=1).move_to(p + DOWN * 0.03)
        elif kind == "o":
            m = Ellipse(width=0.24, height=0.32, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(p + DOWN * 0.03)
        elif kind == "frown":
            m = Arc(radius=0.22, start_angle=0.45, angle=PI - 0.9, stroke_color=INK, stroke_width=7).move_to(p + DOWN * 0.04)
        elif kind == "flat":
            m = Line(LEFT * 0.17, RIGHT * 0.17, stroke_color=INK, stroke_width=7).move_to(p)
        else:
            raise ValueError(kind)
        return self._place(m)

    # -- animations ----------------------------------------------------------------
    def face(self, eyes="normal", mouth="smile", run_time=0.35):
        return AnimationGroup(Transform(self.eyes, self._eyes(eyes)),
                              Transform(self.mouth, self._mouth(mouth)), run_time=run_time)

    def talk(self, duration, speed=11):
        s = self.glass.width / 1.5
        pos = self.glass.get_center() + np.array([0, MOUTH_Y, 0]) * s

        def flap(m, a):
            h = (0.06 + 0.22 * abs(np.sin(a * duration * speed))) * s
            m.become(Ellipse(width=0.3 * s, height=h, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(pos))

        return UpdateFromAlphaFunc(self.mouth, flap, run_time=duration, rate_func=linear)

    def blink(self):
        return self.eyes.animate(rate_func=there_and_back, run_time=0.25).stretch(0.1, 1)

    def bounce(self, height=0.45, run_time=0.45):
        return self.animate(rate_func=there_and_back, run_time=run_time).shift(UP * height)

    def shake(self):
        return Wiggle(self, scale_value=1.08, rotation_angle=0.06 * TAU, run_time=0.8)

    def enter(self):
        return FadeIn(self, shift=UP * 1.5, rate_func=rush_from)

    def glow_to(self, level, scale=1.0, run_time=0.8):
        start = self.halo_level

        def set_level(_, a):
            self.halo_level = start + (level - start) * a

        return AnimationGroup(UpdateFromAlphaFunc(Mobject(), set_level),
                              self.halo.animate.scale(scale), run_time=run_time)

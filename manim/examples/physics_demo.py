"""Physics: real simulated double pendulum + electric field (manim-physics).

    manim physics_demo.py DoublePendulum
    manim physics_demo.py Dipole
"""
from manim import *
from manim_physics import *

Text.set_default(font="Inter")


class DoublePendulum(SpaceScene):
    def construct(self):
        title = Text("Chaos:\nthe double pendulum", font_size=56, line_spacing=1.1, weight=BOLD).to_edge(UP, buff=1.2)
        self.add(title)
        p = MultiPendulum(RIGHT * 2 + UP * 1, RIGHT * 3.5 + DOWN * 0.5, pivot_point=UP * 3)
        self.add(p)
        self.make_rigid_body(*p.bobs)
        p.start_swinging()
        self.add(TracedPath(p.bobs[-1].get_center, stroke_color=BLUE, stroke_width=3))
        self.wait(12)


class Dipole(Scene):
    def construct(self):
        pos = Charge(2, UP * 1.5)
        neg = Charge(-2, DOWN * 1.5)
        title = Text("Electric dipole", font_size=60, weight=BOLD).to_edge(UP, buff=1)
        field = ElectricField(pos, neg, x_range=[-4, 4, 0.6], y_range=[-6, 6, 0.6])
        self.play(Write(title))
        self.play(FadeIn(pos, scale=2), FadeIn(neg, scale=2))
        self.play(LaggedStartMap(GrowArrow, field, lag_ratio=0.002), run_time=3)
        self.wait(2)

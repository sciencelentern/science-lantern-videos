"""Comedy timing: exaggerated squash & stretch, a 'record scratch' freeze and
big impact text. Pair with sound effects in tools/add_captions.py.

    manim funny_meme.py Atom
"""
from manim import *

Text.set_default(font="Inter")


class Atom(Scene):
    def construct(self):
        q = Text("Why can't you\ntrust atoms?", font_size=64, line_spacing=1.1, weight=BOLD).to_edge(UP, buff=2)
        self.play(Write(q))

        face = VGroup(
            Circle(1.2, color=BLUE, fill_opacity=1),
            Dot(LEFT * 0.4 + UP * 0.3, radius=0.15, color=BLACK),
            Dot(RIGHT * 0.4 + UP * 0.3, radius=0.15, color=BLACK),
            Arc(0.5, start_angle=PI + 0.4, angle=PI - 0.8, color=BLACK, stroke_width=8).shift(DOWN * 0.1),
        )
        self.play(FadeIn(face, shift=UP * 6), run_time=0.5, rate_func=rush_into)
        # Squash and stretch on landing
        self.play(face.animate.stretch(1.3, 0).stretch(0.7, 1), run_time=0.1)
        self.play(face.animate.stretch(1 / 1.3, 0).stretch(1 / 0.7, 1), run_time=0.15, rate_func=there_and_back_with_pause)
        self.play(Wiggle(face, scale_value=1.15, rotation_angle=0.08 * TAU))
        self.wait(0.6)

        punch = Text("They make up\neverything.", font_size=80, weight=HEAVY, color=YELLOW, line_spacing=1.1)
        punch.to_edge(DOWN, buff=2.5)
        self.play(GrowFromCenter(punch), Flash(punch, color=YELLOW, line_length=0.6, num_lines=16), run_time=0.4)
        self.play(face.animate.rotate(PI / 10), rate_func=there_and_back, run_time=0.3)
        self.wait(1.2)

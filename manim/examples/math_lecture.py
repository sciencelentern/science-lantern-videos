"""Math lecture style: LaTeX equations morphing step by step (needs LaTeX).

    manim math_lecture.py Pythagoras
For a clickable lecture/slide deck instead of a video, see manim-slides in ../README.md.
"""
from manim import *

Text.set_default(font="Inter")


class Pythagoras(Scene):
    def construct(self):
        title = Text("Pythagoras, visually", font_size=60, weight=BOLD).to_edge(UP, buff=1.2)
        self.play(Write(title))

        a, b = 1.5, 2.0
        tri = Polygon(ORIGIN, RIGHT * b, UP * a, color=WHITE, fill_opacity=0.15).move_to(UP * 1.2 + LEFT * 0.8)
        A, B, C = tri.get_vertices()
        sq_a = Square(a, color=BLUE, fill_opacity=0.5).next_to(Line(A, C), LEFT, buff=0)
        sq_b = Square(b, color=GREEN, fill_opacity=0.5).next_to(Line(A, B), DOWN, buff=0)
        hyp = Line(B, C)
        # Square on the hypotenuse: push edge BC outward, away from the right angle A
        u = hyp.get_unit_vector()
        n = np.array([u[1], -u[0], 0])
        if np.dot(n, A - B) > 0:
            n = -n
        L = hyp.get_length()
        sq_c = Polygon(B, C, C + n * L, B + n * L, color=YELLOW, fill_opacity=0.5)
        self.play(Create(tri))
        self.play(DrawBorderThenFill(sq_a), DrawBorderThenFill(sq_b), DrawBorderThenFill(sq_c))

        eq1 = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=96).to_edge(DOWN, buff=3)
        eq1[0].set_color(BLUE); eq1[2].set_color(GREEN); eq1[4].set_color(YELLOW)
        self.play(Write(eq1))
        self.wait()

        eq2 = MathTex("c", "=", r"\sqrt{a^2 + b^2}", font_size=96).move_to(eq1)
        eq2[0].set_color(YELLOW)
        self.play(TransformMatchingTex(eq1, eq2))
        self.play(Circumscribe(eq2, color=YELLOW))
        self.wait()

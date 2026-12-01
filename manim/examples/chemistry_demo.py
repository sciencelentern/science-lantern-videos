"""Chemistry: Bohr atom models (manim-chemistry). Also has periodic tables,
2D/3D molecules from .mol/.sdf files and orbitals.

    manim chemistry_demo.py CarbonAtom
"""
from manim import *
from manim_chemistry import BohrAtom

Text.set_default(font="Inter")


class CarbonAtom(Scene):
    def construct(self):
        title = Text("Carbon\n6 protons · 6 electrons", font_size=56, line_spacing=1.1, weight=BOLD).to_edge(UP, buff=1.2)
        atom = BohrAtom(e=6, p=6, n=6).scale(1.3)
        self.play(Write(title))
        self.play(FadeIn(atom, scale=0.5))
        self.play(Rotate(atom, angle=TAU, run_time=4, rate_func=linear))
        self.wait()

"""Why is the sky blue? -- Rayleigh scattering, 3Blue1Brown-style (Manim CE).

Render:  manim -qh sky_blue.py SkyBlue
Preview: manim -ql sky_blue.py SkyBlue
"""
from manim import *
import numpy as np

LANTERN = "#FFC94D"
Text.set_default(font="Inter")


class SkyBlue(Scene):
    def construct(self):
        # --- Title ----------------------------------------------------------
        title = Text("Why is the\nsky blue?", font_size=72, weight=BOLD, line_spacing=1.1)
        title.to_edge(UP, buff=1.2)
        self.play(Write(title), run_time=1.5)

        # --- Sun emitting white light --------------------------------------
        sun = Circle(radius=0.7, color=LANTERN, fill_opacity=1).shift(LEFT * 3 + UP * 3)
        glow = Circle(radius=1.1, color=LANTERN, fill_opacity=0.2, stroke_width=0).move_to(sun)
        self.play(FadeIn(glow, scale=0.5), GrowFromCenter(sun))

        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        waves = VGroup()
        for i, c in enumerate(colors):
            wl = 1.6 - i * 0.2  # longer wavelength for red
            w = FunctionGraph(
                lambda x, wl=wl: 0.15 * np.sin(2 * PI * x / wl),
                x_range=[0, 5], color=c, stroke_width=4,
            )
            w.rotate(-PI / 5).next_to(sun, DR, buff=0.1).shift(DOWN * i * 0.18)
            waves.add(w)
        self.play(LaggedStart(*[Create(w) for w in waves], lag_ratio=0.1), run_time=2)

        label = Text("Sunlight = all colours", font_size=36, color=GREY_A)
        label.next_to(waves, DOWN, buff=0.4)
        self.play(FadeIn(label, shift=UP * 0.3))
        self.wait(0.5)

        # --- Air molecule scatters blue ------------------------------------
        self.play(FadeOut(VGroup(label)), waves.animate.set_opacity(0.25))
        mol = Dot(radius=0.18, color=WHITE).move_to(ORIGIN + DOWN * 0.5)
        mol_lbl = Text("air molecule (N₂, O₂)", font_size=30, color=GREY_B).next_to(mol, DOWN, buff=2.6)
        self.play(FadeIn(mol, scale=3), FadeIn(mol_lbl))

        rays = VGroup(*[
            Arrow(mol.get_center(), mol.get_center() + 2.2 * np.array([np.cos(a), np.sin(a), 0]),
                  buff=0.2, color=BLUE, stroke_width=6)
            for a in np.linspace(0, TAU, 9)[:-1]
        ])
        red_pass = Arrow(mol.get_center() + LEFT * 2.5, mol.get_center() + RIGHT * 3.5,
                         buff=0, color=RED, stroke_width=6)
        self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.08), run_time=1.5)
        self.play(GrowArrow(red_pass))
        note = Text("Blue scatters everywhere.\nRed mostly passes through.",
                    font_size=34, line_spacing=1.2).to_edge(DOWN, buff=3.5)
        self.play(Write(note))
        self.wait(1)

        # --- The 1/λ⁴ law as a graph ---------------------------------------
        self.play(*[FadeOut(m) for m in [sun, glow, waves, mol, mol_lbl, rays, red_pass, note]])

        axes = Axes(
            x_range=[400, 700, 100], y_range=[0, 1.1, 0.5],
            x_length=7, y_length=5, tips=False,
            axis_config={"color": GREY_B, "include_numbers": False},
        ).shift(DOWN * 0.5)
        x_lbl = Text("wavelength (nm)", font_size=28, color=GREY_B).next_to(axes, DOWN, buff=0.75)
        y_lbl = Text("scattering", font_size=28, color=GREY_B).rotate(PI / 2).next_to(axes, LEFT, buff=0.2)
        ticks = VGroup(*[Text(str(v), font_size=24, color=GREY_B).next_to(axes.c2p(v, 0), DOWN, buff=0.15)
                         for v in (400, 500, 600, 700)])

        spectrum = [PURPLE, BLUE, TEAL, GREEN, YELLOW, ORANGE, RED]
        edges = np.linspace(400, 700, len(spectrum) + 1)
        curve = VGroup(*[
            axes.plot(lambda l: (400 / l) ** 4, x_range=[a, b], stroke_width=7, color=c)
            for a, b, c in zip(edges[:-1], edges[1:], spectrum)
        ])

        law = Text("Scattering ∝ 1 / λ⁴", font_size=54, color=LANTERN).next_to(axes, UP, buff=0.8)
        self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl), FadeIn(ticks))
        self.play(Write(law))
        self.play(Create(curve, lag_ratio=1), run_time=2)

        # Tracker comparing blue vs red
        b = Dot(axes.c2p(450, (400 / 450) ** 4), color=BLUE, radius=0.12)
        r = Dot(axes.c2p(700, (400 / 700) ** 4), color=RED, radius=0.12)
        self.play(FadeIn(b, scale=2), FadeIn(r, scale=2))
        ratio = Text("Blue scatters ~6×\nmore than red", font_size=44, line_spacing=1.2).next_to(axes, DOWN, buff=1.5)
        self.play(Write(ratio))
        self.wait(1.5)

        # --- Outro ----------------------------------------------------------
        self.play(*[FadeOut(m) for m in self.mobjects])
        outro = Text("The Science Lantern", font_size=60, color=LANTERN, weight=BOLD)
        self.play(FadeIn(outro, scale=1.2))
        self.wait(1)

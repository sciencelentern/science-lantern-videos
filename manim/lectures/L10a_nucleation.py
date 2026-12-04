"""Metallurgy Lecture 10, Workshop 10A: nucleation calculations, step by step (16:9, narrated).

    cd manim/lectures
    manim L10a_nucleation.py L10aNucleation

Data: pure Ni (Callister Table 10.1 / Example 10.1): dHf = -2.53e9 J/m^3, gamma = 0.255 J/m^2, Tm = 1455 C = 1728 K,
      homogeneous undercooling dT = 319 C; FCC, a = 0.360 nm, 4 atoms per cell.
Numbers (checked with Python):
  Ex1  dGv = -2.53e9 x 319 / 1728 = -4.67e8 J/m^3
  Ex2  r* = 2 x 0.255 / 4.67e8 = 1.09 nm;  dG* = 16 pi 0.255^3 / (3 x (4.67e8)^2) = 1.27e-18 J
  Ex3  V* = (4/3) pi r*^3 = 5.45e-27 m^3;  a^3 = 4.67e-29 m^3 -> 117 cells -> 468 atoms
  Ex4  dT = 100 C: r* = 3.48 nm, dG* = 1.30e-17 J (about 10 x higher: (319/100)^2 = 10.2)
  Ex5  heterogeneous, theta = 60 deg: S = 0.156 -> dG*het = 1.99e-19 J
  Try  dT = 200 C: dGv = -2.93e8 J/m^3, r* = 1.74 nm, dG* = 3.24e-18 J
"""
from met_workshop import *

N = {
    "intro": "In lecture ten, we met the nucleation barrier: a critical radius, and an energy hump. In this workshop we put "
             "numbers on it, for pure nickel, step by step. You'll see why a nucleus is only a few hundred atoms, and why "
             "undercooling matters so much.",
    "map": "This is workshop ten A, the first of two workshops for lecture ten.",
    "tools": "The toolbox. First, the driving force per unit volume: delta G v equals delta H f times delta T, over T m. "
             "Then the critical radius: r star equals minus two gamma over delta G v. And the barrier: delta G star equals "
             "sixteen pi gamma cubed, over three delta G v squared. To count atoms, divide the nucleus volume by the unit "
             "cell volume, and multiply by the atoms per cell.",
    "data": "Our data, for pure nickel. Latent heat of fusion: minus two point five three times ten to the nine joules per "
            "cubic metre. Surface energy: zero point two five five joules per square metre. Melting point: fourteen fifty-five "
            "Celsius, which is seventeen twenty-eight kelvin. And for homogeneous nucleation, an undercooling of three "
            "hundred nineteen degrees.",
    "method": "The method. Step one: convert T m to kelvin. Step two: compute delta G v, which is negative. Step three: r "
              "star and delta G star. Step four: check units and signs: r star in nanometres, and positive.",
    "e1a": "Example one. Compute the driving force, delta G v, for nickel at an undercooling of three hundred nineteen degrees.",
    "e1b": "Delta G v equals minus two point five three times ten to the nine, times three nineteen, over seventeen "
           "twenty-eight. That's minus four point six seven times ten to the eight joules per cubic metre. Negative, as it "
           "should be: the solid is more stable.",
    "e2a": "Example two. Find the critical radius and the energy barrier.",
    "e2b": "R star equals minus two times zero point two five five, over minus four point six seven times ten to the eight. "
           "The minus signs cancel: one point zero nine times ten to the minus nine metres. One point zero nine nanometres.",
    "e2c": "Delta G star equals sixteen pi, times zero point two five five cubed, over three times four point six seven times "
           "ten to the eight, squared. That's one point two seven times ten to the minus eighteen joules.",
    "e3a": "Example three. How many atoms are in that critical nucleus? Nickel is FCC, with a lattice parameter of zero point "
           "three six zero nanometres.",
    "e3b": "The nucleus volume: four thirds pi r star cubed: five point four five times ten to the minus twenty-seven cubic "
           "metres. One unit cell: a cubed, four point six seven times ten to the minus twenty-nine. So about one hundred "
           "seventeen unit cells. With four atoms per FCC cell: about four hundred sixty-eight atoms. A nucleus is tiny.",
    "e4a": "Example four. What if the undercooling were only one hundred degrees?",
    "e4b": "Delta G v shrinks by the factor three nineteen over one hundred. So r star grows by the same factor: three point "
           "four eight nanometres. And delta G star grows by that factor squared, about ten: one point three zero times ten "
           "to the minus seventeen joules. Ten times harder. That's why homogeneous nucleation needs deep undercooling.",
    "e5a": "Example five. Now let the nucleus form on a mould wall, with a contact angle of sixty degrees.",
    "e5b": "S of sixty degrees: two plus a half, times one minus a half, squared, over four: zero point one five six. "
           "Delta G star heterogeneous equals zero point one five six times one point two seven times ten to the minus "
           "eighteen: about two times ten to the minus nineteen joules. Six times lower.",
    "traps": "Exam traps. One: T m in kelvin. Delta T is a difference, so it's the same in Celsius or kelvin. Two: delta H f "
             "is negative, so delta G v is negative, and r star comes out positive. Three: square delta G v in the "
             "barrier, including its power of ten. Four: per unit volume and per unit area: joules per cubic metre, joules "
             "per square metre.",
    "try_q": "Your turn. Nickel again, with an undercooling of two hundred degrees. Find delta G v, r star and delta G star. "
             "Pause the video.",
    "try_a": "Delta G v equals minus two point five three times ten to the nine times two hundred, over seventeen twenty-"
             "eight: minus two point nine three times ten to the eight. R star equals one point seven four nanometres. "
             "Delta G star equals three point two four times ten to the minus eighteen joules.",
    "summary": "Let's summarise. Delta G v equals delta H f delta T over T m, with T m in kelvin. R star equals minus two "
               "gamma over delta G v. Delta G star equals sixteen pi gamma cubed over three delta G v squared. Halve the "
               "undercooling: r star doubles, the barrier quadruples. A surface multiplies the barrier by S of theta.",
    "next": "In workshop ten B, we calculate how fast transformations run, with the Avrami equation, and read real paths "
            "on a TTT diagram. This is The Science Lantern.",
}
CAPS = {
    "tools": "ΔGv = ΔHf ΔT / Tm.   r* = −2γ/ΔGv.   ΔG* = 16πγ³/(3ΔGv²).   atoms = (V*/a³) × atoms per cell.",
    "data": "Ni: ΔHf = −2.53 × 10⁹ J/m³,  γ = 0.255 J/m²,  Tm = 1455 °C = 1728 K,  ΔT = 319 °C  (Callister).",
    "e1b": "ΔGv = −2.53 × 10⁹ × 319 / 1728 = −4.67 × 10⁸ J/m³.",
    "e2b": "r* = −2(0.255)/(−4.67 × 10⁸) = 1.09 × 10⁻⁹ m = 1.09 nm.",
    "e2c": "ΔG* = 16π(0.255)³ / (3 × (4.67 × 10⁸)²) = 1.27 × 10⁻¹⁸ J.",
    "e3b": "V* = 5.45 × 10⁻²⁷ m³;  a³ = 4.67 × 10⁻²⁹ m³ → 117 cells × 4 = 468 atoms.",
    "e4b": "ΔT = 100 °C: r* = 3.48 nm,  ΔG* = 1.30 × 10⁻¹⁷ J  (about 10× higher).",
    "e5b": "S(60°) = 0.156 → ΔG*het = 0.156 × 1.27 × 10⁻¹⁸ ≈ 1.99 × 10⁻¹⁹ J.",
    "try_q": "Ni, ΔT = 200 °C:  ΔGv?  r*?  ΔG*?",
    "try_a": "ΔGv = −2.93 × 10⁸ J/m³;  r* = 1.74 nm;  ΔG* = 3.24 × 10⁻¹⁸ J.",
}

X0, W = -6.2, 12.4


class L10aNucleation(Workshop):
    NUM, LETTER = 10, "A"
    TITLE, SUBTITLE = "Nucleation Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 10, Table 10.1, Example 10.1",
               "D.A. Porter, K.E. Easterling & M.Y. Sherif, Phase Transformations in Metals and Alloys, 3rd ed., CRC Press (2009), ch. 4"]

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def run_lines(self, t, lines, fracs, run=0.9):
        for m, fr in zip(lines, fracs):
            self.at(t, fr)
            self.play(Write(m), run_time=run)

    def head(self, lbl, txt, given):
        h = self.ex_head(lbl, txt, x0=X0, y=2.55, w=W)
        g = T(given, 26, GOLD, BOLD)
        fitw(g, W)
        g.move_to([X0 + 0.3 + g.width / 2, 1.95, 0])
        return VGroup(h, g)

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][0], color=GOLD, scale_factor=1.04), run_time=1.0)

        tb = VGroup(MathTex(r"\Delta G_v = \frac{\Delta H_f\,\Delta T}{T_m}", font_size=52),
                    MathTex(r"r^* = -\frac{2\gamma}{\Delta G_v}", font_size=52, color=GOLD),
                    MathTex(r"\Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta G_v^2}", font_size=52, color=GOLD),
                    MathTex(r"n_{atoms} = \frac{\tfrac{4}{3}\pi r^{*3}}{a^3} \times (\text{atoms per cell})", font_size=44)).arrange(DOWN, buff=0.4).move_to(DOWN * 0.05)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.3, 0.48, 0.75)):
                self.at(t, f)
                self.play(Write(tb[k]), run_time=1.0)

        dt = self.table(["quantity (pure Ni)", "value"], [["latent heat ΔHf", "−2.53 × 10⁹ J/m³"], ["surface energy γ", "0.255 J/m²"],
                                                          ["melting point Tm", "1455 °C = 1728 K"], ["undercooling ΔT (homogeneous)", "319 °C"],
                                                          ["FCC lattice parameter a", "0.360 nm"]], [6.2, 4.6], size=28).move_to(DOWN * 0.1)
        src = T("data: Callister, Table 10.1", 20, GREY_A, BOLD).next_to(dt, DOWN, buff=0.3)
        with self.say("data") as t:
            self.clear()
            self.set_chapter(2, "The data")
            self.play(FadeIn(dt[0]), Create(dt[1]), FadeIn(src), run_time=0.6)
            for k, f in enumerate((0.05, 0.35, 0.55, 0.78)):
                self.at(t, f)
                self.play(FadeIn(dt[2 + k], shift=RIGHT * 0.2), run_time=0.5)
            self.play(FadeIn(dt[6], shift=RIGHT * 0.2), run_time=0.5)

        mc = self.method_card(["Tm → kelvin", "ΔGv (negative)", "r*, then ΔG*", "check signs and units"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.5, 0.72)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- examples -----------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Driving force for Ni at ΔT = 319 °C", "given:  ΔHf = −2.53 × 10⁹ J/m³,  Tm = 1728 K,  ΔT = 319 °C")
        l1 = self.math_lines([r"\Delta G_v = \frac{(-2.53 \times 10^{9})(319)}{1728}",
                              r"\Delta G_v = -4.67 \times 10^{8}\ \text{J/m}^3",
                              r"\text{negative} \Rightarrow \text{solid is more stable}\ \checkmark"], x0=-4.6, top=1.25, size=46, w=9.5, buff=0.5)
        l1[1].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.45, 0.78], run=1.1)

        h2 = self.head("EXAMPLE 2", "Critical radius and energy barrier", "given:  γ = 0.255 J/m²,  ΔGv = −4.67 × 10⁸ J/m³")
        l2 = self.math_lines([r"r^* = -\frac{2(0.255)}{-4.67 \times 10^{8}} = 1.09 \times 10^{-9}\ \text{m}",
                              r"r^* = 1.09\ \text{nm}",
                              r"\Delta G^* = \frac{16\pi (0.255)^3}{3\,(4.67 \times 10^{8})^2}",
                              r"\Delta G^* = 1.27 \times 10^{-18}\ \text{J}"], x0=-4.6, top=1.3, size=44, w=9.5, buff=0.38)
        l2[1].set_color(GOLD)
        l2[3].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2[:2], [0.05, 0.75], run=1.2)
        with self.say("e2c") as t:
            self.run_lines(t, l2[2:], [0.02, 0.6], run=1.2)

        h3 = self.head("EXAMPLE 3", "How many atoms in the critical nucleus?", "given:  r* = 1.09 nm,  FCC,  a = 0.360 nm,  4 atoms per cell")
        sph = Circle(1.25, fill_color="#F5B041", fill_opacity=0.35, stroke_color="#F5B041", stroke_width=4).move_to(LEFT * 4.5 + DOWN * 0.4)
        grid = VGroup(*[Square(0.36, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.5).move_to(sph.get_center() + np.array([x, y, 0]))
                        for x in np.arange(-1.08, 1.1, 0.36) for y in np.arange(-1.08, 1.1, 0.36) if x * x + y * y < 1.25 ** 2 * 0.8])
        rl = MathTex(r"r^*", font_size=36, color=GOLD).next_to(sph, UP, buff=0.1)
        l3 = self.math_lines([r"V^* = \tfrac{4}{3}\pi (1.09 \times 10^{-9})^3 = 5.45 \times 10^{-27}\ \text{m}^3",
                              r"a^3 = (0.360 \times 10^{-9})^3 = 4.67 \times 10^{-29}\ \text{m}^3",
                              r"\frac{V^*}{a^3} \approx 117\ \text{unit cells}",
                              r"n \approx 117 \times 4 \approx 468\ \text{atoms}"], x0=-2.6, top=1.3, size=40, w=8.8, buff=0.38)
        l3[3].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
            self.at(t, 0.4)
            self.play(FadeIn(sph), FadeIn(grid), FadeIn(rl), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.3, 0.55, 0.75], run=1.1)

        h4 = self.head("EXAMPLE 4", "Less undercooling: ΔT = 100 °C", "given:  same Ni data,  ΔT = 100 °C instead of 319 °C")
        l4 = self.math_lines([r"\Delta G_v \propto \Delta T:\ \text{smaller by } \tfrac{319}{100} = 3.19",
                              r"r^* \propto \frac{1}{\Delta T}:\ 1.09 \times 3.19 = 3.48\ \text{nm}",
                              r"\Delta G^* \propto \frac{1}{\Delta T^2}:\ 1.27 \times 10^{-18} \times 3.19^2 = 1.30 \times 10^{-17}\ \text{J}",
                              r"\approx 10 \times \text{harder}"], x0=-5.4, top=1.3, size=42, w=11.0, buff=0.42)
        l4[3].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.25, 0.48, 0.75], run=1.1)

        h5 = self.head("EXAMPLE 5", "Heterogeneous nucleation on a wall, θ = 60°", "given:  ΔG*hom = 1.27 × 10⁻¹⁸ J,  θ = 60°")
        l5 = self.math_lines([r"S(\theta) = \frac{(2 + \cos 60^\circ)(1 - \cos 60^\circ)^2}{4} = \frac{(2.5)(0.25)}{4} = 0.156",
                              r"\Delta G^*_{het} = 0.156 \times 1.27 \times 10^{-18}",
                              r"\Delta G^*_{het} \approx 1.99 \times 10^{-19}\ \text{J} \quad (\approx 6\times \text{lower})"], x0=-5.4, top=1.25, size=42, w=11.0, buff=0.5)
        l5[2].set_color(GOLD)
        with self.say("e5a") as t:
            self.clear()
            self.play(FadeIn(h5), run_time=0.8)
        with self.say("e5b") as t:
            self.run_lines(t, l5, [0.02, 0.45, 0.7], run=1.2)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  Tm in kelvin;  ΔT is the same in °C or K", 30, WHITE, BOLD),
                    T("2.  ΔHf < 0 → ΔGv < 0 → r* > 0", 30, WHITE, BOLD),
                    T("3.  square ΔGv, power of ten included", 30, WHITE, BOLD),
                    T("4.  units: J/m³ (volume), J/m² (surface)", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.35, 0.6, 0.78)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Pure Ni with an undercooling of 200 °C.\nFind ΔGv, r* and ΔG*.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\Delta G_v = \frac{(-2.53 \times 10^{9})(200)}{1728} = -2.93 \times 10^{8}\ \text{J/m}^3",
                              r"r^* = \frac{2(0.255)}{2.93 \times 10^{8}} = 1.74\ \text{nm}",
                              r"\Delta G^* = 3.24 \times 10^{-18}\ \text{J}"], x0=-5.0, top=1.1, size=44, w=10.5, buff=0.45)
        la[1].set_color(GOLD)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.5, 0.75], run=1.1)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\Delta G_v = \frac{\Delta H_f \Delta T}{T_m} \qquad r^* = -\frac{2\gamma}{\Delta G_v} \qquad \Delta G^* = \frac{16\pi\gamma^3}{3\Delta G_v^2}", font_size=46, color=GOLD),
                    T("half the undercooling → r* × 2, barrier × 4", 30, WHITE, HEAVY),
                    T("a surface multiplies the barrier by S(θ)", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.6)
            self.at(t, 0.6)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.85)
            self.play(FadeIn(sm[2]), run_time=0.5)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 10B", "#5DADE2", 28), T("Avrami & TTT paths", 56, WHITE, HEAVY),
                     T("how fast, and what forms", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

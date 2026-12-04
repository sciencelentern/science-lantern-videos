"""Metallurgy Lecture 04, Workshop 4A: Fick's first law and the Arrhenius law, step by step (16:9, narrated).

    cd manim/lectures
    manim L04a_fick1_arrhenius.py L04aFick1Arrhenius

Numbers (checked with Python):
  Ex1  2 mm sheet, 1.2 -> 0.4 kg/m3, D = 5.9e-12      -> dC/dx = -400 kg/m4, J = 2.36e-9 kg/(m2 s)
  Ex2  4 mm sheet, 2.0 -> 0.2 kg/m3, J = 1.8e-8        -> dC/dx = -450, D = 4.0e-11 m2/s
  Ex3  C in alpha-Fe, 600 C: Qd/RT = 87400/(8.314*873) = 12.04, exp = 5.9e-6, D = 6.5e-12 m2/s
  Ex4  D = 5.5e-14 (600 C), 3.9e-13 (700 C): ln ratio = 1.959, 1/T1 - 1/T2 = 1.177e-4 -> Qd = 138 kJ/mol, D0 = 1.0e-5 m2/s
  Try  C in gamma-Fe, D = 2.0e-11: ln(D0/D) = 13.96 -> T = 148000/(8.314*13.96) = 1276 K = 1003 C
"""
from met_workshop import *

N = {
    "intro": "In lecture four, we met two equations you'll use in almost every diffusion exam question: Fick's first law, "
             "for steady flow, and the Arrhenius law, for how fast atoms move at a given temperature. In this workshop "
             "we'll use both, forwards and backwards. Slowly, step by step.",
    "map": "This is workshop four A, the first of two workshops for lecture four.",
    "f1": "Fick's first law: J equals minus D, d C by d x. Picture a sheet of metal. On one face, the concentration is C A. "
          "On the other face, it's C B. In steady state, the profile between them is a straight line, so the gradient is "
          "simply C B minus C A, over x B minus x A.",
    "units": "Units matter. Concentration in kilograms per cubic metre, distance in metres, so the gradient is in "
             "kilograms per metre to the fourth. D is in square metres per second. The flux J comes out in kilograms "
             "per square metre per second. Most mistakes come from millimetres: always convert to metres first.",
    "method1": "So, the method for Fick's first law. Step one: convert all distances to metres. Step two: the gradient, "
               "C B minus C A over x B minus x A, taking B as the deeper point. Step three: J equals minus D times the "
               "gradient. Step four: check the sign: the flux must point from high to low concentration.",
    "e1a": "Example one. Carbon diffuses through an iron sheet two millimetres thick, at nine hundred degrees, where D is "
           "five point nine times ten to the minus twelve square metres per second. The carbon concentration is one "
           "point two kilograms per cubic metre on one face and zero point four on the other. Find the flux.",
    "e1b": "Step one: two millimetres is two times ten to the minus three metres. Step two: the gradient is zero point four "
           "minus one point two, which is minus zero point eight, over two times ten to the minus three: minus four "
           "hundred kilograms per metre to the fourth. Step three: J is minus five point nine times ten to the minus "
           "twelve, times minus four hundred. That's two point three six times ten to the minus nine kilograms per "
           "square metre per second. Positive: from the rich face to the poor face. Good.",
    "e2a": "Example two goes backwards. A sheet four millimetres thick carries a steady flux of one point eight times ten "
           "to the minus eight kilograms per square metre per second. The concentrations on the two faces are two point "
           "zero and zero point two kilograms per cubic metre. What is D?",
    "e2b": "Rearrange: D equals minus J divided by the gradient. The gradient is zero point two minus two point zero, that's "
           "minus one point eight, over four times ten to the minus three: minus four hundred and fifty. So D is one point "
           "eight times ten to the minus eight, over four hundred and fifty: four point zero times ten to the minus eleven "
           "square metres per second.",
    "arr": "Now the temperature. D equals D zero times the exponential of minus Q d over R T. Q d is in joules per mole: "
           "if a table gives kilojoules, multiply by a thousand. R is eight point three one four. T in kelvin.",
    "method2": "The method for the Arrhenius law. Step one: T in kelvin. Step two: Q d in joules per mole. Step three: "
               "compute Q d over R T: a plain number, usually between ten and forty. Step four: D equals D zero times "
               "the exponential of minus that number.",
    "e3a": "Example three. Carbon in BCC iron has D zero equal to one point one times ten to the minus six square metres "
           "per second, and Q d equal to eighty-seven point four kilojoules per mole. Find D at six hundred degrees.",
    "e3b": "Step one: six hundred plus two seventy-three is eight hundred and seventy-three kelvin. Step two: eighty-seven "
           "thousand four hundred joules per mole. Step three: eighty-seven thousand four hundred, over eight point three "
           "one four times eight seven three: twelve point zero four. Step four: the exponential of minus twelve point "
           "zero four is five point nine times ten to the minus six. Times D zero: D is six point five times ten to the "
           "minus twelve square metres per second.",
    "e4a": "Example four is the classic exam question. D is measured at two temperatures: five point five times ten to "
           "the minus fourteen at six hundred degrees, and three point nine times ten to the minus thirteen at seven "
           "hundred. Find Q d and D zero. The trick: write the Arrhenius law at both temperatures, and divide. D zero "
           "cancels.",
    "e4b": "That gives: Q d equals R, times the natural log of D two over D one, divided by one over T one, minus one over "
           "T two. The ratio D two over D one is seven point zero nine; its natural log is one point nine five nine. One "
           "over eight seven three, minus one over nine seven three, is one point one seven seven times ten to the minus "
           "four.",
    "e4c": "So Q d is eight point three one four times one point nine five nine, divided by one point one seven seven times "
           "ten to the minus four: one hundred and thirty-eight thousand joules per mole, a hundred and thirty-eight "
           "kilojoules. Then put it back into either equation: D zero equals D one times the exponential of Q d over R "
           "T one. That's about one times ten to the minus five square metres per second.",
    "traps": "Exam traps. One: millimetres to metres before Fick's first law. Two: kilojoules to joules before Arrhenius. "
             "Three: kelvin, always. Four: natural log, not log base ten, unless you use two point three R. And a "
             "sanity check: Q d over R T is usually between ten and forty.",
    "try_q": "Your turn. Carbon in FCC iron has D zero of two point three times ten to the minus five, and Q d of one "
             "hundred and forty-eight kilojoules per mole. At what temperature is D equal to two times ten to the minus "
             "eleven? Hint: take the log, and solve for T. Pause the video.",
    "try_a": "Take logs: Q d over R T equals the natural log of D zero over D. D zero over D is one point one five times ten "
             "to the six, and its log is thirteen point nine six. So T equals one hundred forty-eight thousand, over eight "
             "point three one four times thirteen point nine six: twelve seventy-six kelvin. About one thousand degrees "
             "Celsius.",
    "summary": "Let's summarise. Fick's first law: J equals minus D times the gradient, in metres. The Arrhenius law: D "
               "equals D zero times e to the minus Q d over R T, in joules and kelvin. And with two measurements, divide "
               "to find Q d.",
    "next": "In workshop four B, we'll tackle Fick's second law and the error function table, step by step. This is The "
            "Science Lantern.",
}
CAPS = {
    "f1": "Fick's first law: J = −D dC/dx. Steady state: dC/dx = (C_B − C_A)/(x_B − x_A).",
    "units": "C in kg/m³, x in m → dC/dx in kg/m⁴. D in m²/s → J in kg/(m²·s).",
    "e1b": "dC/dx = (0.4 − 1.2)/(2×10⁻³) = −400 kg/m⁴. J = −(5.9×10⁻¹²)(−400) = 2.36×10⁻⁹ kg/(m²·s).",
    "e2b": "dC/dx = (0.2 − 2.0)/(4×10⁻³) = −450 kg/m⁴. D = −J/(dC/dx) = 1.8×10⁻⁸/450 = 4.0×10⁻¹¹ m²/s.",
    "arr": "D = D0 exp(−Qd/RT). Qd in J/mol, R = 8.314 J/(mol·K), T in K.",
    "e3b": "T = 873 K. Qd/RT = 87 400/(8.314 × 873) = 12.04. e⁻¹²·⁰⁴ = 5.9×10⁻⁶. D = 1.1×10⁻⁶ × 5.9×10⁻⁶ = 6.5×10⁻¹² m²/s.",
    "e4b": "Qd = R ln(D2/D1) / (1/T1 − 1/T2). D2/D1 = 7.09, ln = 1.959. 1/873 − 1/973 = 1.177×10⁻⁴ K⁻¹.",
    "e4c": "Qd = 8.314 × 1.959 / 1.177×10⁻⁴ ≈ 138 kJ/mol. D0 = D1 exp(Qd/RT1) ≈ 1.0×10⁻⁵ m²/s.",
    "try_q": "C in γ-Fe: D0 = 2.3×10⁻⁵ m²/s, Qd = 148 kJ/mol. At what T is D = 2.0×10⁻¹¹ m²/s?",
    "try_a": "Qd/RT = ln(D0/D) = ln(1.15×10⁶) = 13.96. T = 148 000/(8.314 × 13.96) ≈ 1276 K ≈ 1003 °C.",
}

X0, W = -6.2, 12.4
HOT = "#F5B041"


class L04aFick1Arrhenius(Workshop):
    NUM, LETTER = 4, "A"
    TITLE, SUBTITLE = "Fick's First Law & Arrhenius", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 5",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 5",
               "Diffusion data (D0, Qd): Callister Table 5.2"]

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

    def sheet(self, cA, cB, thick, c=LEFT * 4.3 + DOWN * 0.3):
        """Small schematic: a sheet with C_A on the left face and C_B on the right, linear profile above."""
        sh = Rectangle(width=2.2, height=2.6, fill_color="#34495E", fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(c)
        prof = Line(sh.get_corner(UL) + DOWN * 0.35, sh.get_corner(UR) + DOWN * 1.9, stroke_color=HOT, stroke_width=6)
        la = MathTex(cA, font_size=36, color=HOT).next_to(sh.get_corner(UL), LEFT, buff=0.12).shift(DOWN * 0.35)
        lb = MathTex(cB, font_size=36, color=HOT).next_to(sh.get_corner(UR), RIGHT, buff=0.12).shift(DOWN * 1.9)
        br = BraceBetweenPoints(sh.get_corner(DL), sh.get_corner(DR), DOWN, color=GREY_B)
        bt = T(thick, 22, GREY_A, BOLD).next_to(br, DOWN, buff=0.1)
        ja = Arrow(sh.get_left() + RIGHT * 0.25 + DOWN * 0.7, sh.get_right() + LEFT * 0.25 + DOWN * 0.7, buff=0, color=GOLD, stroke_width=7)
        jl = MathTex("J", font_size=40, color=GOLD).next_to(ja, UP, buff=0.05)
        return VGroup(sh, prof, la, lb, br, bt, ja, jl)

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

        # ---- Fick I recap -------------------------------------------------------------------------------------------------
        sk = self.sheet("C_A", "C_B", "thickness")
        xa = MathTex("x_A", font_size=34, color=GREY_A).next_to(sk[0].get_corner(UL), UP, buff=0.1)
        xb = MathTex("x_B", font_size=34, color=GREY_A).next_to(sk[0].get_corner(UR), UP, buff=0.1)
        f1 = MathTex(r"J = -D\,\frac{dC}{dx}", font_size=72, color=GOLD).move_to(RIGHT * 2.4 + UP * 1.3)
        gr = MathTex(r"\frac{dC}{dx} = \frac{C_B - C_A}{x_B - x_A}", font_size=60).move_to(RIGHT * 2.4 + DOWN * 0.6)
        grl = T("steady state: a straight line", 26, GREY_A, BOLD).next_to(gr, DOWN, buff=0.35)
        with self.say("f1") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Fick's first law")
            self.play(Write(f1), run_time=1.2)
            self.at(t, 0.3)
            self.play(FadeIn(sk), FadeIn(xa), FadeIn(xb), run_time=1.0)
            self.at(t, 0.65)
            self.play(Write(gr), FadeIn(grl), run_time=1.2)

        ut = self.table(["quantity", "symbol", "SI unit"],
                        [["concentration", "C", "kg/m³"], ["distance", "x", "m   (not mm!)"], ["gradient", "dC/dx", "kg/m⁴"],
                         ["diffusion coefficient", "D", "m²/s"], ["flux", "J", "kg/(m²·s)"]], [4.6, 2.4, 4.0], size=30).move_to(DOWN * 0.1)
        with self.say("units") as t:
            self.clear()
            self.set_chapter(2, "Units first")
            self.play(FadeIn(ut[0]), Create(ut[1]), run_time=0.6)
            for k, f in enumerate((0.05, 0.15, 0.25, 0.4, 0.55)):
                self.at(t, f)
                self.play(FadeIn(ut[2 + k], shift=RIGHT * 0.2), run_time=0.5)
            self.at(t, 0.8)
            self.play(Indicate(ut[3], color=RED_M), run_time=0.9)

        mc = self.method_card(["distances in metres", "gradient = (C_B − C_A) / (x_B − x_A)", "J = −D × gradient",
                               "check: J flows from high C to low C"], "The method: Fick's first law").move_to(ORIGIN)
        with self.say("method1") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.1, 0.3, 0.6, 0.78)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 --------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Flux through an iron sheet", "given:  thickness 2 mm,   C = 1.2 and 0.4 kg/m³,   D = 5.9 × 10⁻¹² m²/s (900 °C)")
        s1 = self.sheet("1.2", "0.4", "2 mm", c=LEFT * 4.6 + DOWN * 0.55)
        l1 = self.math_lines([r"\text{1. } 2\ \text{mm} = 2\times10^{-3}\ \text{m}",
                              r"\text{2. } \frac{dC}{dx} = \frac{0.4 - 1.2}{2\times10^{-3}} = -400\ \text{kg/m}^4",
                              r"\text{3. } J = -(5.9\times10^{-12})(-400)",
                              r"\phantom{\text{3. }} J = 2.36\times10^{-9}\ \text{kg/(m}^2\text{s)}",
                              r"\text{4. } J > 0:\ \text{from 1.2 to 0.4} \ \checkmark"], x0=-1.9, top=1.45, size=40, w=8.6, buff=0.3)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.5)
            self.play(FadeIn(s1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.15, 0.5, 0.65, 0.85])
            self.play(Circumscribe(l1[3], color=GOLD), run_time=0.8)

        h2 = self.head("EXAMPLE 2", "Backwards: find D", "given:  thickness 4 mm,   C = 2.0 and 0.2 kg/m³,   J = 1.8 × 10⁻⁸ kg/(m²·s)")
        s2 = self.sheet("2.0", "0.2", "4 mm", c=LEFT * 4.6 + DOWN * 0.55)
        l2 = self.math_lines([r"J = -D\,\frac{dC}{dx} \;\Rightarrow\; D = -\frac{J}{dC/dx}",
                              r"\frac{dC}{dx} = \frac{0.2 - 2.0}{4\times10^{-3}} = -450\ \text{kg/m}^4",
                              r"D = \frac{1.8\times10^{-8}}{450} = 4.0\times10^{-11}\ \text{m}^2/\text{s}"], x0=-1.9, top=1.45, size=42, w=8.6, buff=0.45)
        l2[2].set_color(GOLD)
        bx2 = SurroundingRectangle(l2[2], color=GOLD, buff=0.15)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(s2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.2, 0.7], run=1.1)
            self.play(Create(bx2), run_time=0.6)

        # ---- Arrhenius --------------------------------------------------------------------------------------------------------
        ar = MathTex(r"D = D_0 \exp\!\left(-\frac{Q_d}{RT}\right)", font_size=76, color=GOLD).move_to(UP * 1.2)
        arn = VGroup(T("Qd in J/mol:  kJ × 1000", 30, WHITE, BOLD), T("R = 8.314 J/(mol·K)", 30, WHITE, BOLD), T("T in kelvin", 30, WHITE, BOLD)).arrange(DOWN, buff=0.3).move_to(DOWN * 1.1)
        with self.say("arr") as t:
            self.clear()
            self.set_chapter(5, "The Arrhenius law")
            self.play(Write(ar), run_time=1.4)
            for k, f in enumerate((0.45, 0.65, 0.82)):
                self.at(t, f)
                self.play(FadeIn(arn[k], shift=RIGHT * 0.2), run_time=0.5)
        mc2 = self.method_card(["T in kelvin", "Qd in J/mol", "x = Qd / RT   (usually 10 to 40)", "D = D0 · e⁻ˣ"], "The method: Arrhenius").move_to(ORIGIN)
        with self.say("method2") as t:
            self.clear()
            self.play(FadeIn(mc2[0]), FadeIn(mc2[1][0]), run_time=0.6)
            for k, f in enumerate((0.1, 0.25, 0.42, 0.75)):
                self.at(t, f)
                self.play(FadeIn(mc2[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        h3 = self.head("EXAMPLE 3", "Carbon in BCC iron at 600 °C", "given:  D0 = 1.1 × 10⁻⁶ m²/s,   Qd = 87.4 kJ/mol,   T = 600 °C")
        l3 = self.math_lines([r"\text{1. } T = 600 + 273 = 873\ \text{K}",
                              r"\text{2. } Q_d = 87\,400\ \text{J/mol}",
                              r"\text{3. } \frac{Q_d}{RT} = \frac{87\,400}{8.314 \times 873} = 12.04",
                              r"\text{4. } D = 1.1\times10^{-6} \times e^{-12.04} = 1.1\times10^{-6} \times 5.9\times10^{-6}",
                              r"\phantom{\text{4. }} D = 6.5\times10^{-12}\ \text{m}^2/\text{s}"], x0=X0 + 0.3, top=1.45, size=42, w=12.0, buff=0.3)
        l3[4].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.set_chapter(6, "Arrhenius examples")
            self.play(FadeIn(h3), run_time=0.7)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.15, 0.3, 0.6, 0.85])
            self.play(Circumscribe(l3[4], color=GOLD), run_time=0.8)

        # ---- example 4: two temperatures ---------------------------------------------------------------------------------------
        h4 = self.head("EXAMPLE 4", "Two measurements: find Qd and D0", "given:  D1 = 5.5 × 10⁻¹⁴ m²/s at 600 °C,   D2 = 3.9 × 10⁻¹³ m²/s at 700 °C")
        dv = self.math_lines([r"\frac{D_2}{D_1} = \frac{D_0\, e^{-Q_d/RT_2}}{D_0\, e^{-Q_d/RT_1}} \;\Rightarrow\; "
                              r"\ln\frac{D_2}{D_1} = \frac{Q_d}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)"], x0=X0 + 0.3, top=1.45, size=40, w=12.0)
        key = MathTex(r"Q_d = \frac{R\,\ln(D_2/D_1)}{1/T_1 - 1/T_2}", font_size=56, color=GOLD).move_to(DOWN * 0.6)
        kb = SurroundingRectangle(key, color=GOLD, buff=0.2, corner_radius=0.1)
        l4 = self.math_lines([r"\frac{D_2}{D_1} = 7.09, \quad \ln 7.09 = 1.959",
                              r"\frac{1}{873} - \frac{1}{973} = 1.177\times10^{-4}\ \text{K}^{-1}",
                              r"Q_d = \frac{8.314 \times 1.959}{1.177\times10^{-4}} = 1.38\times10^{5}\ \text{J/mol} = 138\ \text{kJ/mol}",
                              r"D_0 = D_1\, e^{Q_d/RT_1} = 5.5\times10^{-14} \times e^{19.05} \approx 1.0\times10^{-5}\ \text{m}^2/\text{s}"],
                             x0=X0 + 0.3, top=1.0, size=40, w=12.0, buff=0.32)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
            self.at(t, 0.55)
            self.play(Write(dv[0]), run_time=1.6)
        with self.say("e4b") as t:
            self.play(Write(key), Create(kb), run_time=1.2)
            self.at(t, 0.45)
            self.play(FadeOut(dv), VGroup(key, kb).animate.scale(0.6).move_to(RIGHT * 3.9 + UP * 0.7), run_time=0.6)
            self.run_lines(t, l4[:2], [0.5, 0.78], run=1.0)
        with self.say("e4c") as t:
            self.run_lines(t, l4[2:], [0.02, 0.6], run=1.2)
            self.play(Circumscribe(l4[2], color=GOLD), run_time=0.8)

        # ---- traps ---------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  mm → m before Fick's first law", 32, WHITE, BOLD),
                    T("2.  kJ → J before Arrhenius", 32, WHITE, BOLD),
                    T("3.  T in kelvin, always", 32, WHITE, BOLD),
                    T("4.  natural log (ln), or use 2.3 R with log₁₀", 32, WHITE, BOLD),
                    T("sanity check: Qd / RT is usually between 10 and 40", 28, GOLD, BOLD)).arrange(DOWN, buff=0.4).move_to(DOWN * 0.1)
        for m in tp[2:5]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(7, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.2, 0.36, 0.5, 0.75)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn --------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Carbon in FCC iron: D0 = 2.3 × 10⁻⁵ m²/s, Qd = 148 kJ/mol.\nAt what temperature is D = 2.0 × 10⁻¹¹ m²/s?").move_to(UP * 1.6)
        hint = MathTex(r"\text{hint: } \frac{Q_d}{RT} = \ln\frac{D_0}{D}", font_size=46, color=GREY_A).move_to(DOWN * 0.2)
        pb = self.pause_badge().move_to(DOWN * 1.7)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(8, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.65)
            self.play(Write(hint), run_time=1.0)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\frac{D_0}{D} = \frac{2.3\times10^{-5}}{2.0\times10^{-11}} = 1.15\times10^{6}, \qquad \ln(1.15\times10^{6}) = 13.96",
                              r"T = \frac{Q_d}{R\,\ln(D_0/D)} = \frac{148\,000}{8.314 \times 13.96} = 1276\ \text{K}",
                              r"T \approx 1003\ ^\circ\text{C}"], x0=-5.8, top=1.2, size=44, w=11.6, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), FadeOut(hint), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.45, 0.85], run=1.1)

        # ---- summary ------------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"J = -D\,\frac{C_B - C_A}{x_B - x_A}", font_size=54, color=GOLD),
                    MathTex(r"D = D_0\, e^{-Q_d/RT}", font_size=54, color=GOLD),
                    MathTex(r"Q_d = \frac{R\,\ln(D_2/D_1)}{1/T_1 - 1/T_2}", font_size=50),
                    T("metres  ·  joules  ·  kelvin", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(9, "Summary")
            self.play(Write(sm[0]), run_time=1.0)
            self.at(t, 0.3)
            self.play(Write(sm[1]), run_time=1.0)
            self.at(t, 0.65)
            self.play(Write(sm[2]), FadeIn(sm[3]), run_time=1.0)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 4B", "#5DADE2", 28), T("Fick's second law & erf", 60, WHITE, HEAVY),
                     T("carburizing problems, step by step", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

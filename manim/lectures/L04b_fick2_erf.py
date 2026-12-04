"""Metallurgy Lecture 04, Workshop 4B: Fick's second law and the error-function table, step by step (16:9, narrated).

    cd manim/lectures
    manim L04b_fick2_erf.py L04bFick2Erf

Numbers (checked with Python / scipy.special.erf):
  Ex1  C0 = 0.20, Cs = 1.00, D = 2.5e-11, t = 1 h, x = 0.3 mm: sqrt(Dt) = 3.0e-4 m, z = 0.50, erf = 0.5205, Cx = 0.58 wt%
  Ex2  C0 = 0.10, Cs = 1.10, Cx = 0.45 at x = 1.0 mm, D = 2.0e-11: ratio 0.35, erf z = 0.65, z = 0.661, t = 2.86e4 s = 7.9 h
  Ex3  same profile: x^2 / (D t) = const. 0.5 mm in 10 h -> 1.0 mm in 40 h. 950 C (D = 1.1e-11) 10 h -> 1050 C (D = 3.3e-11) 3.3 h
  Try  C0 = 0.20, Cs = 1.00, D = 2.5e-11, t = 4 h, Cx = 0.60: erf z = 0.5, z = 0.477, sqrt(Dt) = 6.0e-4, x = 0.57 mm
"""
from met_workshop import *
from scipy.special import erfc

N = {
    "intro": "In lecture four, we met Fick's second law and the error function. It looks scary, but exam questions on it "
             "always follow the same four steps. In this workshop we'll learn to read the error function table, and then "
             "solve carburizing problems for a concentration, a time, and a depth. Slowly, step by step.",
    "map": "This is workshop four B, the second workshop for lecture four.",
    "pic": "Here's the situation. A thick piece of steel starts with a uniform carbon content, C zero. We hold its surface "
           "at a higher content, C s. After a time t, carbon has crept in, and the profile looks like this curve. At "
           "depth x, the content is C x.",
    "eq": "The solution of Fick's second law for this case is: C x minus C zero, over C s minus C zero, equals one minus "
          "erf of z, where z is x over two root D t. The left side is a fraction between zero and one: zero means nothing "
          "arrived yet, one means it's as rich as the surface.",
    "table": "The error function comes from a table. Here's an extract. To find erf of zero point five, go down the z "
             "column to zero point five: erf is zero point five two zero five. Easy, when z is in the table.",
    "interp": "But usually we go the other way, and the value falls between two rows. Say erf z is zero point six five. "
              "It sits between zero point six four two zero, at z zero point six five, and zero point six seven seven "
              "eight, at zero point seven. Linear interpolation: z equals zero point six five, plus zero point zero five, "
              "times zero point six five minus zero point six four two, over zero point six seven seven eight minus zero "
              "point six four two. That's zero point six six one.",
    "method": "So, the method. Step one: compute the left side, C x minus C zero, over C s minus C zero. Step two: erf z "
              "equals one minus that. Step three: find z from the table, interpolating if needed. Step four: z equals x "
              "over two root D t: solve for whatever is unknown. Always in metres and seconds.",
    "e1a": "Example one: find a concentration. A steel with zero point two percent carbon is carburized with the surface at "
           "one percent. D is two point five times ten to the minus eleven square metres per second. What is the carbon "
           "content zero point three millimetres below the surface after one hour?",
    "e1b": "Here we know x and t, so we start from z. One hour is three thousand six hundred seconds. D t is nine times ten "
           "to the minus eight, and its square root is three times ten to the minus four metres. So z is three times ten "
           "to the minus four, over two times three times ten to the minus four: exactly zero point five.",
    "e1c": "From the table, erf of zero point five is zero point five two zero five. So the fraction is one minus that: "
           "zero point four seven nine five. And C x is zero point two, plus zero point eight times zero point four seven "
           "nine five: zero point five eight percent carbon.",
    "e2a": "Example two: find a time. A steel with zero point one percent carbon, surface held at one point one percent, "
           "D equal to two times ten to the minus eleven. How long until the content is zero point four five percent at "
           "one millimetre depth?",
    "e2b": "Step one: zero point four five minus zero point one, over one point one minus zero point one: zero point three "
           "five. Step two: erf z is one minus zero point three five: zero point six five. Step three: that's the value "
           "we interpolated a minute ago: z is zero point six six one.",
    "e2c": "Step four: z equals x over two root D t, so t equals x over two z, squared, divided by D. One millimetre over "
           "one point three two two is seven point five six times ten to the minus four metres. Squared: five point seven "
           "two times ten to the minus seven. Divided by two times ten to the minus eleven: about twenty-eight thousand six "
           "hundred seconds. That's seven point nine hours.",
    "e3a": "Example three: two shortcuts that save a lot of time. If you want the same composition, the same fraction, then "
           "z must be the same, so x squared over D t is constant. At the same temperature, D cancels: x squared over t "
           "is constant. If half a millimetre takes ten hours, one millimetre takes four times as long: forty hours.",
    "e3b": "And at the same depth, but a different temperature, D t is constant. At nine fifty, D is one point one times ten "
           "to the minus eleven, and the job takes ten hours. At ten fifty, D is three point three times ten to the minus "
           "eleven, three times larger. So the time is three times shorter: about three point three hours.",
    "traps": "Exam traps. One: the left side equals one minus erf z, not erf z. Two: x in metres and t in seconds: hours "
             "times three thousand six hundred. Three: z is x over two root D t: don't forget the two. Four: interpolate "
             "between table rows; don't just pick the nearest. And a sanity check: C x must lie between C zero and C s.",
    "try_q": "Your turn. Same steel as example one: zero point two percent carbon, surface at one percent, D equal to two "
             "point five times ten to the minus eleven. After four hours, at what depth is the carbon content zero point "
             "six percent? Pause the video.",
    "try_a": "The fraction is zero point six minus zero point two, over zero point eight: zero point five. So erf z is zero "
             "point five, and interpolating between zero point four five and zero point five, z is zero point four seven "
             "seven. Root D t: four hours is fourteen thousand four hundred seconds; times D gives three point six times ten "
             "to the minus seven, and the square root is six times ten to the minus four. So x is two times zero point four "
             "seven seven times six times ten to the minus four: zero point five seven millimetres.",
    "summary": "Let's summarise. The fraction C x minus C zero over C s minus C zero equals one minus erf z, with z equal to "
               "x over two root D t. Read or interpolate the table. Metres and seconds. And for the same composition, "
               "x squared over D t is constant.",
    "next": "That completes lecture four. Next, lecture five: mechanical properties. How strong, how stiff and how ductile "
            "is a metal, and how do we measure it? This is The Science Lantern.",
}
CAPS = {
    "eq": "(Cx − C0)/(Cs − C0) = 1 − erf(z),   z = x / (2√(Dt)).",
    "table": "erf(0.50) = 0.5205.",
    "interp": "erf z = 0.65: z = 0.65 + 0.05 × (0.65 − 0.6420)/(0.6778 − 0.6420) = 0.661.",
    "e1b": "t = 3600 s. Dt = 2.5×10⁻¹¹ × 3600 = 9×10⁻⁸ m². √(Dt) = 3.0×10⁻⁴ m. z = 3×10⁻⁴ / (2 × 3×10⁻⁴) = 0.50.",
    "e1c": "erf(0.50) = 0.5205. Fraction = 0.4795. Cx = 0.20 + 0.80 × 0.4795 = 0.58 wt% C.",
    "e2b": "(0.45 − 0.10)/(1.10 − 0.10) = 0.35. erf z = 0.65 → z = 0.661.",
    "e2c": "t = (x/2z)²/D = (10⁻³/1.322)² / 2.0×10⁻¹¹ = 5.72×10⁻⁷ / 2.0×10⁻¹¹ ≈ 2.86×10⁴ s ≈ 7.9 h.",
    "e3a": "Same fraction → same z → x²/(Dt) constant. Same T: x²/t constant: 0.5 mm in 10 h → 1.0 mm in 40 h.",
    "e3b": "Same depth: D1 t1 = D2 t2. t2 = 10 h × 1.1×10⁻¹¹ / 3.3×10⁻¹¹ ≈ 3.3 h.",
    "try_q": "C0 = 0.20, Cs = 1.00 wt% C, D = 2.5×10⁻¹¹ m²/s, t = 4 h. Depth where Cx = 0.60 wt%?",
    "try_a": "Fraction = 0.5 → erf z = 0.5 → z = 0.477. √(Dt) = √(2.5×10⁻¹¹ × 14 400) = 6.0×10⁻⁴ m. x = 2 × 0.477 × 6.0×10⁻⁴ = 0.57 mm.",
}

X0, W = -6.2, 12.4
HOT = "#F5B041"
ERF = [("0.35", "0.3794"), ("0.40", "0.4284"), ("0.45", "0.4755"), ("0.50", "0.5205"),
       ("0.55", "0.5633"), ("0.60", "0.6039"), ("0.65", "0.6420"), ("0.70", "0.6778")]


class L04bFick2Erf(Workshop):
    NUM, LETTER = 4, "B"
    TITLE, SUBTITLE = "Fick's Second Law & erf", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 5.3, Table 5.1",
               "J. Crank, The Mathematics of Diffusion, 2nd ed., Oxford (1975), ch. 2",
               "Error-function values: NIST Digital Library of Mathematical Functions, ch. 7"]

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

    def erf_table(self, rows=ERF, size=26):
        tb = self.table(["z", "erf z"], [list(r) for r in rows], [1.5, 1.9], size=size)
        if tb.height > 4.7:
            tb.scale_to_fit_height(4.7)
        return tb

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][1], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- the picture -------------------------------------------------------------------------------------------------
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 1.1, 0.5], x_length=7.6, y_length=3.2, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(LEFT * 1.0 + UP * 0.35)
        C0, CS = 0.15, 0.95
        prof = ax.plot(lambda x: C0 + (CS - C0) * erfc(x / 1.4), x_range=[0, 3, 0.02], color=HOT, stroke_width=6)
        steel = Rectangle(width=7.6, height=0.5, fill_color="#34495E", fill_opacity=0.9, stroke_width=0).next_to(ax, DOWN, buff=0.55).align_to(ax, LEFT)
        gas = T("carbon-\nrich gas", 22, HOT, BOLD).next_to(steel, LEFT, buff=0.2)
        lab = VGroup(T("carbon content", 22, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.1),
                     T("depth x below the surface", 22, GREY_A, BOLD).next_to(ax.x_axis, DOWN, buff=0.12))
        cs = MathTex(r"C_s", font_size=42, color=HOT).next_to(ax.c2p(0, CS), LEFT, buff=0.15)
        c0 = MathTex(r"C_0", font_size=42, color=GREY_A).next_to(ax.c2p(0, C0), LEFT, buff=0.15)
        c0l = DashedLine(ax.c2p(0, C0), ax.c2p(3, C0), stroke_color=GREY_C, stroke_width=2)
        xx = 1.0
        cxv = C0 + (CS - C0) * erfc(xx / 1.4)
        vl = DashedLine(ax.c2p(xx, 0), ax.c2p(xx, cxv), stroke_color=GOLD, stroke_width=3)
        hl = DashedLine(ax.c2p(0, cxv), ax.c2p(xx, cxv), stroke_color=GOLD, stroke_width=3)
        cx = MathTex(r"C_x", font_size=42, color=GOLD).next_to(ax.c2p(0, cxv), LEFT, buff=0.15)
        xl = MathTex(r"x", font_size=42, color=GOLD).next_to(ax.c2p(xx, 0), UP + RIGHT, buff=0.1)
        tl = T("after time t", 24, HOT, BOLD).move_to(ax.c2p(2.2, 0.75))
        with self.say("pic") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The picture")
            self.play(Create(ax), FadeIn(lab), FadeIn(steel), FadeIn(gas), run_time=0.9)
            self.play(Create(c0l), FadeIn(c0), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(cs), run_time=0.5)
            self.at(t, 0.5)
            self.play(Create(prof), FadeIn(tl), run_time=1.4)
            self.at(t, 0.78)
            self.play(Create(vl), Create(hl), FadeIn(cx), FadeIn(xl), run_time=0.9)

        eq = MathTex(r"\frac{C_x - C_0}{C_s - C_0}", r"=", r"1 - \operatorname{erf}(z)", font_size=64).move_to(UP * 1.2)
        zq = MathTex(r"z = \frac{x}{2\sqrt{D\,t}}", font_size=64, color=GOLD).move_to(DOWN * 0.6)
        bar = VGroup(Line(LEFT * 3, RIGHT * 3, stroke_color=GREY_B, stroke_width=4),
                     T("0: nothing arrived", 22, GREY_A, BOLD).move_to(LEFT * 3 + DOWN * 0.4),
                     T("1: as rich as the surface", 22, HOT, BOLD).move_to(RIGHT * 3 + DOWN * 0.4)).move_to(DOWN * 2.2)
        with self.say("eq") as t:
            self.clear()
            self.set_chapter(2, "The equation")
            self.play(Write(eq), run_time=1.5)
            self.at(t, 0.35)
            self.play(Write(zq), run_time=1.0)
            self.at(t, 0.6)
            self.play(Indicate(eq[0], color=GOLD), FadeIn(bar), run_time=1.0)

        # ---- reading the table -----------------------------------------------------------------------------------------------
        tb = self.erf_table().move_to(LEFT * 3.6 + DOWN * 0.15)
        hl5 = SurroundingRectangle(tb[2 + 3], color=GOLD, buff=0.08)
        r5 = MathTex(r"\operatorname{erf}(0.50) = 0.5205", font_size=56, color=GOLD).move_to(RIGHT * 2.8 + UP * 0.8)
        with self.say("table") as t:
            self.clear()
            self.set_chapter(3, "Reading the erf table")
            self.play(FadeIn(tb[0]), Create(tb[1]), LaggedStart(*[FadeIn(r) for r in tb[2:]], lag_ratio=0.08), run_time=1.6)
            self.at(t, 0.45)
            self.play(Create(hl5), run_time=0.6)
            self.play(Write(r5), run_time=0.9)

        hl7 = SurroundingRectangle(VGroup(tb[2 + 6], tb[2 + 7]), color=HOT, buff=0.08)
        nl = NumberLine(x_range=[0.64, 0.68, 0.01], length=5.0, include_numbers=False, color=GREY_B).move_to(RIGHT * 2.8 + DOWN * 0.3)
        tick = lambda v, txt, col, up=True: VGroup(Dot(nl.n2p(v), color=col, radius=0.07),
                                                   T(txt, 20, col, BOLD).next_to(nl.n2p(v), UP if up else DOWN, buff=0.15))
        k1 = tick(0.6420, "0.6420\n(z = 0.65)", WHITE, False)
        k2 = tick(0.6778, "0.6778\n(z = 0.70)", WHITE, False)
        k3 = tick(0.65, "0.65", GOLD, True)
        it = MathTex(r"z = 0.65 + 0.05 \times \frac{0.65 - 0.6420}{0.6778 - 0.6420} = 0.661", font_size=40, color=GOLD).move_to(RIGHT * 2.8 + DOWN * 2.1)
        fitw(it, 7.4)
        with self.say("interp") as t:
            self.play(FadeOut(hl5), r5.animate.scale(0.7).move_to(RIGHT * 2.8 + UP * 2.0), run_time=0.5)
            self.play(Create(hl7), run_time=0.6)
            self.play(Create(nl), FadeIn(k1), FadeIn(k2), run_time=0.9)
            self.at(t, 0.25)
            self.play(FadeIn(k3, scale=1.3), run_time=0.6)
            self.at(t, 0.55)
            self.play(Write(it), run_time=1.6)

        mc = self.method_card(["fraction = (Cx − C0) / (Cs − C0)", "erf z = 1 − fraction", "table → z   (interpolate)",
                               "z = x / (2√(Dt)) → solve for x, t or D"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(4, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.08, 0.3, 0.45, 0.65)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1: concentration ---------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Find the concentration", "given:  C0 = 0.20,  Cs = 1.00 wt% C,   D = 2.5 × 10⁻¹¹ m²/s,   t = 1 h,   x = 0.3 mm")
        l1 = self.math_lines([r"t = 3600\ \text{s}, \quad Dt = 9\times10^{-8}\ \text{m}^2, \quad \sqrt{Dt} = 3.0\times10^{-4}\ \text{m}",
                              r"z = \frac{3\times10^{-4}}{2 \times 3.0\times10^{-4}} = 0.50",
                              r"\operatorname{erf}(0.50) = 0.5205 \;\Rightarrow\; \text{fraction} = 1 - 0.5205 = 0.4795",
                              r"C_x = 0.20 + 0.80 \times 0.4795 = 0.58\ \text{wt\% C}"], x0=X0 + 0.3, top=1.45, size=42, w=12.0, buff=0.38)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(5, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:2], [0.1, 0.7], run=1.2)
        with self.say("e1c") as t:
            self.run_lines(t, l1[2:], [0.02, 0.55], run=1.2)
            self.play(Circumscribe(l1[3], color=GOLD), run_time=0.8)

        # ---- example 2: time --------------------------------------------------------------------------------------------------
        h2 = self.head("EXAMPLE 2", "Find the time", "given:  C0 = 0.10,  Cs = 1.10,  Cx = 0.45 wt% C at x = 1.0 mm,   D = 2.0 × 10⁻¹¹ m²/s")
        l2 = self.math_lines([r"\text{1. } \frac{0.45 - 0.10}{1.10 - 0.10} = 0.35",
                              r"\text{2. } \operatorname{erf} z = 1 - 0.35 = 0.65",
                              r"\text{3. } z = 0.661 \quad (\text{interpolated})",
                              r"\text{4. } t = \frac{1}{D}\left(\frac{x}{2z}\right)^2 = \frac{1}{2.0\times10^{-11}}\left(\frac{10^{-3}}{1.322}\right)^2",
                              r"\phantom{\text{4. }} t = \frac{5.72\times10^{-7}}{2.0\times10^{-11}} \approx 2.86\times10^{4}\ \text{s} \approx 7.9\ \text{h}"],
                             x0=X0 + 0.3, top=1.45, size=40, w=12.0, buff=0.26)
        l2[4].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
        with self.say("e2b") as t:
            self.run_lines(t, l2[:3], [0.02, 0.4, 0.7])
        with self.say("e2c") as t:
            self.run_lines(t, l2[3:], [0.02, 0.55], run=1.3)
            self.play(Circumscribe(l2[4], color=GOLD), run_time=0.8)

        # ---- example 3: shortcuts ---------------------------------------------------------------------------------------------
        h3 = self.head("EXAMPLE 3", "Two shortcuts", "same composition  →  same z  →  x² / (D t) is constant")
        s1 = self.math_lines([r"\text{same } T:\quad \frac{x_1^2}{t_1} = \frac{x_2^2}{t_2}",
                              r"0.5\ \text{mm in } 10\ \text{h} \;\Rightarrow\; 1.0\ \text{mm in } 10 \times 2^2 = 40\ \text{h}"],
                             x0=X0 + 0.3, top=1.45, size=44, w=12.0, buff=0.35)
        s2 = self.math_lines([r"\text{same } x:\quad D_1 t_1 = D_2 t_2",
                              r"t_2 = 10\ \text{h} \times \frac{1.1\times10^{-11}}{3.3\times10^{-11}} \approx 3.3\ \text{h} \quad (1050\ ^\circ\text{C})"],
                             x0=X0 + 0.3, top=s1.get_bottom()[1] - 0.6, size=44, w=12.0, buff=0.35)
        s1[1].set_color(GOLD)
        s2[1].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
            self.run_lines(t, s1, [0.4, 0.72], run=1.1)
        with self.say("e3b") as t:
            self.run_lines(t, s2, [0.02, 0.55], run=1.2)

        # ---- traps -------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  the fraction equals 1 − erf z, not erf z", 32, WHITE, BOLD),
                    T("2.  x in metres, t in seconds (h × 3600)", 32, WHITE, BOLD),
                    T("3.  z = x / (2√(Dt)): don't forget the 2", 32, WHITE, BOLD),
                    T("4.  interpolate between table rows", 32, WHITE, BOLD),
                    T("sanity check: Cx must lie between C0 and Cs", 28, GOLD, BOLD)).arrange(DOWN, buff=0.4).move_to(DOWN * 0.1)
        for m in tp[2:5]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(6, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.22, 0.45, 0.62, 0.78)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn ----------------------------------------------------------------------------------------------------------
        yt = self.your_turn("C0 = 0.20, Cs = 1.00 wt% C, D = 2.5 × 10⁻¹¹ m²/s.\nAfter 4 h, at what depth is the content 0.60 wt% C?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(7, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\frac{0.60 - 0.20}{0.80} = 0.5 \;\Rightarrow\; \operatorname{erf} z = 0.5 \;\Rightarrow\; z = 0.477",
                              r"\sqrt{Dt} = \sqrt{2.5\times10^{-11} \times 14\,400} = 6.0\times10^{-4}\ \text{m}",
                              r"x = 2z\sqrt{Dt} = 2 \times 0.477 \times 6.0\times10^{-4} = 5.7\times10^{-4}\ \text{m} = 0.57\ \text{mm}"],
                             x0=-5.8, top=1.2, size=42, w=11.6, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.42, 0.75], run=1.2)

        # ---- summary -------------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\frac{C_x - C_0}{C_s - C_0} = 1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)", font_size=56, color=GOLD),
                    T("table → z, interpolate  ·  metres and seconds", 30, WHITE, BOLD),
                    MathTex(r"\text{same composition: } \frac{x^2}{Dt} = \text{const}", font_size=46)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(Write(sm[0]), run_time=1.4)
            self.at(t, 0.4)
            self.play(FadeIn(sm[1]), run_time=0.7)
            self.at(t, 0.75)
            self.play(Write(sm[2]), run_time=1.0)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("LECTURE 05", GOLD, 28), T("Mechanical Properties", 60, WHITE, HEAVY),
                     T("strength, stiffness and ductility", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

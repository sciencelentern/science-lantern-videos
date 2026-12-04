"""Metallurgy Lecture 06, Workshop 6B: Hall-Petch and cold work, step by step (16:9, narrated).

    cd manim/lectures
    manim L06b_hallpetch_coldwork.py L06bHallPetch

Numbers (checked with Python):
  Ex1  d1 = 64 um -> d^-1/2 = 125 m^-1/2, sigma = 162.5 MPa;  d2 = 16 um -> 250 m^-1/2, sigma = 255 MPa
       ky = 92.5/125 = 0.74 MPa m^1/2;  sigma0 = 162.5 - 0.74 x 125 = 70 MPa
  Ex2  sigma_y = 300 MPa -> d^-1/2 = 230/0.74 = 310.8 m^-1/2 -> d = 1.035e-5 m = 10.4 um
  Ex3  plate 12.0 -> 9.6 mm thick, constant width: %CW = 2.4/12 = 20 %
  Ex4  final d = 10.0 mm with 25 %CW: A0 = Ad/(1 - 0.25) -> d0 = 10/sqrt(0.75) = 11.55 mm
  Try  Cu wire 4.0 -> 3.2 mm: %CW = (16 - 10.24)/16 = 36 %
"""
from met_workshop import *

N = {
    "intro": "In lecture six, we saw two of the most useful strengthening tools: smaller grains, with the Hall-Petch "
             "equation, and cold work. Both appear in almost every exam. In this workshop we'll solve them step by step: "
             "finding the constants, designing a grain size, and planning a cold-drawing step.",
    "map": "This is workshop six B, the second workshop for lecture six.",
    "tools": "The toolbox. Hall-Petch: sigma y equals sigma zero plus k y times d to the minus one half. It's a straight "
             "line when you plot sigma y against d to the minus one half. Cold work: the percent cold work is the "
             "original area minus the deformed area, over the original area, times one hundred. For a round bar, the "
             "pi over four cancels, so you can use the diameters squared.",
    "units": "The unit trap. If k y is in megapascals times root metre, the grain size must be in metres. Ten micrometres "
             "is ten times ten to the minus six metres. Its inverse square root is three hundred and sixteen. Mix up "
             "micrometres and metres, and you are off by a factor of a thousand.",
    "method": "The method for Hall-Petch. Step one: convert d to metres. Step two: compute d to the minus one half. Step "
              "three: write sigma y equals sigma zero plus k y times x. Step four: solve for the unknown.",
    "e1a": "Example one. A steel has a yield strength of one hundred and sixty-two point five megapascals with sixty-four "
           "micrometre grains, and two hundred and fifty-five megapascals with sixteen micrometre grains. Find sigma "
           "zero and k y.",
    "e1b": "Steps one and two. Sixty-four micrometres is sixty-four times ten to the minus six metres. One over its square "
           "root is one hundred and twenty-five. For sixteen micrometres, it's two hundred and fifty. Notice: four times "
           "smaller grains, two times bigger d to the minus one half.",
    "e1c": "Step three: two equations, one for each grain size. Subtract them, and sigma zero cancels. Ninety-two point "
           "five equals k y times one hundred and twenty-five. So k y is zero point seven four megapascals root metre. "
           "Put it back: sigma zero equals one sixty-two point five minus zero point seven four times one twenty-five: "
           "seventy megapascals.",
    "e2a": "Example two: design. We need a yield strength of three hundred megapascals. What grain size?",
    "e2b": "Three hundred equals seventy plus zero point seven four x. So x, which is d to the minus one half, equals two "
           "hundred and thirty over zero point seven four: three hundred and ten point eight. Then d is one over x "
           "squared: one point zero four times ten to the minus five metres, about ten point four micrometres.",
    "cw": "Now cold work. The method: step one, the original area. Step two, the deformed area. Step three, the "
          "difference over the original area, times one hundred. For a plate rolled at constant width, the area is "
          "width times thickness, so only the thickness matters.",
    "e3a": "Example three. A brass plate is cold rolled from twelve to nine point six millimetres thick. The width does not "
           "change. What is the percent cold work?",
    "e3b": "The width cancels. So the percent cold work is twelve minus nine point six, over twelve, times one hundred: "
           "twenty percent.",
    "e4a": "Example four goes backwards. A rod must end at ten millimetres in diameter, with exactly twenty-five percent "
           "cold work, to reach a target strength. What starting diameter do we need, after the last anneal?",
    "e4b": "Rearrange: the deformed area equals the original area times one minus zero point two five. So the original "
           "area is the final area over zero point seven five. With diameters squared: d zero is ten over the square "
           "root of zero point seven five: eleven point five five millimetres. Anneal at that size, then draw to ten.",
    "traps": "Exam traps. One: grain size in metres when k y is in megapascal root metre. Two: square the diameters in "
             "the cold work formula. Three: divide by the original area, not the final one. Four: Hall-Petch breaks down "
             "for extremely fine, nanometre-scale grains, so don't extrapolate forever.",
    "try_q": "Your turn. A copper wire is cold drawn from four point zero to three point two millimetres in diameter. What "
             "is the percent cold work? Pause the video.",
    "try_a": "Four squared is sixteen; three point two squared is ten point two four. Sixteen minus ten point two four, "
             "over sixteen: zero point three six. Thirty-six percent cold work.",
    "summary": "Let's summarise. Hall-Petch is a straight line in d to the minus one half: two points give both constants. "
               "Always use metres. For cold work, use areas, or diameters squared, and divide by the original area. To "
               "plan a drawing step, work backwards from the final size.",
    "next": "That completes lecture six. Next, lecture seven: phase diagrams, the maps that tell us which phases exist at "
            "each temperature and composition. This is The Science Lantern.",
}
CAPS = {
    "tools": "σy = σ0 + ky d^(−1/2).   %CW = (A0 − Ad)/A0 × 100 = (d0² − dd²)/d0² × 100.",
    "units": "ky in MPa·m^½ → d in m.  10 µm = 10×10⁻⁶ m → d^(−1/2) = 316 m^(−1/2).",
    "e1b": "d1 = 64×10⁻⁶ m → d^(−1/2) = 125 m^(−1/2).   d2 = 16×10⁻⁶ m → 250 m^(−1/2).",
    "e1c": "92.5 = ky × 125 → ky = 0.74 MPa·m^½.   σ0 = 162.5 − 0.74 × 125 = 70 MPa.",
    "e2b": "x = (300 − 70)/0.74 = 310.8 m^(−1/2).  d = 1/x² = 1.04×10⁻⁵ m ≈ 10.4 µm.",
    "e3b": "%CW = (12 − 9.6)/12 × 100 = 20 %.",
    "e4b": "Ad = A0 (1 − 0.25) → d0 = dd / √0.75 = 10 / 0.866 = 11.55 mm.",
    "try_q": "Cu wire: 4.0 mm → 3.2 mm. %CW?",
    "try_a": "(16 − 10.24)/16 × 100 = 36 %.",
}

X0, W = -6.2, 12.4
STEEL = "#AEB6BF"
CU = "#D68A5A"


class L06bHallPetch(Workshop):
    NUM, LETTER = 6, "B"
    TITLE, SUBTITLE = "Hall-Petch & Cold Work", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 7",
               "N.J. Petch, J. Iron Steel Inst. 174 (1953) 25; E.O. Hall, Proc. Phys. Soc. B 64 (1951) 747",
               "Hall-Petch constants: illustrative values typical of low-carbon steel"]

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

    def hp_axes(self, c, w=4.6, h=3.4):
        ax = Axes(x_range=[0, 350, 100], y_range=[0, 320, 100], x_length=w, y_length=h, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 3, "include_numbers": True, "font_size": 20}).move_to(c)
        xl = T("d^(-1/2)  (m^(-1/2))", 20, GREY_A, BOLD).next_to(ax.x_axis, DOWN, buff=0.4)
        yl = T("σy (MPa)", 20, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.12)
        return ax, VGroup(xl, yl)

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

        tb = VGroup(MathTex(r"\sigma_y = \sigma_0 + k_y\, d^{-1/2}", font_size=58, color=GOLD),
                    T("a straight line in  x = d^(-1/2)", 28, GREY_A, BOLD),
                    MathTex(r"\%CW = \frac{A_0 - A_d}{A_0} \times 100", font_size=54),
                    MathTex(r"\text{round bar: } \%CW = \frac{d_0^2 - d_d^2}{d_0^2} \times 100", font_size=48)
                    ).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            self.play(Write(tb[0]), run_time=1.2)
            self.at(t, 0.2)
            self.play(FadeIn(tb[1]), run_time=0.6)
            self.at(t, 0.38)
            self.play(Write(tb[2]), run_time=1.2)
            self.at(t, 0.72)
            self.play(Write(tb[3]), run_time=1.2)

        un = VGroup(MathTex(r"k_y \text{ in } \text{MPa}\cdot\text{m}^{1/2} \ \Rightarrow\ d \text{ in metres}", font_size=50),
                    MathTex(r"d = 10\ \mu\text{m} = 10\times10^{-6}\ \text{m}", font_size=50),
                    MathTex(r"d^{-1/2} = \frac{1}{\sqrt{10^{-5}}} = 316\ \text{m}^{-1/2}", font_size=50, color=GOLD)).arrange(DOWN, buff=0.5).move_to(DOWN * 0.1)
        with self.say("units") as t:
            self.clear()
            self.set_chapter(2, "Units: metres!")
            self.play(Write(un[0]), run_time=1.0)
            self.at(t, 0.3)
            self.play(Write(un[1]), run_time=1.0)
            self.at(t, 0.5)
            self.play(Write(un[2]), run_time=1.0)

        mc = self.method_card(["convert d to metres", "x = d^(-1/2)", "σy = σ0 + ky x", "solve for the unknown"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "Hall-Petch: the method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.55, 0.78)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Two measurements: find σ0 and ky", "given:  d = 64 µm → σy = 162.5 MPa;    d = 16 µm → σy = 255 MPa")
        ax1, axl1 = self.hp_axes(LEFT * 4.0 + DOWN * 0.45, h=3.1)
        p1 = Dot(ax1.c2p(125, 162.5), color=WHITE, radius=0.08)
        p2 = Dot(ax1.c2p(250, 255), color=WHITE, radius=0.08)
        ln1 = ax1.plot(lambda x: 70 + 0.74 * x, x_range=[0, 340], color=GOLD, stroke_width=4)
        icp = T("σ0 = intercept", 20, GOLD, BOLD).next_to(ax1.c2p(0, 70), RIGHT, buff=0.15).shift(UP * 0.25)
        l1 = self.math_lines([r"d_1^{-1/2} = \frac{1}{\sqrt{64\times10^{-6}}} = 125, \quad d_2^{-1/2} = \frac{1}{\sqrt{16\times10^{-6}}} = 250",
                              r"162.5 = \sigma_0 + 125\,k_y, \qquad 255 = \sigma_0 + 250\,k_y",
                              r"\text{subtract: } 92.5 = 125\,k_y \ \Rightarrow\ k_y = 0.74\ \text{MPa}\cdot\text{m}^{1/2}",
                              r"\sigma_0 = 162.5 - 0.74 \times 125 = 70\ \text{MPa}"], x0=-1.4, top=1.45, size=38, w=7.9, buff=0.4)
        l1[2].set_color(GOLD)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.5)
            self.play(Create(ax1), FadeIn(axl1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:1], [0.05], run=1.4)
            self.play(FadeIn(p1, scale=1.5), FadeIn(p2, scale=1.5), run_time=0.6)
        with self.say("e1c") as t:
            self.run_lines(t, l1[1:3], [0.02, 0.3], run=1.2)
            self.play(Create(ln1), run_time=0.8)
            self.at(t, 0.7)
            self.play(Write(l1[3]), FadeIn(icp), run_time=1.1)

        h2 = self.head("EXAMPLE 2", "Design: which grain size gives σy = 300 MPa?", "given:  σ0 = 70 MPa,  ky = 0.74 MPa·m^½")
        l2 = self.math_lines([r"300 = 70 + 0.74\, x",
                              r"x = d^{-1/2} = \frac{300 - 70}{0.74} = 310.8\ \text{m}^{-1/2}",
                              r"d = \frac{1}{x^2} = \frac{1}{310.8^2} = 1.04\times10^{-5}\ \text{m}",
                              r"d \approx 10.4\ \mu\text{m}"], x0=X0 + 0.3, top=1.45, size=44, w=12.0, buff=0.36)
        l2[3].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.22, 0.55, 0.82], run=1.0)
            self.play(Circumscribe(l2[3], color=GOLD), run_time=0.8)

        # ---- cold work ---------------------------------------------------------------------------------------------------------
        mc2 = self.method_card(["original area A0", "deformed area Ad", "%CW = (A0 − Ad) / A0 × 100"], title="Cold work: the method").move_to(UP * 0.4)
        cwn = VGroup(T("round bar:  A ∝ d²", 26, GREY_A, BOLD), T("plate, constant width:  A ∝ thickness", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.2).next_to(mc2, DOWN, buff=0.4)
        with self.say("cw") as t:
            self.clear()
            self.set_chapter(5, "Cold work")
            self.play(FadeIn(mc2[0]), FadeIn(mc2[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.18, 0.32)):
                self.at(t, f)
                self.play(FadeIn(mc2[1][1][k], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(cwn[0]), run_time=0.5)
            self.at(t, 0.7)
            self.play(FadeIn(cwn[1]), run_time=0.5)

        h3 = self.head("EXAMPLE 3", "Cold-rolled brass plate", "given:  thickness 12.0 mm → 9.6 mm,  width unchanged")
        pl0 = Rectangle(width=3.6, height=1.2, fill_color="#C9A227", fill_opacity=0.5, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 4.2 + UP * 0.3)
        pl1 = Rectangle(width=4.5, height=0.96, fill_color="#C9A227", fill_opacity=0.9, stroke_color=GOLD, stroke_width=2).move_to(LEFT * 4.2 + DOWN * 1.4)
        tl0 = T("12.0 mm", 22, WHITE, BOLD).next_to(pl0, RIGHT, buff=0.15)
        tl1 = T("9.6 mm", 22, GOLD, BOLD).next_to(pl1, RIGHT, buff=0.15)
        rar = Arrow(pl0.get_bottom(), pl1.get_top(), buff=0.1, color=GREY_B, stroke_width=4)
        l3 = self.math_lines([r"A = w \times t \ \Rightarrow\ w \text{ cancels}",
                              r"\%CW = \frac{12.0 - 9.6}{12.0} \times 100",
                              r"\%CW = 20\,\%"], x0=-0.6, top=1.2, size=46, w=6.6, buff=0.45)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
            self.play(FadeIn(pl0), FadeIn(tl0), run_time=0.6)
            self.at(t, 0.5)
            self.play(GrowArrow(rar), FadeIn(pl1), FadeIn(tl1), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.25, 0.7], run=1.0)

        h4 = self.head("EXAMPLE 4", "Backwards: the starting diameter", "given:  final d = 10.0 mm,  required cold work = 25 %")
        c0 = Circle(11.55 / 8, stroke_color=WHITE, stroke_width=3, fill_color=CU, fill_opacity=0.3).move_to(LEFT * 4.5 + DOWN * 0.5)
        c1 = Circle(10.0 / 8, stroke_color=GOLD, stroke_width=3, fill_color=CU, fill_opacity=0.8).move_to(c0)
        cq = T("d0 = ?", 22, WHITE, BOLD).next_to(c0, DOWN, buff=0.15)
        cf = T("10.0 mm", 22, BLACK, HEAVY).move_to(c1)
        l4 = self.math_lines([r"A_d = A_0\,(1 - 0.25) \ \Rightarrow\ A_0 = \frac{A_d}{0.75}",
                              r"d_0^2 = \frac{d_d^2}{0.75} \ \Rightarrow\ d_0 = \frac{10.0}{\sqrt{0.75}}",
                              r"d_0 = 11.55\ \text{mm}"], x0=-2.0, top=1.3, size=46, w=8.0, buff=0.45)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
            self.at(t, 0.45)
            self.play(FadeIn(c0), FadeIn(cq), FadeIn(c1), FadeIn(cf), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.35, 0.65], run=1.1)
            self.play(Circumscribe(l4[2], color=GOLD), Transform(cq, T("11.55 mm", 22, GOLD, BOLD).move_to(cq)), run_time=0.8)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  d in metres when ky is in MPa·m^½", 32, WHITE, BOLD),
                    T("2.  square the diameters in %CW", 32, WHITE, BOLD),
                    T("3.  divide by the ORIGINAL area", 32, WHITE, BOLD),
                    T("4.  Hall-Petch fails for nanometre-scale grains", 32, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(6, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.32, 0.52, 0.72)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A copper wire is cold drawn from 4.0 mm to 3.2 mm in diameter.\nWhat is the percent cold work?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(7, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\%CW = \frac{4.0^2 - 3.2^2}{4.0^2} \times 100 = \frac{16 - 10.24}{16} \times 100",
                              r"\%CW = 36\,\%"], x0=-5.0, top=1.0, size=48, w=10.0, buff=0.5)
        la[1].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.7], run=1.2)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\sigma_y = \sigma_0 + k_y\, d^{-1/2} \quad (d \text{ in m})", font_size=50, color=GOLD),
                    T("two points → subtract → ky, then σ0", 30, WHITE, BOLD),
                    MathTex(r"\%CW = \frac{d_0^2 - d_d^2}{d_0^2} \times 100, \qquad d_0 = \frac{d_d}{\sqrt{1 - CW}}", font_size=48)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(Write(sm[0]), run_time=1.2)
            self.play(FadeIn(sm[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(Write(sm[2]), run_time=1.2)

        nxt = VGroup(T("NEXT LECTURE", 26, GREY_B, BOLD), chip("LECTURE 07", GOLD, 28), T("Phase Diagrams", 60, WHITE, HEAVY),
                     T("which phases exist, where, and how much", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

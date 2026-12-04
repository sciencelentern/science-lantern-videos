"""Metallurgy Lecture 05, Workshop 5B: reading a stress-strain curve, step by step (16:9, narrated).

    cd manim/lectures
    manim L05b_curve.py L05bCurve

The curve (an illustrative alloy, numbers checked with Python):
  elastic E = 100 GPa up to 200 MPa (eps = 0.002); then s = 450 - 250 exp(-(eps - 0.002)/0.035) to eps = 0.16;
  then falls to 377 MPa at fracture, eps = 0.36.
  E = 200 MPa / 0.002 = 100 GPa.  0.2 % offset: sy = 215 MPa (eps = 0.0041).  TS = 447 MPa (~450) at eps = 0.16.
  true stress at TS = 447 x 1.16 = 519 MPa.  %EL = (0.36 - 377/100 000) x 100 = 35.6 % (~36 %).  l0 = 50 mm -> lf = 67.8 mm.
  Ur = sy^2 / 2E = 215^2 / 200 000 = 0.23 MJ/m3.  Try: d0 = 12.8 mm, A0 = 128.7 mm2, Fmax = 447 x 128.7 = 57.6 kN.
"""
from met_workshop import *

E_MPA = 100e3


def sig(e):
    if e <= 0.002:
        return E_MPA * e
    if e <= 0.16:
        return 450 - 250 * np.exp(-(e - 0.002) / 0.035)
    u = (e - 0.16) / 0.20
    return sig(0.16) - 70 * u ** 1.8


EY = 0.004149
SY = sig(EY)

N = {
    "intro": "Almost every mechanics exam has one: a stress-strain curve, and a list of questions. What's the modulus? The "
             "yield strength? The tensile strength? The ductility? In this workshop, we'll read one curve, step by step, "
             "and pull out every number.",
    "map": "This is workshop five B, the second workshop for lecture five.",
    "curve": "Here's our curve, for an alloy. Stress in megapascals on the vertical axis, engineering strain on the horizontal "
             "axis. It rises steeply, bends over, reaches a maximum, then falls until fracture. The elastic part is so "
             "steep that we need a zoom: on the right, the first one percent of strain, magnified.",
    "method": "The method, in four reads. Read one: E is the slope of the straight, elastic part. Read two: the yield "
              "strength, with the zero point two percent offset line. Read three: the tensile strength, the highest "
              "point. Read four: the ductility, the plastic strain at fracture.",
    "e1": "Read one: the modulus. On the zoomed plot, pick a point clearly on the straight line: at a strain of zero point "
          "zero zero two, the stress is two hundred megapascals. E equals two hundred over zero point zero zero two: one "
          "hundred thousand megapascals, that's one hundred gigapascals.",
    "e2": "Read two: the yield strength. Start at a strain of zero point zero zero two on the horizontal axis. That's zero "
          "point two percent. Draw a line parallel to the elastic line. Where it meets the curve, read the stress: about "
          "two hundred and fifteen megapascals. That's sigma y.",
    "e3": "Read three: the tensile strength. Go back to the full curve and find the highest point. Here it's about four "
          "hundred and fifty megapascals, at a strain of about zero point one six. Careful: that's the maximum, not the "
          "stress at fracture. And if you're asked for the true stress there: sigma times one plus epsilon, about five "
          "hundred and twenty megapascals.",
    "e4": "Read four: the ductility. Fracture happens at a strain of zero point three six. But when the specimen breaks, "
          "the elastic part springs back. So subtract it: the stress at fracture over E, three seventy-seven over one "
          "hundred thousand, is only zero point zero zero four. The plastic strain is about zero point three five six: a "
          "percent elongation of about thirty-six percent. A fifty millimetre gauge length becomes about sixty-eight "
          "millimetres.",
    "e5": "Bonus read: the resilience, the elastic energy per unit volume. It's the triangle under the elastic part: sigma y "
          "squared over two E. Two hundred and fifteen squared, over two hundred thousand: zero point two three megajoules "
          "per cubic metre. Megapascals are megajoules per cubic metre, so no conversion is needed.",
    "traps": "Exam traps. One: the offset is zero point zero zero two in strain, that's zero point two percent, not zero "
             "point two. Two: the tensile strength is the maximum, not the fracture stress. Three: for ductility, subtract "
             "the elastic recovery. Four: read the axis units: megapascals or ksi, strain or percent.",
    "try_q": "Your turn. A round specimen of this alloy, twelve point eight millimetres in diameter, is pulled until it "
             "breaks. What is the maximum load it can carry? Pause the video.",
    "try_a": "The maximum load is at the tensile strength. The area is pi times six point four squared: one hundred and "
             "twenty-eight point seven square millimetres. Times four hundred and forty-seven megapascals: about fifty-seven "
             "thousand six hundred newtons, or fifty-seven point six kilonewtons.",
    "summary": "Let's summarise. Four reads: E from the elastic slope, yield from the zero point two percent offset, tensile "
               "strength at the maximum, and ductility from the plastic strain at fracture. Plus resilience: sigma y "
               "squared over two E.",
    "next": "That completes lecture five. Next, lecture six: strengthening mechanisms. How do we make a metal stronger, by "
            "getting in the way of dislocations? This is The Science Lantern.",
}
CAPS = {
    "e1": "E = Δσ/Δε = 200 MPa / 0.002 = 100 000 MPa = 100 GPa.",
    "e2": "0.2 % offset line: σ = E (ε − 0.002). Intersection: σy ≈ 215 MPa.",
    "e3": "TS ≈ 450 MPa at ε ≈ 0.16 (maximum). True stress there: σ(1 + ε) ≈ 447 × 1.16 ≈ 520 MPa.",
    "e4": "εf = 0.36; elastic recovery = 377/100 000 ≈ 0.004. Plastic strain ≈ 0.356 → %EL ≈ 36 %. lf = 50 × 1.356 ≈ 67.8 mm.",
    "e5": "Ur = σy² / 2E = 215² / (2 × 100 000) ≈ 0.23 MJ/m³ (1 MPa = 1 MJ/m³).",
    "try_q": "d0 = 12.8 mm. Maximum load?",
    "try_a": "A0 = π × 6.4² = 128.7 mm². F_max = TS × A0 = 447 × 128.7 ≈ 57 600 N ≈ 57.6 kN.",
}

HOT = "#F5B041"


class L05bCurve(Workshop):
    NUM, LETTER = 5, "B"
    TITLE, SUBTITLE = "Reading a Stress-Strain Curve", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 6.6-6.7",
               "ASTM E8/E8M-22, Standard Test Methods for Tension Testing of Metallic Materials",
               "Curve: illustrative alloy data generated for teaching"]

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def run_lines(self, t, lines, fracs, run=0.9):
        for m, fr in zip(lines, fracs):
            self.at(t, fr)
            self.play(Write(m), run_time=run)

    def full_axes(self, c=LEFT * 3.0 + DOWN * 0.3, w=6.4, h=4.2):
        ax = Axes(x_range=[0, 0.4, 0.1], y_range=[0, 500, 100], x_length=w, y_length=h, tips=False,
                  axis_config={"stroke_color": GREY_B, "font_size": 22},
                  x_axis_config={"numbers_to_include": [0.1, 0.2, 0.3, 0.4], "decimal_number_config": {"num_decimal_places": 1}},
                  y_axis_config={"numbers_to_include": [100, 200, 300, 400, 500], "decimal_number_config": {"num_decimal_places": 0}}).move_to(c)
        lab = VGroup(T("stress (MPa)", 20, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.12),
                     T("strain", 20, GREY_A, BOLD).next_to(ax.x_axis, RIGHT, buff=0.12).shift(DOWN * 0.3))
        grid = VGroup(*[DashedLine(ax.c2p(0, y), ax.c2p(0.4, y), stroke_color=GREY_D, stroke_width=1) for y in (100, 200, 300, 400, 500)])
        cv = ax.plot(sig, x_range=[0, 0.36, 0.001], color=WHITE, stroke_width=5)
        return VGroup(grid, ax, lab, cv), ax

    def zoom_axes(self, c=LEFT * 3.0 + DOWN * 0.3, w=6.4, h=4.2):
        ax = Axes(x_range=[0, 0.01, 0.002], y_range=[0, 300, 100], x_length=w, y_length=h, tips=False,
                  axis_config={"stroke_color": GREY_B, "font_size": 22},
                  x_axis_config={"numbers_to_include": [0.002, 0.004, 0.006, 0.008, 0.010], "decimal_number_config": {"num_decimal_places": 3}},
                  y_axis_config={"numbers_to_include": [100, 200, 300], "decimal_number_config": {"num_decimal_places": 0}}).move_to(c)
        lab = VGroup(T("stress (MPa)", 20, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.12),
                     T("strain (zoom)", 20, GREY_A, BOLD).next_to(ax.x_axis, DOWN, buff=0.45))
        grid = VGroup(*[DashedLine(ax.c2p(0, y), ax.c2p(0.01, y), stroke_color=GREY_D, stroke_width=1) for y in (100, 200, 300)])
        cv = ax.plot(sig, x_range=[0, 0.01, 0.0001], color=WHITE, stroke_width=5)
        return VGroup(grid, ax, lab, cv), ax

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

        fg, fax = self.full_axes(c=LEFT * 3.2 + DOWN * 0.3, w=6.0, h=4.0)
        zg, zax = self.zoom_axes(c=RIGHT * 3.6 + DOWN * 0.3, w=5.0, h=4.0)
        zt = T("zoom: first 1 % of strain", 22, GOLD, BOLD).next_to(zg, UP, buff=0.45)
        with self.say("curve") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The curve")
            self.play(FadeIn(fg[:3]), run_time=0.7)
            self.play(Create(fg[3]), run_time=rt(t.duration * 0.35, 2.0), rate_func=linear)
            self.at(t, 0.65)
            self.play(FadeIn(zg[:3]), FadeIn(zt), run_time=0.7)
            self.play(Create(zg[3]), run_time=1.2)

        mc = self.method_card(["E = slope of the elastic line", "σy: 0.2 % offset line", "TS: the highest point",
                               "%EL: plastic strain at fracture × 100"], "Four reads").move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(2, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.08, 0.3, 0.6, 0.78)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- read 1: E ----------------------------------------------------------------------------------------------------
        zg1, z1 = self.zoom_axes(c=LEFT * 3.2 + DOWN * 0.2, w=6.0, h=4.2)
        pt = Dot(z1.c2p(0.002, 200), color=GOLD, radius=0.09)
        hl = DashedLine(z1.c2p(0, 200), z1.c2p(0.002, 200), stroke_color=GOLD, stroke_width=3)
        vl = DashedLine(z1.c2p(0.002, 0), z1.c2p(0.002, 200), stroke_color=GOLD, stroke_width=3)
        l1 = self.math_lines([r"E = \frac{\Delta\sigma}{\Delta\varepsilon} = \frac{200\ \text{MPa}}{0.002}",
                              r"E = 100\,000\ \text{MPa}",
                              r"E = 100\ \text{GPa}"], x0=1.2, top=1.6, size=46, w=5.6, buff=0.4)
        l1[2].set_color(GOLD)
        with self.say("e1") as t:
            self.clear()
            self.set_chapter(3, "Read 1: modulus E")
            self.play(FadeIn(zg1), run_time=0.8)
            self.at(t, 0.15)
            self.play(Create(hl), Create(vl), FadeIn(pt, scale=1.5), run_time=1.0)
            self.run_lines(t, l1, [0.4, 0.62, 0.82], run=1.0)

        # ---- read 2: yield -------------------------------------------------------------------------------------------------
        zg2, z2 = self.zoom_axes(c=LEFT * 3.2 + DOWN * 0.2, w=6.0, h=4.2)
        off = Line(z2.c2p(0.002, 0), z2.c2p(0.002 + 290 / E_MPA, 290), stroke_color=BLUE_M, stroke_width=5)
        st0 = Dot(z2.c2p(0.002, 0), color=BLUE_M, radius=0.09)
        ip = Dot(z2.c2p(EY, SY), color=GOLD, radius=0.1)
        ipl = DashedLine(z2.c2p(0, SY), z2.c2p(EY, SY), stroke_color=GOLD, stroke_width=3)
        l2 = self.math_lines([r"\text{start at } \varepsilon = 0.002 \ (= 0.2\,\%)",
                              r"\text{parallel to the elastic line}",
                              r"\sigma_y \approx 215\ \text{MPa}"], x0=1.2, top=1.6, size=44, w=5.6, buff=0.4)
        l2[2].set_color(GOLD)
        with self.say("e2") as t:
            self.clear()
            self.set_chapter(4, "Read 2: yield strength")
            self.play(FadeIn(zg2), run_time=0.8)
            self.at(t, 0.1)
            self.play(FadeIn(st0, scale=1.5), Write(l2[0]), run_time=1.0)
            self.at(t, 0.35)
            self.play(Create(off), Write(l2[1]), run_time=1.4)
            self.at(t, 0.65)
            self.play(FadeIn(ip, scale=1.5), Create(ipl), run_time=0.8)
            self.play(Write(l2[2]), run_time=0.8)

        # ---- read 3: TS ----------------------------------------------------------------------------------------------------
        fg3, f3 = self.full_axes(c=LEFT * 3.2 + DOWN * 0.3, w=6.0, h=4.2)
        mp = Dot(f3.c2p(0.16, sig(0.16)), color=GOLD, radius=0.1)
        mpl = DashedLine(f3.c2p(0, sig(0.16)), f3.c2p(0.16, sig(0.16)), stroke_color=GOLD, stroke_width=3)
        fr = Dot(f3.c2p(0.36, sig(0.36)), color=RED_M, radius=0.09)
        frl = T("fracture: not TS!", 20, RED_M, BOLD).next_to(fr, DOWN, buff=0.15)
        l3 = self.math_lines([r"\text{TS} \approx 450\ \text{MPa} \quad (\varepsilon \approx 0.16)",
                              r"\sigma_T = \sigma(1+\varepsilon) \approx 447 \times 1.16",
                              r"\sigma_T \approx 520\ \text{MPa}"], x0=1.2, top=1.6, size=44, w=5.6, buff=0.4)
        l3[0].set_color(GOLD)
        with self.say("e3") as t:
            self.clear()
            self.set_chapter(5, "Read 3: tensile strength")
            self.play(FadeIn(fg3), run_time=0.8)
            self.at(t, 0.12)
            self.play(FadeIn(mp, scale=1.5), Create(mpl), run_time=0.8)
            self.play(Write(l3[0]), run_time=0.9)
            self.at(t, 0.45)
            self.play(FadeIn(fr), FadeIn(frl), run_time=0.6)
            self.at(t, 0.65)
            self.play(Write(l3[1]), run_time=1.0)
            self.play(Write(l3[2]), run_time=0.8)

        # ---- read 4: ductility -------------------------------------------------------------------------------------------------
        fg4, f4 = self.full_axes(c=LEFT * 3.2 + DOWN * 0.3, w=6.0, h=4.2)
        ef_el = sig(0.36) / E_MPA
        back = Line(f4.c2p(0.36, sig(0.36)), f4.c2p(0.36 - ef_el, 0), stroke_color=HOT, stroke_width=4)
        fr4 = Dot(f4.c2p(0.36, sig(0.36)), color=RED_M, radius=0.09)
        mark = Arrow(f4.c2p(0.36 - ef_el, 0) + DOWN * 0.55, f4.c2p(0.36 - ef_el, 0) + DOWN * 0.05, buff=0, color=HOT, stroke_width=5)
        l4 = self.math_lines([r"\varepsilon_f = 0.36",
                              r"\text{elastic recovery} = \frac{377}{100\,000} \approx 0.004",
                              r"\varepsilon_{\text{plastic}} \approx 0.356 \;\Rightarrow\; \%EL \approx 36\,\%",
                              r"l_0 = 50\ \text{mm} \;\Rightarrow\; l_f \approx 50 \times 1.356 = 67.8\ \text{mm}"], x0=0.9, top=1.8, size=40, w=5.9, buff=0.38)
        l4[2].set_color(GOLD)
        with self.say("e4") as t:
            self.clear()
            self.set_chapter(6, "Read 4: ductility")
            self.play(FadeIn(fg4), run_time=0.8)
            self.play(FadeIn(fr4, scale=1.5), Write(l4[0]), run_time=0.8)
            self.at(t, 0.2)
            self.play(Create(back), GrowArrow(mark), run_time=1.0)
            self.at(t, 0.3)
            self.play(Write(l4[1]), run_time=1.1)
            self.at(t, 0.6)
            self.play(Write(l4[2]), run_time=1.0)
            self.at(t, 0.82)
            self.play(Write(l4[3]), run_time=1.0)

        # ---- bonus: resilience ---------------------------------------------------------------------------------------------
        zg5, z5 = self.zoom_axes(c=LEFT * 3.2 + DOWN * 0.2, w=6.0, h=4.2)
        tri = Polygon(z5.c2p(0, 0), z5.c2p(EY, 0), z5.c2p(EY, SY), fill_color=GREEN_M, fill_opacity=0.5, stroke_color=GREEN_M, stroke_width=2)
        l5 = self.math_lines([r"U_r = \frac{\sigma_y^2}{2E}",
                              r"U_r = \frac{215^2}{2 \times 100\,000}",
                              r"U_r \approx 0.23\ \text{MJ/m}^3"], x0=1.2, top=1.6, size=48, w=5.6, buff=0.4)
        l5[2].set_color(GOLD)
        with self.say("e5") as t:
            self.clear()
            self.set_chapter(7, "Bonus: resilience")
            self.play(FadeIn(zg5), run_time=0.8)
            self.play(FadeIn(tri), run_time=0.8)
            self.run_lines(t, l5, [0.3, 0.55, 0.72], run=1.0)

        # ---- traps -----------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  offset = 0.002 strain (0.2 %), not 0.2", 32, WHITE, BOLD),
                    T("2.  TS = the maximum, not the fracture stress", 32, WHITE, BOLD),
                    T("3.  %EL: subtract the elastic recovery", 32, WHITE, BOLD),
                    T("4.  read the axis units (MPa or ksi, strain or %)", 32, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(8, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.35, 0.58, 0.78)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn --------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A specimen of this alloy, 12.8 mm in diameter, is pulled until it breaks.\nWhat is the maximum load it can carry?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(9, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"A_0 = \pi \times 6.4^2 = 128.7\ \text{mm}^2",
                              r"F_{\max} = \text{TS} \times A_0 = 447 \times 128.7",
                              r"F_{\max} \approx 57\,600\ \text{N} = 57.6\ \text{kN}"], x0=-4.2, top=1.2, size=48, w=10.0, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.05, 0.45, 0.72], run=1.1)

        # ---- summary ------------------------------------------------------------------------------------------------------------
        st = self.table(["read", "how", "here"], [["E", "slope of the elastic line", "100 GPa"], ["σy", "0.2 % offset line", "215 MPa"],
                                                  ["TS", "highest point", "450 MPa"], ["%EL", "plastic strain at fracture", "36 %"],
                                                  ["Ur", "σy² / 2E", "0.23 MJ/m³"]], [2.0, 6.0, 3.2], size=30).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(10, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.14, 0.4))

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("LECTURE 06", GOLD, 28), T("Strengthening Mechanisms", 60, WHITE, HEAVY),
                     T("how to make metals stronger", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

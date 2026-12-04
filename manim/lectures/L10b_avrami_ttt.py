"""Metallurgy Lecture 10, Workshop 10B: Avrami kinetics and TTT paths, step by step (16:9, narrated).

    cd manim/lectures
    manim L10b_avrami_ttt.py L10bAvramiTTT

Avrami: y = 1 - exp(-k t^n);  k = -ln(1 - y)/t^n;  t = (-ln(1 - y)/k)^(1/n);  t0.5 = (ln 2 / k)^(1/n);  rate = 1/t0.5
Numbers (checked with Python):
  Ex1  n = 2.5, y = 0.30 at 100 min: k = 0.357/100^2.5 = 3.57e-6;  t0.5 = (0.693/3.57e-6)^0.4 = 130 min;  rate = 7.7e-3 /min
  Ex2  same, t = 200 min: y = 1 - exp(-3.57e-6 x 200^2.5) = 0.87
  Ex3  y = 0.20 at 280 s, y = 0.60 at 425 s:  n = (ln 0.916 - ln 0.223)/(ln 425 - ln 280) = 3.38;  k = 1.16e-9;  t0.5 = 391 s
TTT paths on the schematic eutectoid diagram (ttt.py): 650 C: start 3 s, 50 % 15 s, finish 58 s; 600 C finish 21 s;
  350 C finish 150 s; 250 C start 17 s; Ms = 220 C.
  Ex4  (a) 350 C, hold 1e4 s, quench -> 100 % bainite; (b) 250 C, hold 5 s, quench -> 100 % martensite;
       (c) 650 C, hold 15 s, quench -> 50 % fine pearlite + 50 % martensite
  Try  600 C, hold 100 s, quench -> 100 % fine pearlite
"""
import math
from met_workshop import *
from ttt import TTT, times, P_COL, B_COL, M_COL

N = {
    "intro": "In lecture ten, we met the S-shaped Avrami curve and the TTT diagram. In this workshop, we calculate "
             "transformation times with the Avrami equation, and then follow heat-treatment paths on a TTT diagram, to "
             "predict exactly what forms. Step by step.",
    "map": "This is workshop ten B, the second workshop for lecture ten.",
    "tools": "The toolbox. The Avrami equation: y equals one minus the exponential of minus k t to the n. Rearranged for k: "
             "k equals minus the natural log of one minus y, over t to the n. Rearranged for time: t equals minus the "
             "natural log of one minus y, over k, all to the power one over n. And the rate is one over the time to fifty "
             "percent.",
    "trick": "For two data points, take logs twice. The natural log of minus the natural log of one minus y, equals the "
             "natural log of k, plus n times the natural log of t. That's a straight line. Its slope is n.",
    "method": "The method for TTT paths. Step one: follow the path to each holding temperature. Step two: compare the "
              "holding time with the start, fifty percent and finish curves. Step three: on the final quench, any austenite "
              "left becomes martensite. Step four: add up the fractions.",
    "e1a": "Example one. A recrystallization follows the Avrami equation with n equal to two point five. After one hundred "
           "minutes, thirty percent has transformed. Find k, and the rate.",
    "e1b": "K equals minus the natural log of zero point seven, over one hundred to the two point five. That's zero point "
           "three five seven over one hundred thousand: three point five seven times ten to the minus six.",
    "e1c": "T zero point five equals the natural log of two over k, to the power one over two point five: about one "
           "hundred thirty minutes. The rate is one over that: seven point seven times ten to the minus three per minute.",
    "e2a": "Example two, same process. What fraction has transformed after two hundred minutes?",
    "e2b": "Y equals one minus the exponential of minus three point five seven times ten to the minus six, times two hundred "
           "to the two point five. Two hundred to the two point five is five hundred sixty-six thousand. The exponent is "
           "minus two point zero two. So y equals zero point eight seven. Double the time, from thirty to eighty-seven "
           "percent.",
    "e3a": "Example three. We measure twenty percent transformed at two hundred eighty seconds, and sixty percent at four "
           "hundred twenty-five seconds. Find n, k, and the time to fifty percent.",
    "e3b": "Double logs. For the first point: the natural log of minus the natural log of zero point eight: minus one "
           "point five zero. For the second: the natural log of minus the natural log of zero point four: minus zero point "
           "zero eight seven. The natural logs of the times: five point six three and six point zero five.",
    "e3c": "N is the slope: one point four one three over zero point four one seven: three point three eight. Then k equals zero point "
           "two two three over two hundred eighty to the three point three eight: one point one six times ten to the minus "
           "nine. And t zero point five comes out at three hundred ninety-one seconds.",
    "e4a": "Example four, on our schematic TTT diagram for a eutectoid steel. Path a: quench to three hundred fifty degrees, "
           "hold for ten thousand seconds, then quench to room temperature.",
    "e4b": "At three fifty, transformation finishes at about one hundred fifty seconds. Ten thousand seconds is far beyond. "
           "So everything becomes bainite, and the final quench changes nothing. One hundred percent bainite.",
    "e4c": "Path b: quench to two hundred fifty, hold five seconds, then quench. At two fifty, the start curve is at about "
           "seventeen seconds. Five seconds is too short: still all austenite. The final quench takes it below M s and "
           "M ninety: one hundred percent martensite.",
    "e4d": "Path c: quench to six hundred fifty, hold fifteen seconds, then quench. Fifteen seconds is on the fifty percent "
           "curve: half has become fine pearlite. The other half is still austenite, and the quench turns it into "
           "martensite. Fifty percent fine pearlite, fifty percent martensite.",
    "traps": "Exam traps. One: a TTT diagram is for isothermal holds; continuous cooling needs a CCT diagram. Two: once "
             "pearlite or bainite has formed, a later quench doesn't change it. Three: only remaining austenite can become "
             "martensite, and only below M s. Four: read the log time axis carefully: each step is a factor of ten.",
    "try_q": "Your turn. On the same diagram: quench to six hundred degrees, hold one hundred seconds, then quench to room "
             "temperature. What's the final microstructure? Pause the video.",
    "try_a": "At six hundred, the transformation finishes in about twenty seconds. One hundred seconds is longer, so it's all "
             "fine pearlite. The final quench changes nothing: one hundred percent fine pearlite.",
    "summary": "Let's summarise. Avrami: y equals one minus exp of minus k t to the n. Solve for k, or for t, with natural "
               "logs. Two data points: double logs give n as a slope. On a TTT diagram, compare each hold with the start "
               "and finish curves, remember that only leftover austenite becomes martensite, and add the fractions.",
    "next": "Next, lecture eleven: failure. Why things break, by fracture, fatigue and creep, and how engineers stop it. "
            "This is The Science Lantern.",
}
CAPS = {
    "tools": "y = 1 − exp(−k tⁿ).  k = −ln(1 − y)/tⁿ.  t = [−ln(1 − y)/k]^(1/n).  rate = 1/t0.5.",
    "trick": "ln[−ln(1 − y)] = ln k + n ln t  → straight line, slope n.",
    "e1b": "k = −ln(0.70)/100^2.5 = 0.357/10⁵ = 3.57 × 10⁻⁶.",
    "e1c": "t0.5 = (ln 2 / k)^(1/2.5) ≈ 130 min;  rate = 1/130 ≈ 7.7 × 10⁻³ min⁻¹.",
    "e2b": "y = 1 − exp(−3.57 × 10⁻⁶ × 200^2.5) = 1 − exp(−2.02) = 0.87.",
    "e3b": "ln(−ln 0.8) = −1.50;  ln(−ln 0.4) = −0.087;  ln 280 = 5.63;  ln 425 = 6.05.",
    "e3c": "n = 1.413/0.417 = 3.38;  k = 0.223/280^3.38 = 1.16 × 10⁻⁹;  t0.5 ≈ 391 s.",
    "e4b": "350 °C: finish ≈ 150 s, held 10⁴ s → 100 % bainite.",
    "e4c": "250 °C: start ≈ 17 s, held 5 s → quench → 100 % martensite.",
    "e4d": "650 °C: 50 % at ≈ 15 s → 50 % fine pearlite + 50 % martensite.",
    "try_q": "600 °C, hold 100 s, quench: final microstructure?",
    "try_a": "600 °C: finish ≈ 21 s → 100 % fine pearlite.",
}

X0, W = -6.2, 12.4


class L10bAvramiTTT(Workshop):
    NUM, LETTER = 10, "B"
    TITLE, SUBTITLE = "Avrami & TTT Paths", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 10",
               "M. Avrami, Kinetics of phase change, J. Chem. Phys. 7 (1939) 1103; 8 (1940) 212",
               "TTT diagram drawn schematically after Callister Fig. 10.22; times read from the schematic"]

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

    def path(self, d, Th, th, col=RED_M):
        pts = [d.p(0.1, 760), d.p(0.13, Th), d.p(th, Th), d.p(th, 25)]
        return VMobject(stroke_color=col, stroke_width=7).set_points_as_corners(pts)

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

        tb = VGroup(MathTex(r"y = 1 - \exp(-k\,t^n)", font_size=58, color=GOLD),
                    MathTex(r"k = \frac{-\ln(1 - y)}{t^n}", font_size=50),
                    MathTex(r"t = \left[\frac{-\ln(1 - y)}{k}\right]^{1/n}", font_size=50),
                    MathTex(r"\text{rate} = \frac{1}{t_{0.5}}, \qquad t_{0.5} = \left(\frac{\ln 2}{k}\right)^{1/n}", font_size=46)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.05)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.3, 0.55, 0.8)):
                self.at(t, f)
                self.play(Write(tb[k]), run_time=1.0)

        dl = MathTex(r"\ln\!\left[-\ln(1 - y)\right] = \ln k + n \ln t", font_size=58, color=GOLD).move_to(UP * 0.6)
        dln = VGroup(T("y-axis: ln[−ln(1 − y)]", 26, WHITE, BOLD), T("x-axis: ln t", 26, WHITE, BOLD), T("slope = n", 30, GOLD, HEAVY)).arrange(RIGHT, buff=0.7).move_to(DOWN * 1.0)
        with self.say("trick") as t:
            self.clear()
            self.set_chapter(2, "Two points: double logs")
            self.play(Write(dl), run_time=1.6)
            self.at(t, 0.6)
            self.play(FadeIn(dln[:2]), run_time=0.6)
            self.at(t, 0.85)
            self.play(FadeIn(dln[2]), run_time=0.5)

        mc = self.method_card(["follow the path to each hold", "compare hold time with start / 50 % / finish",
                               "final quench: leftover γ → martensite", "add up the fractions"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method for TTT paths")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.55, 0.8)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- Avrami examples -------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Find k and the rate", "given:  n = 2.5,  y = 0.30 after 100 min")
        l1 = self.math_lines([r"k = \frac{-\ln(0.70)}{100^{2.5}} = \frac{0.357}{10^{5}} = 3.57 \times 10^{-6}",
                              r"t_{0.5} = \left(\frac{0.693}{3.57 \times 10^{-6}}\right)^{1/2.5} \approx 130\ \text{min}",
                              r"\text{rate} = \frac{1}{130} \approx 7.7 \times 10^{-3}\ \text{min}^{-1}"], x0=-4.6, top=1.3, size=44, w=9.8, buff=0.45)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:1], [0.05], run=1.4)
        with self.say("e1c") as t:
            self.run_lines(t, l1[1:], [0.02, 0.6], run=1.3)

        h2 = self.head("EXAMPLE 2", "Fraction after 200 min", "given:  n = 2.5,  k = 3.57 × 10⁻⁶,  t = 200 min")
        l2 = self.math_lines([r"200^{2.5} = 5.66 \times 10^{5}",
                              r"k\,t^n = 3.57 \times 10^{-6} \times 5.66 \times 10^{5} = 2.02",
                              r"y = 1 - e^{-2.02} = 0.87"], x0=-4.2, top=1.25, size=46, w=9.0, buff=0.5)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.15, 0.35, 0.62], run=1.1)

        h3 = self.head("EXAMPLE 3", "Two measurements: find n, k and t0.5", "given:  y = 0.20 at 280 s;   y = 0.60 at 425 s")
        l3 = self.math_lines([r"\ln[-\ln 0.8] = -1.50, \qquad \ln[-\ln 0.4] = -0.087",
                              r"\ln 280 = 5.635, \qquad \ln 425 = 6.052",
                              r"n = \frac{-0.087 - (-1.500)}{6.052 - 5.635} = \frac{1.413}{0.417} = 3.38",
                              r"k = \frac{0.223}{280^{3.38}} = 1.16 \times 10^{-9}",
                              r"t_{0.5} = \left(\frac{0.693}{1.16 \times 10^{-9}}\right)^{1/3.38} \approx 391\ \text{s}"], x0=-4.6, top=1.35, size=40, w=9.8, buff=0.3)
        l3[2].set_color(GOLD)
        l3[4].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3[:2], [0.05, 0.6], run=1.2)
        with self.say("e3c") as t:
            self.run_lines(t, l3[2:], [0.02, 0.4, 0.7], run=1.2)

        # ---- TTT paths ---------------------------------------------------------------------------------------------------------
        def tttscene(given, lbl):
            d = TTT(c=LEFT * 2.4 + DOWN * 0.3, w=7.2, h=3.9, size=18)
            h = self.head(lbl, "TTT paths on a eutectoid steel", given)
            return d, h
        d4, h4 = tttscene("path a: quench to 350 °C, hold 10⁴ s, quench", "EXAMPLE 4a")
        pa = self.path(d4, 350, 1e4)
        ra = VGroup(T(f"finish at 350 °C ≈ {times(350)[2]:.0f} s", 22, WHITE, BOLD), T("held 10⁴ s: complete", 22, WHITE, BOLD),
                    T("→ 100 % bainite", 28, B_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.6 + DOWN * 0.2)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
            self.add(d4)
            self.play(FadeIn(d4), run_time=0.8)
            self.at(t, 0.5)
            self.play(Create(pa), run_time=2.0)
        with self.say("e4b") as t:
            self.play(FadeIn(ra[0]), Indicate(d4.finish, color=B_COL), run_time=1.0)
            self.at(t, 0.35)
            self.play(FadeIn(ra[1]), run_time=0.5)
            self.at(t, 0.7)
            self.play(FadeIn(ra[2]), run_time=0.6)

        gb = T("path b: quench to 250 °C, hold 5 s, quench", 26, GOLD, BOLD)
        fitw(gb, W)
        gb.move_to(h4[1], aligned_edge=LEFT)
        pb_ = self.path(d4, 250, 5, col="#5DADE2")
        rb = VGroup(T(f"start at 250 °C ≈ {times(250)[0]:.0f} s", 22, WHITE, BOLD), T("held 5 s: nothing yet", 22, WHITE, BOLD),
                    T("quench below Ms, M90", 22, WHITE, BOLD), T("→ 100 % martensite", 28, M_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.6 + DOWN * 0.2)
        with self.say("e4c") as t:
            self.play(FadeOut(ra), FadeOut(pa), Transform(h4[1], gb), run_time=0.6)
            self.play(Create(pb_), run_time=1.6)
            self.play(FadeIn(rb[0]), Indicate(d4.start, color=GOLD), run_time=0.9)
            self.at(t, 0.4)
            self.play(FadeIn(rb[1]), run_time=0.5)
            self.at(t, 0.6)
            self.play(FadeIn(rb[2]), run_time=0.5)
            self.at(t, 0.85)
            self.play(FadeIn(rb[3]), run_time=0.6)

        gc = T("path c: quench to 650 °C, hold 15 s, quench", 26, GOLD, BOLD)
        fitw(gc, W)
        gc.move_to(h4[1], aligned_edge=LEFT)
        pc = self.path(d4, 650, times(650)[1], col=P_COL)
        rc = VGroup(T("650 °C: 50 % curve at ≈ 15 s", 22, WHITE, BOLD), T("half → fine pearlite", 22, P_COL, BOLD),
                    T("rest → martensite on quench", 22, M_COL, BOLD), T("→ 50 % fine pearlite", 26, P_COL, HEAVY),
                    T("   + 50 % martensite", 26, M_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(RIGHT * 4.6 + DOWN * 0.2)
        fitw(rc, 4.2).move_to(RIGHT * 4.75 + DOWN * 0.2)
        with self.say("e4d") as t:
            self.play(FadeOut(rb), FadeOut(pb_), Transform(h4[1], gc), run_time=0.6)
            self.play(Create(pc), run_time=1.6)
            self.play(FadeIn(rc[0]), Indicate(d4.half, color=GOLD), run_time=0.9)
            self.at(t, 0.3)
            self.play(FadeIn(rc[1]), run_time=0.5)
            self.at(t, 0.55)
            self.play(FadeIn(rc[2]), run_time=0.5)
            self.at(t, 0.8)
            self.play(FadeIn(rc[3:]), run_time=0.6)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  TTT = isothermal holds;  continuous cooling → CCT", 30, WHITE, BOLD),
                    T("2.  pearlite / bainite don't change on a later quench", 30, WHITE, BOLD),
                    T("3.  only leftover austenite → martensite, below Ms", 30, WHITE, BOLD),
                    T("4.  log time axis: each step is × 10", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.55, 0.8)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Same TTT diagram: quench to 600 °C, hold 100 s,\nthen quench to room temperature. Final microstructure?").move_to(UP * 1.6)
        pbg = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pbg), run_time=0.5)
        self.wait(5.0)
        d5 = TTT(c=LEFT * 2.4 + DOWN * 0.55, w=6.6, h=3.4, size=16, labels=False)
        p5 = self.path(d5, 600, 100, col=P_COL)
        r5 = VGroup(T(f"600 °C: finish ≈ {times(600)[2]:.0f} s", 22, WHITE, BOLD), T("held 100 s: complete", 22, WHITE, BOLD),
                    T("→ 100 % fine pearlite", 28, P_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.4 + DOWN * 0.4)
        with self.say("try_a") as t:
            self.play(FadeOut(pbg), yt.animate.scale(0.7).move_to(UP * 2.45), run_time=0.5)
            self.add(d5)
            self.play(FadeIn(d5), run_time=0.6)
            self.play(Create(p5), run_time=1.2)
            self.play(FadeIn(r5[0]), run_time=0.5)
            self.at(t, 0.45)
            self.play(FadeIn(r5[1]), run_time=0.5)
            self.at(t, 0.7)
            self.play(FadeIn(r5[2]), run_time=0.5)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"y = 1 - \exp(-k\,t^n) \qquad \ln[-\ln(1-y)] = \ln k + n \ln t", font_size=46, color=GOLD),
                    T("hold time vs start / 50 % / finish curves", 30, WHITE, HEAVY),
                    T("only leftover austenite → martensite;  add the fractions", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.6)
            self.at(t, 0.55)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.8)
            self.play(FadeIn(sm[2]), run_time=0.5)

        nxt = VGroup(T("NEXT LECTURE", 26, GREY_B, BOLD), chip("LECTURE 11", GOLD, 28), T("Failure", 64, WHITE, HEAVY),
                     T("fracture, fatigue and creep", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

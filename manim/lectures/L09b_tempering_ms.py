"""Metallurgy Lecture 09, Workshop 9B: tempering parameter (Hollomon-Jaffe) and martensite start (Andrews), step by step (16:9, narrated).

    cd manim/lectures
    manim L09b_tempering_ms.py L09bTemperingMs

Formulas:
  Hollomon-Jaffe (1945):  P = T (C + log10 t),  T in kelvin, t in hours, C ~ 20 for carbon and low-alloy steels
  Andrews (1965), linear: Ms (C) = 539 - 423 C - 30.4 Mn - 17.7 Ni - 12.1 Cr - 7.5 Mo   (wt%)
Numbers (checked with Python):
  Ex1  2 h at 600 C: P = 873 x (20 + 0.301) = 17 720
  Ex2  1 h at 550 C: P = 823 x 20 = 16 460 -> at 500 C: log t = 16460/773 - 20 = 1.294, t = 19.7 h; at 600 C: t = 0.072 h = 4.3 min
  Ex3  same P in 4 h: T = 16460/(20 + 0.602) = 799 K = 526 C
  Ex4  Ms: 1040 (0.40 C, 0.75 Mn) = 347 C; 4340 (0.40 C, 0.70 Mn, 1.8 Ni, 0.8 Cr, 0.25 Mo) = 305 C; 1095 (0.95 C, 0.40 Mn) = 125 C
  Try  1 h at 600 C -> time at 550 C: log t = 17460/823 - 20 = 1.215, t = 16.4 h
"""
from met_workshop import *

TC, MSC = "#F5B041", "#5DADE2"

N = {
    "intro": "In lecture nine, we quenched steel into martensite, then tempered it. Two questions come up in every heat "
             "treatment shop and many exams. How do time and temperature trade off in tempering? And at what temperature "
             "does martensite start to form? In this workshop, we calculate both, step by step.",
    "map": "This is workshop nine B, the second workshop for lecture nine.",
    "hj": "Tool one: the Hollomon-Jaffe tempering parameter. P equals T, times C plus the log of t. T must be in kelvin, t "
          "in hours, and C is a constant, about twenty for carbon and low-alloy steels. The idea: two tempering treatments "
          "with the same P give about the same hardness.",
    "hj2": "Look at the shape. Time sits inside a logarithm, temperature multiplies everything. Ten times longer adds just "
           "one to the bracket. A few tens of degrees does the same. Temperature matters much more than time.",
    "ms": "Tool two: Andrews' formula for the martensite start temperature, M s, in degrees Celsius. M s equals five "
          "thirty-nine, minus four twenty-three times the carbon, minus thirty point four times manganese, minus seventeen "
          "point seven times nickel, minus twelve point one times chromium, minus seven point five times molybdenum. All in "
          "weight percent. Every alloying element pushes M s down; carbon pushes hardest.",
    "method": "The method. Step one: convert to kelvin and hours, or collect the composition. Step two: compute P, or M s. "
              "Step three: for an equivalent treatment, set the two P values equal and solve. Step four: sanity check the "
              "answer.",
    "e1a": "Example one. A steel is tempered for two hours at six hundred degrees Celsius. Calculate the tempering parameter.",
    "e1b": "Kelvin: six hundred plus two seventy-three, eight seventy-three. Log of two is zero point three zero one. P equals "
           "eight seventy-three times twenty point three zero one: about seventeen thousand seven hundred.",
    "e2a": "Example two. A treatment of one hour at five fifty degrees gives the hardness we want. What time at five hundred "
           "degrees gives the same result? And at six hundred?",
    "e2b": "First, the target P: eight twenty-three kelvin times twenty plus log one, which is zero. P equals sixteen "
           "thousand four hundred sixty.",
    "e2c": "At five hundred degrees, seven seventy-three kelvin: twenty plus log t equals sixteen thousand four sixty over "
           "seven seventy-three, twenty-one point two nine. So log t is one point two nine, and t is about nineteen point "
           "seven hours. Fifty degrees cooler costs twenty times longer.",
    "e2d": "At six hundred degrees, eight seventy-three kelvin: log t equals eighteen point eight five minus twenty, minus "
           "one point one five. So t is zero point zero seven hours: about four minutes.",
    "e3a": "Example three. The furnace is free for four hours. What temperature matches one hour at five fifty?",
    "e3b": "Set P equal: T times twenty plus log four equals sixteen thousand four sixty. Log four is zero point six zero "
           "two. T equals sixteen thousand four sixty over twenty point six zero two: seven ninety-nine kelvin, about five "
           "twenty-six degrees Celsius.",
    "e4a": "Example four: M s. Compare three steels: ten-forty, forty-three forty, and ten ninety-five.",
    "e4b": "Ten-forty: zero point four carbon, zero point seven five manganese. M s equals five thirty-nine minus one sixty-"
           "nine point two minus twenty-two point eight: about three forty-seven degrees. Forty-three forty adds nickel, "
           "chromium and molybdenum: about three hundred five degrees. Ten ninety-five, with zero point nine five carbon: "
           "only about one twenty-five degrees.",
    "e4c": "Why does it matter? A low M s means martensite forms late in the quench, when the part is nearly cold, with "
           "bigger stresses and some austenite that may not transform at all. High-carbon steels need careful quenching.",
    "traps": "Exam traps. One: kelvin in Hollomon-Jaffe, not Celsius. Two: time in hours when C is twenty. Three: log base "
             "ten, not natural log. Four: Andrews gives M s in Celsius, with composition in weight percent, and it's an "
             "empirical fit: expect about plus or minus twenty-five degrees.",
    "try_q": "Your turn. A part was tempered for one hour at six hundred degrees. How long at five fifty gives the same "
             "parameter? Pause the video.",
    "try_a": "P equals eight seventy-three times twenty: seventeen thousand four sixty. At eight twenty-three kelvin, log t "
             "equals twenty-one point two one minus twenty: one point two one. So t is about sixteen point four hours.",
    "summary": "Let's summarise. Hollomon-Jaffe: P equals T in kelvin times twenty plus log of t in hours. Equal P, equal "
               "tempering. Temperature dominates time. Andrews: M s equals five thirty-nine minus four twenty-three C, "
               "minus terms for manganese, nickel, chromium and molybdenum. More carbon or alloy: lower M s.",
    "next": "Next, lecture ten: phase transformations. Nucleation, growth, the S-curve, and the TTT diagrams that tell us "
            "exactly when pearlite, bainite and martensite form. This is The Science Lantern.",
}
CAPS = {
    "hj": "Hollomon–Jaffe: P = T (C + log t),  T in K,  t in h,  C ≈ 20.",
    "ms": "Andrews: Ms (°C) = 539 − 423 C − 30.4 Mn − 17.7 Ni − 12.1 Cr − 7.5 Mo   (wt%).",
    "e1b": "P = 873 × (20 + log 2) = 873 × 20.301 ≈ 17 720.",
    "e2b": "Target: P = 823 × (20 + log 1) = 16 460.",
    "e2c": "500 °C: log t = 16460/773 − 20 = 1.294 → t ≈ 19.7 h.",
    "e2d": "600 °C: log t = 16460/873 − 20 = −1.146 → t ≈ 0.072 h ≈ 4.3 min.",
    "e3b": "T = 16460/(20 + log 4) = 16460/20.602 ≈ 799 K ≈ 526 °C.",
    "e4b": "1040: Ms ≈ 347 °C.   4340: ≈ 305 °C.   1095: ≈ 125 °C.",
    "try_q": "1 h at 600 °C. Equivalent time at 550 °C?",
    "try_a": "P = 873 × 20 = 17 460.  log t = 17460/823 − 20 = 1.215 → t ≈ 16.4 h.",
}

X0, W = -6.2, 12.4


class L09bTemperingMs(Workshop):
    NUM, LETTER = 9, "B"
    TITLE, SUBTITLE = "Tempering & Ms Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["J.H. Hollomon & L.D. Jaffe, Time-temperature relations in tempering steel, Trans. AIME 162 (1945) 223",
               "K.W. Andrews, Empirical formulae for the calculation of some transformation temperatures, J. Iron Steel Inst. 203 (1965) 721",
               "G. Krauss, Steels: Processing, Structure, and Performance, 2nd ed., ASM International (2015)",
               "Compositions: nominal AISI/SAE values (mid-range)"]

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
            self.play(Indicate(wm[1][1], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- tool 1: Hollomon-Jaffe ---------------------------------------------------------------------------------------------
        hj = MathTex(r"P = T\,(C + \log_{10} t)", font_size=80, color=TC).move_to(UP * 1.2)
        hjn = VGroup(T("T in kelvin", 26, WHITE, BOLD), T("t in hours", 26, WHITE, BOLD), T("C ≈ 20 (carbon and low-alloy steels)", 26, WHITE, BOLD)).arrange(RIGHT, buff=0.6).next_to(hj, DOWN, buff=0.5)
        fitw(hjn, 12.0)
        same = T("same P  →  about the same hardness", 30, GOLD, HEAVY).move_to(DOWN * 1.4)
        with self.say("hj") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Tool 1: tempering parameter")
            self.play(Write(hj), run_time=1.3)
            for k, f in enumerate((0.3, 0.42, 0.55)):
                self.at(t, f)
                self.play(FadeIn(hjn[k], shift=UP * 0.15), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeIn(same), run_time=0.6)

        cmp_ = VGroup(VGroup(T("time × 10", 30, WHITE, HEAVY), MathTex(r"\log t \ \text{rises by } 1", font_size=40)).arrange(DOWN, buff=0.25),
                      VGroup(T("T + 40 °C", 30, WHITE, HEAVY), MathTex(r"P \ \text{rises by about the same}", font_size=40)).arrange(DOWN, buff=0.25)).arrange(RIGHT, buff=1.4).move_to(DOWN * 1.25)
        dom = T("temperature dominates time", 30, GOLD, HEAVY).move_to(DOWN * 2.45)
        with self.say("hj2") as t:
            self.play(FadeOut(same), FadeOut(hjn), hj.animate.move_to(UP * 1.6), run_time=0.6)
            self.play(Indicate(hj[0][4:13], color=WHITE), run_time=1.0)
            self.at(t, 0.35)
            self.play(FadeIn(cmp_[0]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(cmp_[1]), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(dom), run_time=0.5)

        # ---- tool 2: Andrews Ms -------------------------------------------------------------------------------------------------
        ms = MathTex(r"M_s\,(^\circ\text{C}) = 539 - 423\,\text{C} - 30.4\,\text{Mn} - 17.7\,\text{Ni} - 12.1\,\text{Cr} - 7.5\,\text{Mo}", font_size=46, color=MSC).move_to(UP * 0.9)
        fitw(ms, 12.6)
        msn = VGroup(T("Ms = martensite start temperature during a quench", 26, WHITE, BOLD), T("composition in wt%", 24, GREY_A, BOLD),
                     T("every element lowers Ms; carbon most of all", 28, GOLD, HEAVY)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.9)
        with self.say("ms") as t:
            self.clear()
            self.set_chapter(2, "Tool 2: martensite start")
            self.play(FadeIn(msn[0]), run_time=0.6)
            self.at(t, 0.12)
            self.play(Write(ms), run_time=2.5)
            self.at(t, 0.7)
            self.play(FadeIn(msn[1]), run_time=0.4)
            self.at(t, 0.82)
            self.play(FadeIn(msn[2]), Indicate(ms[0][9:16], color=GOLD), run_time=0.8)

        mc = self.method_card(["units: kelvin, hours, wt%", "compute P or Ms", "equivalent treatment: set P1 = P2, solve",
                               "sanity check"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.4, 0.55, 0.82)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- examples ------------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Tempering parameter for 2 h at 600 °C", "given:  T = 600 °C,  t = 2 h,  C = 20")
        l1 = self.math_lines([r"T = 600 + 273 = 873\ \text{K}",
                              r"\log_{10} 2 = 0.301",
                              r"P = 873 \times (20 + 0.301) = 873 \times 20.301",
                              r"P \approx 17\,720"], x0=-4.6, top=1.25, size=46, w=9.5, buff=0.45)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.3, 0.5, 0.8], run=1.0)

        h2 = self.head("EXAMPLE 2", "Equivalent tempering: 1 h at 550 °C → ? at 500 °C, ? at 600 °C", "given:  1 h at 550 °C gives the target hardness")
        l2a = self.math_lines([r"P = 823 \times (20 + \log 1) = 16\,460"], x0=-6.0, top=1.25, size=42, w=7.0)
        l2a[0].set_color(TC)
        l2b = self.math_lines([r"500\,^\circ\text{C}:\ 20 + \log t = \frac{16\,460}{773} = 21.29",
                               r"\log t = 1.29 \ \Rightarrow\ t \approx 19.7\ \text{h}"], x0=-6.0, top=0.35, size=40, w=6.0, buff=0.35)
        l2c = self.math_lines([r"600\,^\circ\text{C}:\ 20 + \log t = \frac{16\,460}{873} = 18.85",
                               r"\log t = -1.15 \ \Rightarrow\ t \approx 0.072\ \text{h} \approx 4\ \text{min}"], x0=0.4, top=0.35, size=40, w=6.0, buff=0.35)
        l2b[1].set_color(GOLD)
        l2c[1].set_color(GOLD)
        note = T("50 °C cooler → 20× longer", 26, GOLD, HEAVY).move_to(LEFT * 3.0 + DOWN * 2.2)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2a, [0.1], run=1.2)
        with self.say("e2c") as t:
            self.run_lines(t, l2b, [0.02, 0.45], run=1.1)
            self.at(t, 0.82)
            self.play(FadeIn(note), run_time=0.5)
        with self.say("e2d") as t:
            self.run_lines(t, l2c, [0.02, 0.5], run=1.1)

        h3 = self.head("EXAMPLE 3", "4 hours available: which temperature matches 1 h at 550 °C?", "given:  P = 16 460,  t = 4 h")
        l3 = self.math_lines([r"T\,(20 + \log 4) = 16\,460",
                              r"\log 4 = 0.602",
                              r"T = \frac{16\,460}{20.602} \approx 799\ \text{K}",
                              r"T \approx 526\,^\circ\text{C}"], x0=-4.0, top=1.25, size=46, w=8.0, buff=0.42)
        l3[3].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.3, 0.5, 0.85], run=1.0)

        h4 = self.head("EXAMPLE 4", "Martensite start: 1040, 4340 and 1095", "given:  nominal compositions (wt%)")
        tb = self.table(["steel", "C", "Mn", "Ni", "Cr", "Mo", "Ms (°C)"],
                        [["1040", "0.40", "0.75", "–", "–", "–", "≈ 347"], ["4340", "0.40", "0.70", "1.8", "0.8", "0.25", "≈ 305"],
                         ["1095", "0.95", "0.40", "–", "–", "–", "≈ 125"]], [1.7, 1.3, 1.3, 1.3, 1.3, 1.3, 2.2], size=28).move_to(UP * 0.45)
        calc = MathTex(r"1040:\ 539 - 423(0.40) - 30.4(0.75) = 539 - 169.2 - 22.8 \approx 347\,^\circ\text{C}", font_size=36).move_to(DOWN * 1.35)
        fitw(calc, 12.4)
        low = T("low Ms → late, stressful transformation; some austenite may remain", 24, GOLD, HEAVY).move_to(DOWN * 2.3)
        fitw(low, 12.4)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
            self.play(FadeIn(tb[0]), Create(tb[1]), run_time=0.6)
        with self.say("e4b") as t:
            self.play(FadeIn(tb[2][:6]), run_time=0.5)
            self.play(Write(calc), run_time=1.6)
            self.play(FadeIn(tb[2][6]), run_time=0.4)
            self.at(t, 0.55)
            self.play(FadeIn(tb[3]), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(tb[4]), run_time=0.6)
        with self.say("e4c") as t:
            self.play(FadeIn(low), Indicate(tb[4][6], color=GOLD), run_time=1.0)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  Hollomon–Jaffe: T in KELVIN", 30, WHITE, BOLD),
                    T("2.  t in hours when C ≈ 20", 30, WHITE, BOLD),
                    T("3.  log base 10, not ln", 30, WHITE, BOLD),
                    T("4.  Andrews: °C, wt%, empirical (about ± 25 °C)", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.25, 0.42, 0.6)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A part was tempered 1 h at 600 °C.\nHow long at 550 °C gives the same tempering parameter?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"P = 873 \times 20 = 17\,460",
                              r"\log t = \frac{17\,460}{823} - 20 = 1.215",
                              r"t \approx 16.4\ \text{h}"], x0=-3.2, top=1.1, size=48, w=8.0, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.4, 0.8], run=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"P = T_{\mathrm{K}}\,(20 + \log_{10} t_{\mathrm{h}})", font_size=56, color=TC),
                    T("equal P → equal tempering;  temperature dominates", 28, WHITE, HEAVY),
                    MathTex(r"M_s = 539 - 423\,\text{C} - 30.4\,\text{Mn} - 17.7\,\text{Ni} - 12.1\,\text{Cr} - 7.5\,\text{Mo}", font_size=42, color=MSC),
                    T("more carbon or alloy → lower Ms", 28, WHITE, HEAVY)).arrange(DOWN, buff=0.45).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.2)
            self.at(t, 0.3)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.55)
            self.play(Write(sm[2]), run_time=1.6)
            self.at(t, 0.88)
            self.play(FadeIn(sm[3]), run_time=0.5)

        nxt = VGroup(T("NEXT LECTURE", 26, GREY_B, BOLD), chip("LECTURE 10", GOLD, 28), T("Phase Transformations", 64, WHITE, HEAVY),
                     T("nucleation, growth, TTT diagrams", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

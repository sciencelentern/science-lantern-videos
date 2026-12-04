"""Metallurgy Lecture 09, Workshop 9A: heat-treatment temperatures from the Fe-C diagram, step by step (16:9, narrated).

    cd manim/lectures
    manim L09a_ht_temperatures.py L09aHTTemperatures

Straight-line schematic diagram through Callister's key points (phase_diag.FeC):
  A3(C)  = 912 - 243.4 C        (912 C at 0 %C to 727 C at 0.76 %C)
  Acm(C) = 727 + 304.3 (C - 0.76) (727 C at 0.76 %C to 1147 C at 2.14 %C)
Rules of thumb (Callister ch. 11): full anneal A3 + 50 (hypo) or A1 + 50 (hyper);
  normalize A3 + 55 (hypo) or Acm + 55 (hyper); harden (austenitize) A3 + 50 (hypo) or A1 + 50 (hyper); spheroidize just below A1.
  Ex1  0.40 %C: A3 = 815 -> full anneal ~865 C, normalize ~870 C
  Ex2  1.0 %C: Acm = 800 -> full anneal ~777 C (A1 + 50), normalize ~855 C
  Ex3  fully austenitic at 850 C: 0.25 to 1.16 %C
  Ex4  AISI 1020 normalize: A3 = 863 -> ~918 C; AISI 1095 spheroidize: ~700 C for 15-25 h
  Try  0.60 %C: A3 = 766 -> full anneal ~816 C, normalize ~821 C
"""
from met_workshop import *
from phase_diag import FeC, G_COL

A3C, ACMC = "#5DADE2", "#58D68D"
A3 = lambda C: 912 - 243.4 * C
ACM = lambda C: 727 + 304.3 * (C - 0.76)

N = {
    "intro": "In lecture nine, we met annealing, normalizing, hardening and spheroidizing. Each recipe starts with a "
             "temperature, read from the iron-carbon diagram. In this workshop, we find those temperatures step by step.",
    "map": "This is workshop nine A, the first of two workshops for lecture nine.",
    "tools": "The toolbox. Three lines. A one, flat at seven twenty-seven degrees. A three, falling from nine-twelve at "
             "zero carbon to seven twenty-seven at zero point seven six. On our straight-line diagram, A three equals nine "
             "twelve minus two hundred forty-three point four times C. And A c m, rising from seven twenty-seven at zero "
             "point seven six to eleven forty-seven at two point one four: A c m equals seven twenty-seven plus three "
             "hundred four point three times C minus zero point seven six.",
    "rules": "Now the rules of thumb. For a hypoeutectoid steel: full anneal and hardening about fifty degrees above A "
             "three, normalizing about fifty-five above A three. For a hypereutectoid steel: full anneal and hardening "
             "about fifty above A one, but normalizing fifty-five above A c m. Spheroidizing: just below A one.",
    "why": "Why the difference for hypereutectoid steels? Annealing or hardening above A one keeps some cementite "
           "particles, which is fine, and avoids coarse austenite grains. Normalizing goes above A c m to dissolve the "
           "brittle cementite network completely.",
    "method": "The method. Step one: hypo or hyper? Step two: compute the right critical temperature. Step three: add the "
              "margin from the rule of thumb. Step four: round sensibly. Furnaces aren't set to the degree.",
    "e1a": "Example one. Find the full annealing and normalizing temperatures for a zero point four percent carbon steel.",
    "e1b": "Zero point four is below zero point seven six: hypoeutectoid, so we need A three. A three equals nine twelve "
           "minus two forty-three point four times zero point four: about eight fifteen degrees. Full anneal: plus fifty, "
           "about eight sixty-five. Normalize: plus fifty-five, about eight seventy.",
    "e2a": "Example two. The same two treatments for a one percent carbon steel.",
    "e2b": "One percent is hypereutectoid. Full anneal uses A one: seven twenty-seven plus fifty, about seven seventy-seven "
           "degrees. Normalizing uses A c m: seven twenty-seven plus three oh four point three times zero point two four: "
           "eight hundred degrees. Plus fifty-five: about eight fifty-five.",
    "e3a": "Example three goes backwards. A furnace is fixed at eight hundred fifty degrees. Which plain carbon steels are "
           "fully austenitic there?",
    "e3b": "Draw a horizontal line at eight fifty. It crosses A three where nine twelve minus two forty-three point four C "
           "equals eight fifty: C equals zero point two five. It crosses A c m where seven twenty-seven plus three oh four "
           "point three times C minus zero point seven six equals eight fifty: C equals one point one six. So steels "
           "from zero point two five to one point one six percent carbon are fully austenite.",
    "e4a": "Example four uses steel names. Normalize an AISI ten-twenty, and spheroidize a ten ninety-five.",
    "e4b": "Ten-twenty is zero point two percent carbon: A three equals about eight sixty-three degrees. Normalize at about "
           "nine twenty. Ten ninety-five is zero point nine five percent: spheroidize just below A one, around seven "
           "hundred degrees, for fifteen to twenty-five hours.",
    "traps": "Exam traps. One: hypereutectoid steels anneal above A one, but normalize above A c m. Two: our lines are "
             "straight approximations; a real diagram gives values within about twenty degrees. Three: alloying elements "
             "shift these lines, so for alloy steels use the supplier's data. Four: spheroidizing is below A one, not above.",
    "try_q": "Your turn. Find the full annealing and normalizing temperatures for a zero point six percent carbon steel. "
             "Pause the video.",
    "try_a": "Hypoeutectoid. A three equals nine twelve minus two forty-three point four times zero point six: about seven "
             "sixty-six degrees. Full anneal: about eight fifteen. Normalize: about eight twenty.",
    "summary": "Let's summarise. A three equals nine twelve minus two forty-three point four C. A c m equals seven twenty-seven "
               "plus three oh four point three times C minus zero point seven six. Hypo: anneal and harden at A three "
               "plus fifty, normalize at A three plus fifty-five. Hyper: anneal and harden at A one plus fifty, normalize "
               "at A c m plus fifty-five.",
    "next": "In workshop nine B, we calculate tempering: how time and temperature trade off, and where martensite starts "
            "to form. This is The Science Lantern.",
}
CAPS = {
    "tools": "A3 = 912 − 243.4 C.   Acm = 727 + 304.3 (C − 0.76).   A1 = 727 °C.  (straight-line diagram)",
    "rules": "Hypo: anneal / harden A3 + 50, normalize A3 + 55.  Hyper: anneal / harden A1 + 50, normalize Acm + 55.",
    "e1b": "0.40 %C: A3 = 912 − 243.4 × 0.40 ≈ 815 °C → full anneal ≈ 865 °C, normalize ≈ 870 °C.",
    "e2b": "1.0 %C: anneal A1 + 50 ≈ 777 °C.  Acm = 727 + 304.3 × 0.24 ≈ 800 °C → normalize ≈ 855 °C.",
    "e3b": "850 °C: A3 gives C = 62/243.4 = 0.25;  Acm gives C = 0.76 + 123/304.3 = 1.16.",
    "e4b": "1020: A3 ≈ 863 °C → normalize ≈ 920 °C.   1095: spheroidize ≈ 700 °C, 15–25 h.",
    "try_q": "0.60 %C steel: full anneal? normalize?",
    "try_a": "A3 = 912 − 243.4 × 0.60 ≈ 766 °C → anneal ≈ 815 °C, normalize ≈ 820 °C.",
}

X0, W = -6.2, 12.4


class L09aHTTemperatures(Workshop):
    NUM, LETTER = 9, "A"
    TITLE, SUBTITLE = "Heat-Treatment Temperatures", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 11",
               "ASM Handbook Vol. 4, Heat Treating, ASM International (1991)",
               "Fe-C lines drawn straight through Callister's key points (approximation)"]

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

    def diag(self):
        d = FeC(c=LEFT * 3.85 + DOWN * 0.35, w=4.8, h=3.3, full=False, size=18)
        d.a3 = Line(d.p(0, 912), d.p(0.76, 727), stroke_color=A3C, stroke_width=6)
        d.acm = Line(d.p(0.76, 727), d.p(1.985, 1100), stroke_color=ACMC, stroke_width=6)
        d.add(d.a3, d.acm)
        return d

    def mark(self, d, C, Tc, col):
        v = DashedLine(d.p(C, 500), d.p(C, Tc), stroke_color=WHITE, stroke_width=3)
        h = DashedLine(d.p(0, Tc), d.p(C, Tc), stroke_color=col, stroke_width=3)
        dt = Dot(d.p(C, Tc), color=col, radius=0.08)
        return VGroup(v, h, dt)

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

        # ---- toolbox ---------------------------------------------------------------------------------------------------------
        zd = FeC(c=LEFT * 3.0 + DOWN * 0.1, w=5.6, h=3.9, full=False, size=20)
        a1 = Line(zd.p(0.022, 727), zd.p(2.2, 727), stroke_color=GOLD, stroke_width=7)
        a3 = Line(zd.p(0, 912), zd.p(0.76, 727), stroke_color=A3C, stroke_width=7)
        acm = Line(zd.p(0.76, 727), zd.p(1.985, 1100), stroke_color=ACMC, stroke_width=7)
        eqs = VGroup(MathTex(r"A_1 = 727\,^\circ\text{C}", font_size=44, color=GOLD),
                     MathTex(r"A_3 = 912 - 243.4\,C", font_size=44, color=A3C),
                     MathTex(r"A_{cm} = 727 + 304.3\,(C - 0.76)", font_size=44, color=ACMC),
                     T("C in wt%;  straight-line diagram", 20, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            self.play(FadeIn(zd), run_time=0.8)
            self.at(t, 0.08)
            self.play(Create(a1), Write(eqs[0]), run_time=0.9)
            self.at(t, 0.22)
            self.play(Create(a3), run_time=0.7)
            self.at(t, 0.38)
            self.play(Write(eqs[1]), run_time=1.0)
            self.at(t, 0.6)
            self.play(Create(acm), run_time=0.7)
            self.at(t, 0.78)
            self.play(Write(eqs[2]), FadeIn(eqs[3]), run_time=1.1)

        rl = self.table(["treatment", "hypo (C below 0.76)", "hyper (C above 0.76)"],
                        [["full anneal", "A3 + 50", "A1 + 50"], ["harden (austenitize)", "A3 + 50", "A1 + 50"],
                         ["normalize", "A3 + 55", "Acm + 55"], ["spheroidize", "just below A1", "just below A1"]], [4.0, 4.0, 4.2], size=26).move_to(UP * 0.35)
        why = T("hyper: normalize above Acm to dissolve the Fe3C network", 24, GOLD, HEAVY).move_to(DOWN * 2.2)
        with self.say("rules") as t:
            self.clear()
            self.set_chapter(2, "Rules of thumb")
            self.play(FadeIn(rl[0]), Create(rl[1]), run_time=0.6)
            for k, f in enumerate((0.1, 0.3, 0.5, 0.85)):
                self.at(t, f)
                self.play(FadeIn(rl[2 + k], shift=RIGHT * 0.2), run_time=0.6)
        with self.say("why") as t:
            self.play(Indicate(rl[4][2], color=GOLD), run_time=1.0)
            self.at(t, 0.55)
            self.play(FadeIn(why), run_time=0.6)

        mc = self.method_card(["hypo or hyper?", "compute A3, A1 or Acm", "add the margin (+50 / +55)", "round sensibly"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.25, 0.5, 0.72)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "0.40 % C steel: full anneal and normalize", "given:  C = 0.40 wt%  →  hypoeutectoid")
        d1 = self.diag()
        m1 = self.mark(d1, 0.40, A3(0.40), A3C)
        l1 = self.math_lines([r"A_3 = 912 - 243.4 \times 0.40 \approx 815\,^\circ\text{C}",
                              r"\text{full anneal} \approx 815 + 50 = 865\,^\circ\text{C}",
                              r"\text{normalize} \approx 815 + 55 = 870\,^\circ\text{C}"], x0=-0.7, top=1.3, size=40, w=6.9, buff=0.45)
        l1[1].set_color(GOLD)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(d1), run_time=0.8)
        with self.say("e1b") as t:
            self.at(t, 0.15)
            self.play(Create(m1), run_time=1.0)
            self.run_lines(t, l1, [0.3, 0.62, 0.85], run=1.0)

        h2 = self.head("EXAMPLE 2", "1.0 % C steel: full anneal and normalize", "given:  C = 1.0 wt%  →  hypereutectoid")
        d2 = self.diag()
        m2 = self.mark(d2, 1.0, ACM(1.0), ACMC)
        l2 = self.math_lines([r"\text{full anneal} \approx A_1 + 50 = 777\,^\circ\text{C}",
                              r"A_{cm} = 727 + 304.3 \times 0.24 \approx 800\,^\circ\text{C}",
                              r"\text{normalize} \approx 800 + 55 = 855\,^\circ\text{C}"], x0=-0.7, top=1.3, size=40, w=6.9, buff=0.45)
        l2[0].set_color(GOLD)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), FadeIn(d2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2[:1], [0.05], run=1.0)
            self.at(t, 0.4)
            self.play(Create(m2), run_time=0.9)
            self.run_lines(t, l2[1:], [0.5, 0.85], run=1.0)

        h3 = self.head("EXAMPLE 3", "Backwards: which steels are fully austenite at 850 °C?", "given:  T = 850 °C")
        d3 = self.diag()
        hl = Line(d3.p(0, 850), d3.p(2.2, 850), stroke_color=RED_M, stroke_width=5)
        pL = Dot(d3.p(0.255, 850), color=A3C, radius=0.09)
        pR = Dot(d3.p(1.164, 850), color=ACMC, radius=0.09)
        rng = Line(d3.p(0.255, 850), d3.p(1.164, 850), stroke_color=G_COL, stroke_width=10)
        l3 = self.math_lines([r"912 - 243.4\,C = 850 \ \Rightarrow\ C = 0.25",
                              r"727 + 304.3\,(C - 0.76) = 850 \ \Rightarrow\ C = 1.16",
                              r"\text{fully } \gamma \text{ for } 0.25 \text{ to } 1.16\ \text{wt\% C}"], x0=-0.7, top=1.3, size=38, w=6.9, buff=0.45)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), FadeIn(d3), run_time=0.8)
        with self.say("e3b") as t:
            self.play(Create(hl), run_time=0.7)
            self.at(t, 0.1)
            self.play(FadeIn(pL, scale=1.5), Write(l3[0]), run_time=1.1)
            self.at(t, 0.42)
            self.play(FadeIn(pR, scale=1.5), Write(l3[1]), run_time=1.1)
            self.at(t, 0.8)
            self.play(Create(rng), Write(l3[2]), run_time=1.0)

        h4 = self.head("EXAMPLE 4", "Normalize AISI 1020;  spheroidize AISI 1095", "given:  1020 → 0.20 % C;   1095 → 0.95 % C")
        l4 = self.math_lines([r"1020:\ A_3 = 912 - 243.4 \times 0.20 \approx 863\,^\circ\text{C}",
                              r"\text{normalize} \approx 863 + 55 \approx 920\,^\circ\text{C}",
                              r"1095:\ \text{spheroidize just below } A_1",
                              r"\approx 700\,^\circ\text{C for 15–25 h}"], x0=-4.6, top=1.25, size=44, w=9.5, buff=0.45)
        l4[1].set_color(GOLD)
        l4[3].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.3, 0.55, 0.75], run=1.0)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  hyper: anneal above A1, but normalize above Acm", 30, WHITE, BOLD),
                    T("2.  straight lines: real values within about 20 °C", 30, WHITE, BOLD),
                    T("3.  alloying elements shift the lines", 30, WHITE, BOLD),
                    T("4.  spheroidize BELOW A1, not above", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.32, 0.6, 0.8)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Find the full annealing and normalizing temperatures\nfor a 0.60 wt% C steel.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"A_3 = 912 - 243.4 \times 0.60 \approx 766\,^\circ\text{C}",
                              r"\text{full anneal} \approx 815\,^\circ\text{C}",
                              r"\text{normalize} \approx 820\,^\circ\text{C}"], x0=-3.6, top=1.1, size=46, w=8.5, buff=0.45)
        la[1].set_color(GOLD)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.05, 0.6, 0.82], run=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"A_3 = 912 - 243.4\,C \qquad A_{cm} = 727 + 304.3\,(C - 0.76)", font_size=48, color=GOLD),
                    T("hypo: anneal / harden A3 + 50;  normalize A3 + 55", 30, A3C, HEAVY),
                    T("hyper: anneal / harden A1 + 50;  normalize Acm + 55", 30, ACMC, HEAVY),
                    T("spheroidize: just below A1", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.5).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.3)
            for k, f in enumerate((0.45, 0.72, 0.9)):
                self.at(t, f)
                self.play(FadeIn(sm[1 + k]), run_time=0.5)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 9B", "#5DADE2", 28), T("Tempering & Ms calculations", 56, WHITE, HEAVY),
                     T("Hollomon–Jaffe and Andrews' formula", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

"""Metallurgy Lecture 07, Workshop 7B: eutectic calculations (Pb-Sn), step by step (16:9, narrated).

    cd manim/lectures
    manim L07b_eutectic.py L07bEutectic

Numbers (Callister ch. 9 values; checked with Python):
  Ex1  20 wt% Sn at 150 C: C_alpha = 11, C_beta = 98 -> W_alpha = 78/87 = 0.90, W_beta = 0.10
  Ex2  50 wt% Sn just below 183 C: primary alpha = (61.9-50)/(61.9-18.3) = 0.27, eutectic = 0.73;
       total alpha = (97.8-50)/(97.8-18.3) = 0.60, beta = 0.40; eutectic alpha = 0.60 - 0.27 = 0.33
  Ex3  80 wt% Sn just below 183 C: primary beta = (80-61.9)/(97.8-61.9) = 0.50, eutectic = 0.50
  Ex4  backwards: 25 % primary alpha -> C0 = 61.9 - 0.25 x 43.6 = 51.0 wt% Sn
  Try  30 wt% Sn just below 183 C: primary alpha = 31.9/43.6 = 0.73, eutectic = 0.27
"""
from met_workshop import *
from phase_diag import PbSn, L_COL, A_COL, B_COL
from L07_phase_diagrams import micro_circle

N = {
    "intro": "In lecture seven, we met the lead-tin eutectic diagram. Exam questions on it come in two flavours: the "
             "amounts of the phases, alpha and beta, and the amounts of the microconstituents, primary phase and eutectic. "
             "In this workshop, we'll do both, step by step, and learn not to mix them up.",
    "map": "This is workshop seven B, the second workshop for lecture seven.",
    "tools": "The toolbox: five numbers to know by heart. The eutectic is at one hundred and eighty-three degrees and sixty-"
             "one point nine percent tin. At that temperature, alpha holds at most eighteen point three percent tin, and "
             "beta at least ninety-seven point eight. The eutectic line runs from eighteen point three to ninety-seven point "
             "eight.",
    "two": "Now the key idea. Phases are alpha and beta: what the crystals are. Microconstituents are what you see in the "
           "microscope: primary alpha grains, and eutectic regions, which themselves contain alpha and beta plates. For "
           "phases, the tie line runs from alpha to beta. For microconstituents, just below one eighty-three, the lever runs "
           "from alpha to the eutectic point.",
    "method": "The method. Step one: locate the point, name the phases. Step two: choose the right lever: alpha to beta for "
              "phases, or alpha to sixty-one point nine for primary alpha and eutectic. Step three: opposite arm over the "
              "whole. Step four: check the sum is one.",
    "e1a": "Example one: phases. An alloy with twenty percent tin, at one hundred and fifty degrees. What are the phases, "
           "and how much of each?",
    "e1b": "Twenty percent tin at one fifty is to the right of the alpha solvus, so we have alpha plus beta. The tie line "
           "runs from eleven percent tin to ninety-eight. W alpha equals ninety-eight minus twenty, over ninety-eight minus "
           "eleven: seventy-eight over eighty-seven, zero point nine zero. W beta: zero point one zero.",
    "e2a": "Example two: microconstituents. An alloy with fifty percent tin is cooled to just below one hundred and "
           "eighty-three degrees. How much primary alpha, and how much eutectic?",
    "e2b": "Above one eighty-three, primary alpha grows in the liquid. At one eighty-three, the remaining liquid has the "
           "eutectic composition, and all of it becomes eutectic. So use the lever from eighteen point three to sixty-one "
           "point nine. Primary alpha equals sixty-one point nine minus fifty, over forty-three point six: zero point two "
           "seven. Eutectic: zero point seven three.",
    "e2c": "And the phases, in the same alloy? Now the lever runs from eighteen point three to ninety-seven point eight. "
           "Total alpha equals ninety-seven point eight minus fifty, over seventy-nine point five: zero point six zero. Of "
           "that, zero point two seven is primary, so the eutectic contains zero point three three of alpha. Different "
           "questions, different levers.",
    "e3a": "Example three: the other side. Eighty percent tin, just below one eighty-three. This is hypereutectic: the "
           "primary phase is beta.",
    "e3b": "The lever now runs from sixty-one point nine to ninety-seven point eight. Primary beta equals eighty minus "
           "sixty-one point nine, over thirty-five point nine: zero point five zero. Eutectic: zero point five zero.",
    "e4a": "Example four goes backwards. Which composition, below sixty-one point nine percent tin, gives exactly twenty-"
           "five percent primary alpha?",
    "e4b": "Write the lever with C zero unknown: zero point two five equals sixty-one point nine minus C zero, over forty-"
           "three point six. So C zero equals sixty-one point nine minus zero point two five times forty-three point six: "
           "fifty-one weight percent tin.",
    "traps": "Exam traps. One: phases or microconstituents? Read the question twice. Two: microconstituents use the lever "
             "to the eutectic point, sixty-one point nine, and only just below one eighty-three. Three: left of the eutectic, "
             "primary alpha; right of it, primary beta. Four: the eutectic itself is not a phase: it's a mixture of alpha "
             "and beta.",
    "try_q": "Your turn. An alloy with thirty percent tin is cooled to just below one hundred and eighty-three degrees. Find "
             "the fractions of primary alpha and eutectic. Pause the video.",
    "try_a": "Primary alpha equals sixty-one point nine minus thirty, over forty-three point six: thirty-one point nine over "
             "forty-three point six, zero point seven three. Eutectic: zero point two seven. A mostly primary alpha "
             "structure, with some eutectic between the grains.",
    "summary": "Let's summarise. Remember the five numbers: one eighty-three degrees, eighteen point three, sixty-one point "
               "nine, ninety-seven point eight. Phases: lever from alpha to beta. Microconstituents, just below the "
               "eutectic: lever to sixty-one point nine. Left of the eutectic: primary alpha. Right: primary beta.",
    "next": "That completes lecture seven. Next, lecture eight: the iron-carbon diagram, and steels, where a solid-state "
            "eutectoid gives us pearlite. This is The Science Lantern.",
}
CAPS = {
    "tools": "Pb–Sn: eutectic 183 °C, 61.9 wt% Sn.  α max 18.3 wt% Sn;  β min 97.8 wt% Sn.",
    "two": "Phases: α, β (lever α↔β).  Microconstituents: primary α + eutectic (lever 18.3 ↔ 61.9, just below 183 °C).",
    "e1b": "Wα = (98 − 20)/(98 − 11) = 0.90.   Wβ = 0.10.",
    "e2b": "Primary α = (61.9 − 50)/(61.9 − 18.3) = 0.27.   Eutectic = 0.73.",
    "e2c": "Total α = (97.8 − 50)/(97.8 − 18.3) = 0.60;  β = 0.40;  eutectic α = 0.60 − 0.27 = 0.33.",
    "e3b": "Primary β = (80 − 61.9)/(97.8 − 61.9) = 0.50.   Eutectic = 0.50.",
    "e4b": "0.25 = (61.9 − C0)/43.6 → C0 = 51.0 wt% Sn.",
    "try_q": "30 wt% Sn, just below 183 °C.  Primary α? Eutectic?",
    "try_a": "Primary α = (61.9 − 30)/43.6 = 0.73.   Eutectic = 0.27.",
}

X0, W = -6.2, 12.4


class L07bEutectic(Workshop):
    NUM, LETTER = 7, "B"
    TITLE, SUBTITLE = "Eutectic Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 9",
               "ASM Handbook Vol. 3, Alloy Phase Diagrams, ASM International (2016)",
               "Pb-Sn diagram drawn schematically through Callister's key points"]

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
        return PbSn(c=LEFT * 3.85 + DOWN * 0.35, w=4.8, h=3.3, size=20)

    def lever(self, d, T_, a, b, c0, col=RED_M):
        return VGroup(Line(d.p(a, T_), d.p(b, T_), stroke_color=col, stroke_width=5),
                      Dot(d.p(c0, T_), color=WHITE, radius=0.08))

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

        d0 = PbSn(c=LEFT * 2.6 + DOWN * 0.1, w=6.0, h=3.9)
        keys = VGroup(T("183 °C", 30, RED_M, HEAVY), T("61.9 % Sn  (eutectic)", 28, RED_M, BOLD),
                      T("18.3 % Sn  (α max)", 28, A_COL, BOLD), T("97.8 % Sn  (β min)", 28, B_COL, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 4.4 + UP * 0.3)
        e_pt = Dot(d0.p(61.9, 183), color=RED_M, radius=0.11)
        a_pt = Dot(d0.p(18.3, 183), color=A_COL, radius=0.1)
        b_pt = Dot(d0.p(97.8, 183), color=B_COL, radius=0.1)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Five numbers to know")
            self.play(FadeIn(d0), run_time=0.8)
            self.at(t, 0.15)
            self.play(FadeIn(keys[0]), FadeIn(keys[1]), FadeIn(e_pt, scale=2), run_time=0.7)
            self.at(t, 0.5)
            self.play(FadeIn(keys[2]), FadeIn(a_pt, scale=2), run_time=0.6)
            self.at(t, 0.7)
            self.play(FadeIn(keys[3]), FadeIn(b_pt, scale=2), run_time=0.6)

        # phases vs microconstituents
        mph = micro_circle(LEFT * 3.4 + DOWN * 0.3, 1.35, "hypo")
        cols = VGroup(
            VGroup(T("PHASES", 30, GOLD, HEAVY), T("α and β (the crystals)", 24, WHITE, BOLD), T("lever: α ↔ β", 26, A_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.25),
            VGroup(T("MICROCONSTITUENTS", 30, GOLD, HEAVY), T("primary α + eutectic", 24, WHITE, BOLD), T("lever: 18.3 ↔ 61.9 (just below 183 °C)", 24, RED_M, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.25),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(RIGHT * 2.6 + DOWN * 0.1)
        ml = VGroup(T("primary α", 22, A_COL, BOLD).next_to(mph, UP, buff=0.15).shift(LEFT * 0.6), T("eutectic", 22, GREY_A, BOLD).next_to(mph, UP, buff=0.15).shift(RIGHT * 0.7))
        with self.say("two") as t:
            self.clear()
            self.set_chapter(2, "Phases vs microconstituents")
            self.play(FadeIn(mph), FadeIn(ml), run_time=0.8)
            self.play(FadeIn(cols[0][0]), FadeIn(cols[0][1]), run_time=0.6)
            self.at(t, 0.15)
            self.play(FadeIn(cols[1][0]), FadeIn(cols[1][1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(cols[0][2]), run_time=0.6)
            self.at(t, 0.72)
            self.play(FadeIn(cols[1][2]), run_time=0.6)

        mc = self.method_card(["locate the point → phases", "choose the lever: α↔β, or α↔61.9",
                               "opposite arm / whole lever", "check: sum = 1"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.28, 0.65, 0.82)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Phases: 20 wt% Sn at 150 °C", "given:  Pb–Sn diagram;  at 150 °C, Cα = 11 and Cβ = 98 wt% Sn")
        d1 = self.diag()
        lv1 = self.lever(d1, 150, 11, 98, 20)
        l1 = self.math_lines([r"\alpha + \beta",
                              r"W_\alpha = \frac{98 - 20}{98 - 11} = \frac{78}{87} = 0.90",
                              r"W_\beta = \frac{20 - 11}{87} = 0.10"], x0=-0.7, top=1.3, size=44, w=6.9, buff=0.45)
        l1[1].set_color(GOLD)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), FadeIn(d1), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(lv1[1], scale=1.5), run_time=0.5)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:1], [0.05], run=0.7)
            self.at(t, 0.2)
            self.play(Create(lv1[0]), run_time=0.8)
            self.run_lines(t, l1[1:], [0.45, 0.85], run=1.1)

        h2 = self.head("EXAMPLE 2", "Microconstituents: 50 wt% Sn, just below 183 °C", "given:  eutectic 61.9 wt% Sn;  α max 18.3;  β min 97.8 wt% Sn")
        d2 = self.diag()
        lv2 = self.lever(d2, 180, 18.3, 61.9, 50)
        lv2b = Line(d2.p(18.3, 175), d2.p(97.8, 175), stroke_color=A_COL, stroke_width=5)
        l2 = self.math_lines([r"\text{primary } \alpha = \frac{61.9 - 50}{61.9 - 18.3} = \frac{11.9}{43.6} = 0.27",
                              r"\text{eutectic} = 1 - 0.27 = 0.73",
                              r"\text{total } \alpha = \frac{97.8 - 50}{97.8 - 18.3} = \frac{47.8}{79.5} = 0.60",
                              r"\text{eutectic } \alpha = 0.60 - 0.27 = 0.33"], x0=-0.7, top=1.45, size=38, w=6.9, buff=0.34)
        l2[0].set_color(GOLD)
        l2[1].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), FadeIn(d2), run_time=0.8)
        with self.say("e2b") as t:
            self.at(t, 0.35)
            self.play(Create(lv2[0]), FadeIn(lv2[1]), run_time=0.8)
            self.run_lines(t, l2[:2], [0.55, 0.88], run=1.1)
        with self.say("e2c") as t:
            self.play(Create(lv2b), run_time=0.7)
            self.run_lines(t, l2[2:], [0.15, 0.6], run=1.1)

        h3 = self.head("EXAMPLE 3", "Hypereutectic: 80 wt% Sn, just below 183 °C", "given:  eutectic 61.9 wt% Sn;  β min 97.8 wt% Sn")
        d3 = self.diag()
        lv3 = self.lever(d3, 180, 61.9, 97.8, 80, col=B_COL)
        l3 = self.math_lines([r"\text{primary } \beta = \frac{80 - 61.9}{97.8 - 61.9} = \frac{18.1}{35.9} = 0.50",
                              r"\text{eutectic} = 1 - 0.50 = 0.50"], x0=-0.7, top=1.3, size=40, w=6.9, buff=0.45)
        l3.set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), FadeIn(d3), run_time=0.8)
            self.at(t, 0.5)
            self.play(FadeIn(lv3[1], scale=1.5), run_time=0.5)
        with self.say("e3b") as t:
            self.play(Create(lv3[0]), run_time=0.8)
            self.run_lines(t, l3, [0.2, 0.75], run=1.1)

        h4 = self.head("EXAMPLE 4", "Backwards: 25 % primary α — which alloy?", "given:  C0 < 61.9 wt% Sn,  primary α = 0.25")
        l4 = self.math_lines([r"0.25 = \frac{61.9 - C_0}{61.9 - 18.3} = \frac{61.9 - C_0}{43.6}",
                              r"C_0 = 61.9 - 0.25 \times 43.6",
                              r"C_0 = 51.0\ \text{wt\% Sn}"], x0=X0 + 0.3, top=1.3, size=48, w=12.0, buff=0.5)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.5, 0.8], run=1.1)
            self.play(Circumscribe(l4[2], color=GOLD), run_time=0.8)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  phases or microconstituents? read twice", 30, WHITE, BOLD),
                    T("2.  microconstituents: lever to 61.9, just below 183 °C", 30, WHITE, BOLD),
                    T("3.  left of 61.9: primary α;  right: primary β", 30, WHITE, BOLD),
                    T("4.  'eutectic' is a mixture (α + β), not a phase", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.25, 0.55, 0.72)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A Pb–30 wt% Sn alloy is cooled to just below 183 °C.\nFind the fractions of primary α and eutectic.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\text{primary } \alpha = \frac{61.9 - 30}{61.9 - 18.3} = \frac{31.9}{43.6} = 0.73",
                              r"\text{eutectic} = 1 - 0.73 = 0.27"], x0=-4.2, top=1.0, size=48, w=9.6, buff=0.5)
        la.set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.55], run=1.2)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(T("183 °C  ·  18.3  ·  61.9  ·  97.8 wt% Sn", 36, GOLD, HEAVY),
                    T("phases: lever α ↔ β", 32, WHITE, BOLD),
                    T("microconstituents (just below 183 °C): lever to 61.9", 32, WHITE, BOLD),
                    T("left of 61.9: primary α   ·   right: primary β", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.5).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), run_time=0.6)
            for k, f in enumerate((0.3, 0.5, 0.75)):
                self.at(t, f)
                self.play(FadeIn(sm[1 + k]), run_time=0.6)

        nxt = VGroup(T("NEXT LECTURE", 26, GREY_B, BOLD), chip("LECTURE 08", GOLD, 28), T("Iron–Carbon & Steels", 60, WHITE, HEAVY),
                     T("the most important phase diagram", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

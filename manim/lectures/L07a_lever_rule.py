"""Metallurgy Lecture 07, Workshop 7A: tie lines and the lever rule (isomorphous Cu-Ni), step by step (16:9, narrated).

    cd manim/lectures
    manim L07a_lever_rule.py L07aLeverRule

Numbers (checked with Python on the schematic Cu-Ni diagram in phase_diag.py, through Callister's points):
  Ex1  35 wt% Ni, 1250 C: CL = 31.5, Ca = 42.5 -> WL = 0.68, Wa = 0.32               (Callister Ex. 9.2)
  Ex2  40 wt% Ni, 1250 C, 5 kg: WL = 2.5/11 = 0.23, Wa = 0.77 -> m_alpha = 3.86 kg
  Ex3  backwards: 50 % liquid at 1250 C -> C0 = (31.5 + 42.5)/2 = 37 wt% Ni
  Ex4  35 wt% Ni freezes between ~1265 C (liquidus) and ~1220 C (solidus) on this diagram
  Try  50 wt% Ni, 1300 C: CL ~ 43, Ca ~ 56 -> WL = 6/13 = 0.46, Wa = 0.54
"""
from met_workshop import *
from phase_diag import CuNi, cuni_tie, L_COL, A_COL

N = {
    "intro": "In lecture seven, we learned to read a phase diagram in three steps: the phases, their compositions, and "
             "their amounts. In this workshop, we practise those steps on the copper-nickel diagram, slowly, with the "
             "tie line and the lever rule, including the backwards questions examiners love.",
    "map": "This is workshop seven A, the first of two workshops for lecture seven.",
    "tools": "The toolbox. Draw a horizontal tie line through the alloy point, across the two-phase region. Its left end "
             "gives the liquid composition, C L. Its right end gives the alpha composition, C alpha. Then the lever rule: "
             "the fraction of liquid is C alpha minus C zero, over C alpha minus C L. The fraction of alpha is C zero minus "
             "C L, over the same total. They always add up to one.",
    "trick": "The trick to remember it: the lever is balanced at the alloy composition, and each phase gets the arm on the "
             "opposite side. The arm towards alpha measures the liquid, and the arm towards the liquid measures alpha. If "
             "the point is close to the alpha line, there's a lot of alpha.",
    "method": "The method. Step one: locate the point and name the phases. Step two: draw the tie line and read C L and "
              "C alpha on the composition axis. Step three: apply the lever rule. Step four: check that the fractions add "
              "up to one, and convert to mass if needed.",
    "e1a": "Example one, the classic. A copper-nickel alloy with thirty-five weight percent nickel, at twelve hundred and "
           "fifty degrees. Find the phases, their compositions and their amounts.",
    "e1b": "Step one: the point is between the liquidus and the solidus, so it's liquid plus alpha. Step two: the tie line "
           "at twelve fifty meets the liquidus at thirty-one point five percent nickel, and the solidus at forty-two point "
           "five.",
    "e1c": "Step three: W L equals forty-two point five minus thirty-five, over forty-two point five minus thirty-one point "
           "five: seven point five over eleven, zero point six eight. W alpha equals three point five over eleven: zero "
           "point three two. Step four: zero point six eight plus zero point three two is one. Good.",
    "e2a": "Example two adds mass. Five kilograms of an alloy with forty percent nickel are held at twelve hundred and "
           "fifty degrees. How many kilograms of alpha are there?",
    "e2b": "Same temperature, so the same tie line: thirty-one point five and forty-two point five. But now the point is "
           "closer to the alpha end. W alpha equals forty minus thirty-one point five, over eleven: zero point seven seven. "
           "The mass of alpha is zero point seven seven times five kilograms: about three point eight six kilograms. The "
           "rest, one point one four kilograms, is liquid.",
    "e3a": "Example three goes backwards. At twelve hundred and fifty degrees, which alloy composition gives exactly half "
           "liquid and half alpha?",
    "e3b": "Half and half means the two arms are equal: the alloy sits in the middle of the tie line. So C zero equals "
           "thirty-one point five plus forty-two point five, over two: thirty-seven weight percent nickel.",
    "e4a": "Example four. Over what temperature range does the thirty-five percent alloy solidify?",
    "e4b": "Go straight up the thirty-five percent line. It crosses the liquidus at about twelve sixty-five degrees: the "
           "first solid appears. It crosses the solidus at about twelve twenty: the last liquid disappears. So it "
           "freezes over a range of about forty-five degrees. Pure metals, at the edges, freeze at one temperature.",
    "traps": "Exam traps. One: the tie line is horizontal, at constant temperature, and only inside a two-phase region. "
             "Two: the arm opposite the phase. Swapping the arms is the most common mistake. Three: read compositions on "
             "the axis of the right element: here, weight percent nickel. Four: in a single-phase region, there's no "
             "lever: one phase, one hundred percent, with the alloy's own composition.",
    "try_q": "Your turn. A fifty percent nickel alloy at thirteen hundred degrees. From the diagram, the tie line ends are "
             "about forty-three and fifty-six percent nickel. Find the fractions of liquid and alpha. Pause the video.",
    "try_a": "W L equals fifty-six minus fifty, over fifty-six minus forty-three: six over thirteen, zero point four six. "
             "W alpha equals seven over thirteen: zero point five four. Check: they add up to one.",
    "summary": "Let's summarise. Phases from the region. Compositions from the ends of the tie line. Amounts from the lever "
               "rule: the opposite arm over the whole line. Check the sum is one. Backwards questions use the same "
               "picture: half and half means the middle of the tie line.",
    "next": "In workshop seven B, we'll do the same with the lead-tin eutectic diagram, and calculate microconstituents: "
            "primary phase and eutectic. This is The Science Lantern.",
}
CAPS = {
    "tools": "WL = (Cα − C0)/(Cα − CL).   Wα = (C0 − CL)/(Cα − CL).   WL + Wα = 1.",
    "e1b": "35 wt% Ni, 1250 °C → L + α.  CL = 31.5 wt% Ni,  Cα = 42.5 wt% Ni.",
    "e1c": "WL = 7.5/11 = 0.68.  Wα = 3.5/11 = 0.32.  Sum = 1 ✓ (Callister Ex. 9.2).",
    "e2b": "Wα = (40 − 31.5)/11 = 0.77.  mα = 0.77 × 5 kg ≈ 3.86 kg;  mL ≈ 1.14 kg.",
    "e3b": "WL = Wα = 0.5 → C0 = (31.5 + 42.5)/2 = 37 wt% Ni.",
    "e4b": "35 wt% Ni: liquidus ≈ 1265 °C, solidus ≈ 1220 °C → freezing range ≈ 45 °C.",
    "try_q": "50 wt% Ni at 1300 °C; tie line ≈ 43 and 56 wt% Ni.  WL? Wα?",
    "try_a": "WL = (56 − 50)/(56 − 43) = 0.46.  Wα = (50 − 43)/13 = 0.54.",
}

X0, W = -6.2, 12.4


class L07aLeverRule(Workshop):
    NUM, LETTER = 7, "A"
    TITLE, SUBTITLE = "Tie Lines & the Lever Rule", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 9",
               "ASM Handbook Vol. 3, Alloy Phase Diagrams, ASM International (2016)",
               "Cu-Ni diagram drawn schematically through Callister's key points"]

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
        return CuNi(c=LEFT * 3.85 + DOWN * 0.35, w=4.8, h=3.3, size=22)

    def tie(self, d, T_, cl, ca, c0):
        ln = Line(d.p(cl, T_), d.p(ca, T_), stroke_color=RED_M, stroke_width=5)
        pt = Dot(d.p(c0, T_), color=WHITE, radius=0.08)
        e1 = Dot(d.p(cl, T_), color=L_COL, radius=0.07)
        e2 = Dot(d.p(ca, T_), color=A_COL, radius=0.07)
        return VGroup(ln, e1, e2, pt)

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

        tb = VGroup(T("tie line: horizontal, across the 2-phase region", 30, WHITE, BOLD),
                    MathTex(r"W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L}", font_size=60, color=L_COL),
                    MathTex(r"W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L}", font_size=60, color=A_COL),
                    MathTex(r"W_L + W_\alpha = 1", font_size=50)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            self.play(FadeIn(tb[0]), run_time=0.6)
            self.at(t, 0.38)
            self.play(Write(tb[1]), run_time=1.1)
            self.at(t, 0.62)
            self.play(Write(tb[2]), run_time=1.1)
            self.at(t, 0.88)
            self.play(Write(tb[3]), run_time=0.8)

        # the lever picture
        lc = UP * 0.4
        bar = Line(lc + LEFT * 4, lc + RIGHT * 4, stroke_color=RED_M, stroke_width=10)
        ful = Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(0.28).next_to(lc + LEFT * 1.0, DOWN, buff=0.02)
        lab = VGroup(T("CL", 30, L_COL, HEAVY).next_to(lc + LEFT * 4, UP, buff=0.2), T("C0", 30, WHITE, HEAVY).next_to(ful, DOWN, buff=0.15),
                     T("Cα", 30, A_COL, HEAVY).next_to(lc + RIGHT * 4, UP, buff=0.2))
        brR = BraceBetweenPoints(lc + LEFT * 1.0, lc + RIGHT * 4, UP, color=L_COL).shift(UP * 0.12)
        brL = BraceBetweenPoints(lc + LEFT * 4, lc + LEFT * 1.0, DOWN, color=A_COL).shift(DOWN * 0.12)
        brRt = T("this arm → amount of LIQUID", 24, L_COL, HEAVY).next_to(brR, UP, buff=0.1)
        brLt = T("this arm → amount of α", 24, A_COL, HEAVY).next_to(brL, DOWN, buff=0.12).shift(LEFT * 0.4)
        near = T("close to the α end → mostly α", 26, GOLD, HEAVY).move_to(DOWN * 2.2)
        with self.say("trick") as t:
            self.clear()
            self.set_chapter(2, "The lever: opposite arm")
            self.play(Create(bar), FadeIn(ful), FadeIn(lab), run_time=0.9)
            self.at(t, 0.3)
            self.play(GrowFromCenter(brR), FadeIn(brRt), run_time=0.7)
            self.at(t, 0.5)
            self.play(GrowFromCenter(brL), FadeIn(brLt), run_time=0.7)
            self.at(t, 0.75)
            self.play(FadeIn(near), run_time=0.6)

        mc = self.method_card(["locate the point → name the phases", "tie line → read CL and Cα",
                               "lever rule → WL, Wα", "check: sum = 1;  mass = W × total"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.28, 0.6, 0.75)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "35 wt% Ni at 1250 °C: phases, compositions, amounts", "given:  Cu–Ni diagram,  C0 = 35 wt% Ni,  T = 1250 °C")
        d1 = self.diag()
        t1 = self.tie(d1, 1250, 31.5, 42.5, 35)
        l1 = self.math_lines([r"\text{1. } L + \alpha",
                              r"\text{2. } C_L = 31.5, \quad C_\alpha = 42.5 \ \text{wt\% Ni}",
                              r"\text{3. } W_L = \frac{42.5 - 35}{42.5 - 31.5} = \frac{7.5}{11} = 0.68",
                              r"\phantom{\text{3. }} W_\alpha = \frac{35 - 31.5}{11} = \frac{3.5}{11} = 0.32",
                              r"\text{4. } 0.68 + 0.32 = 1 \ \checkmark"], x0=-0.7, top=1.45, size=40, w=6.9, buff=0.28)
        l1[2].set_color(GOLD)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(d1), run_time=0.8)
            self.play(FadeIn(t1[3], scale=1.5), run_time=0.5)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:1], [0.02], run=0.7)
            self.at(t, 0.4)
            self.play(Create(t1[0]), FadeIn(t1[1:3]), run_time=0.9)
            self.play(Write(l1[1]), run_time=1.0)
        with self.say("e1c") as t:
            self.run_lines(t, l1[2:], [0.02, 0.5, 0.82], run=1.1)

        h2 = self.head("EXAMPLE 2", "How many kilograms of α?", "given:  5 kg of Cu–40 wt% Ni at 1250 °C")
        d2 = self.diag()
        t2 = self.tie(d2, 1250, 31.5, 42.5, 40)
        l2 = self.math_lines([r"C_L = 31.5, \quad C_\alpha = 42.5 \quad (\text{same } T)",
                              r"W_\alpha = \frac{40 - 31.5}{42.5 - 31.5} = \frac{8.5}{11} = 0.77",
                              r"m_\alpha = 0.77 \times 5\ \text{kg} \approx 3.86\ \text{kg}",
                              r"m_L = 5 - 3.86 = 1.14\ \text{kg}"], x0=-0.7, top=1.45, size=40, w=6.9, buff=0.34)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(d2), FadeIn(t2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.3, 0.6, 0.85], run=1.0)

        h3 = self.head("EXAMPLE 3", "Backwards: which alloy is half liquid?", "given:  T = 1250 °C,  WL = Wα = 0.5")
        d3 = self.diag()
        t3 = self.tie(d3, 1250, 31.5, 42.5, 37)
        l3 = self.math_lines([r"W_L = W_\alpha \ \Rightarrow\ \text{equal arms}",
                              r"C_0 = \frac{C_L + C_\alpha}{2} = \frac{31.5 + 42.5}{2}",
                              r"C_0 = 37\ \text{wt\% Ni}"], x0=-0.7, top=1.3, size=44, w=6.9, buff=0.45)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), FadeIn(d3), run_time=0.8)
            self.play(Create(t3[0]), FadeIn(t3[1:3]), run_time=0.7)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.35, 0.75], run=1.0)
            self.play(FadeIn(t3[3], scale=1.6), run_time=0.5)

        h4 = self.head("EXAMPLE 4", "Freezing range of the 35 wt% Ni alloy", "given:  Cu–Ni diagram,  C0 = 35 wt% Ni")
        d4 = self.diag()
        vline = DashedLine(d4.p(35, 1000), d4.p(35, 1480), stroke_color=WHITE, stroke_width=3)
        pL = Dot(d4.p(35, 1265.6), color=L_COL, radius=0.09)
        pS = Dot(d4.p(35, 1221.7), color=A_COL, radius=0.09)
        l4 = self.math_lines([r"\text{liquidus at } 35\%: \ T \approx 1265\,^\circ\text{C} \ (\text{first solid})",
                              r"\text{solidus at } 35\%: \ T \approx 1220\,^\circ\text{C} \ (\text{last liquid})",
                              r"\text{freezing range} \approx 45\,^\circ\text{C}"], x0=-0.7, top=1.3, size=40, w=6.9, buff=0.45)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), FadeIn(d4), run_time=0.8)
        with self.say("e4b") as t:
            self.play(Create(vline), run_time=0.8)
            self.at(t, 0.1)
            self.play(FadeIn(pL, scale=1.5), Write(l4[0]), run_time=1.0)
            self.at(t, 0.35)
            self.play(FadeIn(pS, scale=1.5), Write(l4[1]), run_time=1.0)
            self.at(t, 0.65)
            self.play(Write(l4[2]), run_time=0.9)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  tie line: horizontal, inside a 2-phase region only", 30, WHITE, BOLD),
                    T("2.  OPPOSITE arm: don't swap them", 30, WHITE, BOLD),
                    T("3.  read the composition axis: wt% Ni here", 30, WHITE, BOLD),
                    T("4.  one-phase region: no lever, 100 %, C = C0", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.52, 0.72)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Cu–50 wt% Ni at 1300 °C. The tie line ends are about 43 and 56 wt% Ni.\nFind the fractions of liquid and α.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"W_L = \frac{56 - 50}{56 - 43} = \frac{6}{13} = 0.46",
                              r"W_\alpha = \frac{50 - 43}{13} = \frac{7}{13} = 0.54",
                              r"0.46 + 0.54 = 1 \ \checkmark"], x0=-3.2, top=1.1, size=48, w=8.0, buff=0.45)
        la[0].set_color(GOLD)
        la[1].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.45, 0.8], run=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(T("region → phases;   tie-line ends → compositions", 32, WHITE, HEAVY),
                    MathTex(r"W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L}, \qquad W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L}", font_size=54, color=GOLD),
                    T("half and half → middle of the tie line", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), run_time=0.6)
            self.at(t, 0.3)
            self.play(Write(sm[1]), run_time=1.4)
            self.at(t, 0.75)
            self.play(FadeIn(sm[2]), run_time=0.6)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 7B", "#5DADE2", 28), T("Eutectic calculations", 56, WHITE, HEAVY),
                     T("phases and microconstituents in Pb–Sn", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

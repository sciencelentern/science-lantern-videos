"""Metallurgy Lecture 08, Workshop 8A: the lever rule in steels (phases vs microconstituents), step by step (16:9, narrated).

    cd manim/lectures
    manim L08a_steel_lever.py L08aSteelLever

Numbers (Callister Fe-Fe3C key points; checked with Python), all just below 727 C:
  phases:            W_alpha = (6.70 - C0)/(6.70 - 0.022)
  hypoeutectoid:     W_p = (C0 - 0.022)/(0.76 - 0.022),  W_alpha' = 1 - W_p
  hypereutectoid:    W_p = (6.70 - C0)/(6.70 - 0.76),    W_Fe3C' = 1 - W_p
  Ex1  0.25 wt% C: W_p = 0.31, W_alpha' = 0.69
  Ex2  0.25 wt% C phases: W_alpha = 0.97, W_Fe3C = 0.03; eutectoid alpha = 0.97 - 0.69 = 0.28 (= 0.31 x 0.89)
  Ex3  1.2 wt% C: W_p = 0.93, W_Fe3C' = 0.07
  Ex4  2 kg of 0.60 wt% C: W_p = 0.78 -> 1.57 kg pearlite, 0.43 kg proeutectoid ferrite
  Try  0.35 wt% C: W_p = 0.44, W_alpha' = 0.56
"""
from met_workshop import *
from phase_diag import FeC, F_COL, C_COL, G_COL

PCOL = "#F5CBA7"   # pearlite label colour
CEMT = "#D2B4DE"

N = {
    "intro": "In lecture eight, we met the iron-carbon diagram, pearlite, and proeutectoid ferrite and cementite. In this "
             "workshop, we calculate how much of each there is, step by step. The key skill is choosing the right lever.",
    "map": "This is workshop eight A, the first of two workshops for lecture eight.",
    "tools": "The toolbox. Every steel calculation sits just below seven twenty-seven degrees, and uses three numbers: zero "
             "point zero two two, the most carbon ferrite can hold; zero point seven six, the eutectoid; and six point seven, "
             "cementite. Remember them: zero point zero two two, zero point seven six, six point seven.",
    "levers": "There are three levers. For phases, ferrite and cementite, the lever runs all the way from zero point zero two "
              "two to six point seven. For microconstituents in a hypoeutectoid steel, proeutectoid ferrite and pearlite, it "
              "runs from zero point zero two two to zero point seven six. For a hypereutectoid steel, pearlite and "
              "proeutectoid cementite, from zero point seven six to six point seven.",
    "method": "The method. Step one: is the question about phases, or microconstituents? Step two: if microconstituents, "
              "is C zero below or above zero point seven six? Step three: pick the lever and apply the opposite-arm rule. "
              "Step four: check that the fractions add up to one.",
    "e1a": "Example one. A steel with zero point two five percent carbon is slowly cooled to just below seven twenty-seven. "
           "Find the fractions of pearlite and proeutectoid ferrite.",
    "e1b": "Microconstituents, and zero point two five is below zero point seven six: hypoeutectoid. So the lever runs from "
           "zero point zero two two to zero point seven six.",
    "e1c": "The fraction of pearlite is the arm towards ferrite: zero point two five minus zero point zero two two, over zero "
           "point seven six minus zero point zero two two. That is zero point two two eight over zero point seven three "
           "eight: zero point three one. So proeutectoid ferrite is zero point six nine. Mostly ferrite: a soft, low-carbon "
           "steel.",
    "e2a": "Example two, same steel. Now the question asks for phases: total ferrite and total cementite.",
    "e2b": "Phases means the long lever, from zero point zero two two to six point seven. W alpha equals six point seven "
           "minus zero point two five, over six point seven minus zero point zero two two: zero point nine seven. So "
           "cementite is only zero point zero three.",
    "e2c": "A neat check. Total ferrite, zero point nine seven, minus proeutectoid ferrite, zero point six nine, leaves zero "
           "point two eight. That's the ferrite inside the pearlite. And indeed, pearlite is eighty-nine percent ferrite: "
           "zero point three one times zero point eight nine is about zero point two eight.",
    "e3a": "Example three. A tool steel with one point two percent carbon. Find pearlite and proeutectoid cementite.",
    "e3b": "One point two is above zero point seven six: hypereutectoid. The lever runs from zero point seven six to six "
           "point seven. Pearlite is the arm towards cementite: six point seven minus one point two, over six point seven "
           "minus zero point seven six. Five point five over five point nine four: zero point nine three. Proeutectoid "
           "cementite: zero point zero seven. Small, but as a network on the grain boundaries, it makes the steel brittle.",
    "e4a": "Example four adds mass. A two kilogram forging of zero point six percent carbon steel is slowly cooled. How "
           "many kilograms of pearlite does it contain?",
    "e4b": "Hypoeutectoid lever. W p equals zero point six minus zero point zero two two, over zero point seven three eight: "
           "zero point seven eight. Times two kilograms: about one point five seven kilograms of pearlite, and zero point "
           "four three kilograms of proeutectoid ferrite.",
    "traps": "Exam traps. One: phases are ferrite and cementite only. Pearlite is not a phase, it's a microconstituent: a "
             "mixture of two phases. Two: microconstituent levers apply just below seven twenty-seven degrees. Three: check "
             "which side of zero point seven six you are on before you choose the lever. Four: these numbers assume slow "
             "cooling, at equilibrium.",
    "try_q": "Your turn. A zero point three five percent carbon steel, slowly cooled. Find the fractions of pearlite and "
             "proeutectoid ferrite. Pause the video.",
    "try_a": "Hypoeutectoid. W p equals zero point three five minus zero point zero two two, over zero point seven three "
             "eight: zero point four four. Proeutectoid ferrite: zero point five six.",
    "summary": "Let's summarise. Three numbers: zero point zero two two, zero point seven six, six point seven. Phases use "
               "the long lever. Hypoeutectoid microconstituents use the left lever, hypereutectoid the right lever. Always "
               "the opposite arm, always a check that the sum is one.",
    "next": "In workshop eight B, we turn this around: from a micrograph, we estimate the carbon content, and we decode "
            "steel names like ten-forty. This is The Science Lantern.",
}
CAPS = {
    "tools": "Three numbers, just below 727 °C: 0.022 (α max) · 0.76 (eutectoid) · 6.70 (Fe3C) wt% C.",
    "levers": "Phases: 0.022 to 6.70.  Hypo: 0.022 to 0.76.  Hyper: 0.76 to 6.70.",
    "e1c": "Wp = (0.25 − 0.022)/(0.76 − 0.022) = 0.228/0.738 = 0.31;  proeutectoid α = 0.69.",
    "e2b": "Wα = (6.70 − 0.25)/(6.70 − 0.022) = 0.97;  WFe3C = 0.03.",
    "e2c": "Eutectoid α = 0.97 − 0.69 = 0.28 ≈ 0.31 × 0.89 ✓",
    "e3b": "Wp = (6.70 − 1.2)/(6.70 − 0.76) = 5.5/5.94 = 0.93;  proeutectoid Fe3C = 0.07.",
    "e4b": "Wp = (0.60 − 0.022)/0.738 = 0.78 → 0.78 × 2 kg ≈ 1.57 kg pearlite;  0.43 kg α.",
    "try_q": "0.35 wt% C steel, slowly cooled: Wp? proeutectoid α?",
    "try_a": "Wp = (0.35 − 0.022)/0.738 = 0.44;  proeutectoid α = 0.56.",
}

X0, W = -6.2, 12.4


class L08aSteelLever(Workshop):
    NUM, LETTER = 8, "A"
    TITLE, SUBTITLE = "The Lever Rule in Steels", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 9",
               "G. Krauss, Steels: Processing, Structure, and Performance, 2nd ed., ASM International (2015)",
               "Fe-C diagram drawn schematically through Callister's key points"]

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

    def lever(self, y, a, b, c0, la, lb, ca, cb, x_left=-5.6, x_right=-0.9):
        """Horizontal lever from a to b (wt% C) with the alloy point c0, drawn at height y, in screen units."""
        X = lambda v: np.array([x_left + (v - a) / (b - a) * (x_right - x_left), y, 0])
        bar = Line(X(a), X(b), stroke_color=RED_M, stroke_width=8)
        ful = Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(0.16).next_to(X(c0), DOWN, buff=0.02)
        e1 = T(la, 20, ca, HEAVY).next_to(X(a), DOWN, buff=0.22)
        e2 = T(lb, 20, cb, HEAVY).next_to(X(b), DOWN, buff=0.22)
        c = T(f"C0 = {c0:g}", 20, WHITE, HEAVY).next_to(ful, DOWN, buff=0.1)
        if abs(c.get_x() - e1.get_x()) < 1.2:
            c.next_to(X(c0), UP, buff=0.15)
        return VGroup(bar, ful, e1, e2, c)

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

        # ---- toolbox: three numbers ---------------------------------------------------------------------------------------------
        zd = FeC(c=LEFT * 2.6 + DOWN * 0.15, w=6.4, h=3.9, full=False, size=20)
        nums = VGroup(VGroup(T("0.022", 44, F_COL, HEAVY), T("max C in α", 22, WHITE, BOLD)).arrange(DOWN, buff=0.1),
                      VGroup(T("0.76", 44, GOLD, HEAVY), T("eutectoid", 22, WHITE, BOLD)).arrange(DOWN, buff=0.1),
                      VGroup(T("6.70", 44, CEMT, HEAVY), T("cementite Fe3C", 22, WHITE, BOLD)).arrange(DOWN, buff=0.1)).arrange(DOWN, buff=0.45).move_to(RIGHT * 4.6 + DOWN * 0.1)
        line727 = Line(zd.p(0, 727), zd.p(2.2, 727), stroke_color=RED_M, stroke_width=6)
        l727 = T("just below 727 °C", 22, RED_M, HEAVY).next_to(zd.p(1.6, 727), UP, buff=0.12)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            self.play(FadeIn(zd), run_time=0.8)
            self.at(t, 0.15)
            self.play(Create(line727), FadeIn(l727), run_time=0.7)
            for k, f in enumerate((0.3, 0.45, 0.6)):
                self.at(t, f)
                self.play(FadeIn(nums[k], shift=LEFT * 0.2), run_time=0.6)

        # ---- three levers ----------------------------------------------------------------------------------------------------
        def full_lever(y, a, b, la, lb, ca, cb, title, tcol):
            X = lambda v: np.array([-5.2 + v / 6.70 * 10.4, y, 0])
            bar = Line(X(a), X(b), stroke_color=tcol, stroke_width=9)
            ea = T(la, 20, ca, HEAVY).next_to(X(a), DOWN, buff=0.15)
            eb = T(lb, 20, cb, HEAVY).next_to(X(b), DOWN, buff=0.15)
            tt = T(title, 22, tcol, HEAVY).next_to(bar, UP, buff=0.12)
            if a < 0.1 and b < 1:
                tt.next_to(X(b), RIGHT, buff=0.25).shift(UP * 0.0)
            return VGroup(bar, ea, eb, tt)
        lv = VGroup(full_lever(1.4, 0.022, 6.70, "α 0.022", "Fe3C 6.70", F_COL, CEMT, "PHASES: α ↔ Fe3C", "#EC7063"),
                    full_lever(0.0, 0.022, 0.76, "α' 0.022", "pearlite 0.76", F_COL, PCOL, "HYPO (C0 below 0.76): α' ↔ pearlite", "#5DADE2"),
                    full_lever(-1.4, 0.76, 6.70, "pearlite 0.76", "Fe3C' 6.70", PCOL, CEMT, "HYPER (C0 above 0.76): pearlite ↔ Fe3C'", "#58D68D"))
        axl = T("composition (wt% C), same scale", 20, GREY_A, BOLD).move_to(DOWN * 2.35)
        prime = T("prime ( ' ) = proeutectoid: formed before the eutectoid", 20, GREY_A, BOLD).move_to(UP * 2.35)
        with self.say("levers") as t:
            self.clear()
            self.set_chapter(2, "Three levers")
            self.play(FadeIn(axl), FadeIn(prime), run_time=0.5)
            for k, f in enumerate((0.05, 0.38, 0.7)):
                self.at(t, f)
                self.play(Create(lv[k][0]), FadeIn(lv[k][1:]), run_time=0.9)

        mc = self.method_card(["phases or microconstituents?", "microconstituents: C0 below or above 0.76?",
                               "pick the lever → opposite arm", "check: sum = 1;  mass = W × total"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.58, 0.8)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "0.25 wt% C steel: pearlite and proeutectoid ferrite", "given:  C0 = 0.25 wt% C,  slowly cooled to just below 727 °C")
        lv1 = self.lever(0.6, 0.022, 0.76, 0.25, "α' 0.022", "pearlite 0.76", F_COL, PCOL)
        hy1 = T("microconstituents, 0.25 below 0.76 → hypoeutectoid", 24, "#5DADE2", HEAVY).move_to([-3.25, 1.35, 0])
        fitw(hy1, 5.6)
        l1 = self.math_lines([r"W_p = \frac{C_0 - 0.022}{0.76 - 0.022}",
                              r"W_p = \frac{0.25 - 0.022}{0.738} = \frac{0.228}{0.738} = 0.31",
                              r"W_{\alpha'} = 1 - 0.31 = 0.69"], x0=0.2, top=1.3, size=40, w=6.0, buff=0.45)
        l1[1].set_color(GOLD)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
        with self.say("e1b") as t:
            self.play(FadeIn(hy1), run_time=0.6)
            self.at(t, 0.45)
            self.play(Create(lv1[0]), FadeIn(lv1[1:]), run_time=0.9)
        with self.say("e1c") as t:
            self.run_lines(t, l1, [0.02, 0.2, 0.62], run=1.1)

        h2 = self.head("EXAMPLE 2", "Same steel: the PHASES α and Fe3C", "given:  C0 = 0.25 wt% C,  just below 727 °C")
        lv2 = self.lever(0.6, 0.022, 6.70, 0.25, "α 0.022", "Fe3C 6.70", F_COL, CEMT)
        hy2 = T("phases → the long lever", 24, "#EC7063", HEAVY).move_to([-3.25, 1.35, 0])
        l2 = self.math_lines([r"W_\alpha = \frac{6.70 - 0.25}{6.70 - 0.022} = 0.97",
                              r"W_{\mathrm{Fe_3C}} = 1 - 0.97 = 0.03"], x0=0.2, top=1.3, size=40, w=6.0, buff=0.45)
        l2b = self.math_lines([r"\text{eutectoid } \alpha = 0.97 - 0.69 = 0.28",
                               r"\text{check: } 0.31 \times 0.89 \approx 0.28 \ \checkmark"], x0=-6.0, top=-0.6, size=38, w=7.5, buff=0.35)
        l2[0].set_color(GOLD)
        l2b[1].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.at(t, 0.5)
            self.play(FadeIn(hy2), run_time=0.5)
        with self.say("e2b") as t:
            self.play(Create(lv2[0]), FadeIn(lv2[1:]), run_time=0.9)
            self.run_lines(t, l2, [0.3, 0.8], run=1.1)
        with self.say("e2c") as t:
            self.run_lines(t, l2b, [0.02, 0.6], run=1.1)

        h3 = self.head("EXAMPLE 3", "1.2 wt% C tool steel: pearlite and proeutectoid Fe3C", "given:  C0 = 1.2 wt% C,  slowly cooled to just below 727 °C")
        lv3 = self.lever(0.6, 0.76, 6.70, 1.2, "pearlite 0.76", "Fe3C' 6.70", PCOL, CEMT)
        hy3 = T("1.2 above 0.76 → hypereutectoid", 24, "#58D68D", HEAVY).move_to([-3.25, 1.35, 0])
        l3 = self.math_lines([r"W_p = \frac{6.70 - C_0}{6.70 - 0.76}",
                              r"W_p = \frac{6.70 - 1.2}{5.94} = \frac{5.5}{5.94} = 0.93",
                              r"W_{\mathrm{Fe_3C}'} = 1 - 0.93 = 0.07"], x0=0.2, top=1.3, size=40, w=6.0, buff=0.45)
        l3[1].set_color(GOLD)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
        with self.say("e3b") as t:
            self.play(FadeIn(hy3), Create(lv3[0]), FadeIn(lv3[1:]), run_time=0.9)
            self.run_lines(t, l3, [0.15, 0.3, 0.6], run=1.1)

        h4 = self.head("EXAMPLE 4", "How many kilograms of pearlite?", "given:  2 kg of 0.60 wt% C steel,  slowly cooled")
        lv4 = self.lever(0.6, 0.022, 0.76, 0.60, "α' 0.022", "pearlite 0.76", F_COL, PCOL)
        hy4 = T("0.60 below 0.76 → hypoeutectoid", 24, "#5DADE2", HEAVY).move_to([-3.25, 1.35, 0])
        l4 = self.math_lines([r"W_p = \frac{0.60 - 0.022}{0.738} = 0.78",
                              r"m_p = 0.78 \times 2\ \text{kg} \approx 1.57\ \text{kg}",
                              r"m_{\alpha'} = 2 - 1.57 = 0.43\ \text{kg}"], x0=0.2, top=1.3, size=40, w=6.0, buff=0.45)
        l4[1].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
            self.at(t, 0.6)
            self.play(FadeIn(hy4), Create(lv4[0]), FadeIn(lv4[1:]), run_time=0.9)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.45, 0.75], run=1.0)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  phases = α and Fe3C only;  pearlite is NOT a phase", 30, WHITE, BOLD),
                    T("2.  microconstituent levers: just below 727 °C", 30, WHITE, BOLD),
                    T("3.  check which side of 0.76 before choosing the lever", 30, WHITE, BOLD),
                    T("4.  equilibrium only: slow cooling", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.4, 0.6, 0.82)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A 0.35 wt% C steel is slowly cooled to just below 727 °C.\nFind the fractions of pearlite and proeutectoid ferrite.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\text{hypoeutectoid: lever } 0.022 \leftrightarrow 0.76",
                              r"W_p = \frac{0.35 - 0.022}{0.738} = 0.44",
                              r"W_{\alpha'} = 1 - 0.44 = 0.56"], x0=-3.2, top=1.1, size=46, w=8.0, buff=0.45)
        la[1].set_color(GOLD)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.2, 0.7], run=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(T("0.022  ·  0.76  ·  6.70 wt% C", 40, GOLD, HEAVY),
                    T("phases: 0.022 ↔ 6.70", 30, "#EC7063", HEAVY),
                    T("hypo: α' ↔ pearlite, 0.022 ↔ 0.76", 30, "#5DADE2", HEAVY),
                    T("hyper: pearlite ↔ Fe3C', 0.76 ↔ 6.70", 30, "#58D68D", HEAVY),
                    T("opposite arm;  sum = 1", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.4).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), run_time=0.6)
            for k, f in enumerate((0.3, 0.5, 0.62, 0.8)):
                self.at(t, f)
                self.play(FadeIn(sm[1 + k]), run_time=0.5)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 8B", "#5DADE2", 28), T("Micrographs & steel names", 56, WHITE, HEAVY),
                     T("estimating carbon content; AISI 10xx", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

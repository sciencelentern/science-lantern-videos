"""Metallurgy Lecture 08, Workshop 8B: carbon content from micrographs, and steel names (AISI 10xx), step by step (16:9, narrated).

    cd manim/lectures
    manim L08b_micrographs.py L08bMicrographs

Numbers (Callister Fe-Fe3C key points; checked with Python). Assumes area fraction ~ mass fraction (similar densities).
  hypo:  C0 = 0.022 + W_p (0.76 - 0.022)        hyper: C0 = 6.70 - W_p (6.70 - 0.76)
  Ex1  60 % pearlite (with ferrite grains): C0 = 0.022 + 0.60 x 0.738 = 0.465 ~ 0.47 wt% C  (close to AISI 1045)
  Ex2  100 % pearlite: C0 = 0.76 (close to AISI 1080)
  Ex3  95 % pearlite + cementite network: C0 = 6.70 - 0.95 x 5.94 = 1.06 wt% C
  Ex4  AISI 1020 -> 0.20 wt% C: W_p = 0.24;  AISI 1095 -> 0.95 wt% C (hyper): W_p = 0.97
  Try  40 % pearlite: C0 = 0.022 + 0.40 x 0.738 = 0.32 wt% C (medium carbon)
"""
from met_workshop import *
from phase_diag import F_COL
from L08_iron_carbon import steel_micro, FER, CEM

PCOL, CEMT = "#F5CBA7", "#D2B4DE"

N = {
    "intro": "In workshop eight A, we went from carbon content to microstructure. Now we go backwards: from a picture "
             "under the microscope to the carbon content. Then we decode steel names, like ten-forty. Step by step.",
    "map": "This is workshop eight B, the second workshop for lecture eight.",
    "tools": "The toolbox. Under the microscope, we can measure the area fraction of pearlite, for example by counting grid "
             "points. Ferrite and cementite have similar densities, so the area fraction is close to the mass fraction. "
             "Then we rearrange the lever rule. Hypoeutectoid: C zero equals zero point zero two two plus W p times zero "
             "point seven three eight. Hypereutectoid: C zero equals six point seven minus W p times five point nine four.",
    "tell": "First, decide which side you're on. Light ferrite grains between the dark pearlite: hypoeutectoid, below zero "
            "point seven six. A thin bright network around pearlite colonies: proeutectoid cementite, hypereutectoid. All "
            "pearlite: the eutectoid steel itself.",
    "method": "The method. Step one: identify the second constituent: ferrite grains or cementite network. Step two: measure "
              "the pearlite fraction. Step three: use the matching rearranged lever rule. Step four: sanity check: hypo must "
              "give less than zero point seven six, hyper more.",
    "e1a": "Example one. A steel shows light ferrite grains and dark pearlite. Point counting gives sixty percent pearlite. "
           "Estimate the carbon content.",
    "e1b": "Ferrite grains, so hypoeutectoid. C zero equals zero point zero two two plus zero point six times zero point "
           "seven three eight: zero point four seven percent carbon. Below zero point seven six, as it should be. That's "
           "close to an AISI ten forty-five steel.",
    "e2a": "Example two. A sample is all pearlite, with no ferrite grains and no cementite network. What is its carbon content?",
    "e2b": "Either formula gives the same answer with W p equal to one: zero point seven six percent carbon, the eutectoid "
           "composition. Close to an AISI ten-eighty steel, used for springs and wires.",
    "e3a": "Example three. A file steel shows pearlite colonies outlined by a thin bright network, covering about five "
           "percent of the area. Estimate the carbon content.",
    "e3b": "A network means proeutectoid cementite: hypereutectoid. W p is zero point nine five. C zero equals six point seven "
           "minus zero point nine five times five point nine four: about one point zero six percent carbon. Above zero "
           "point seven six: consistent.",
    "e4a": "Example four: names. In the AISI and SAE system, a plain carbon steel is ten, followed by two digits: the carbon "
           "content in hundredths of a percent. So ten-twenty is zero point two zero percent carbon, and ten ninety-five is "
           "zero point nine five percent.",
    "e4b": "Predict their microstructures. Ten-twenty, zero point two: hypoeutectoid, W p equals zero point two minus zero "
           "point zero two two, over zero point seven three eight: twenty-four percent pearlite, mostly ferrite. Ten "
           "ninety-five, zero point nine five: hypereutectoid, W p equals six point seven minus zero point nine five, over "
           "five point nine four: ninety-seven percent pearlite with a little cementite network.",
    "traps": "Exam traps. One: decide hypo or hyper from the second constituent before you calculate. Two: area fraction "
             "approximates mass fraction; that's an assumption, so say it. Three: in ten-forty, the last two digits are "
             "hundredths of a percent: zero point four zero, not four percent. Four: the first digits give the alloy family; "
             "ten means plain carbon.",
    "try_q": "Your turn. A slowly cooled steel shows forty percent pearlite, the rest light ferrite grains. Estimate its "
             "carbon content, and classify it. Pause the video.",
    "try_a": "Ferrite grains, so hypoeutectoid. C zero equals zero point zero two two plus zero point four times zero point "
             "seven three eight: about zero point three two percent carbon. Between zero point two five and zero point six: "
             "a medium-carbon steel, close to ten-thirty.",
    "summary": "Let's summarise. Identify the second constituent: ferrite grains mean hypo, a cementite network means hyper. "
               "Measure the pearlite fraction. Rearrange the lever rule. Check the side of zero point seven six. And in "
               "ten-x-x names, the last two digits are hundredths of a percent carbon.",
    "next": "Next, lecture nine: heat treatment. What happens when we cool steel fast, and why a quenched knife is so hard. "
            "This is The Science Lantern.",
}
CAPS = {
    "tools": "Hypo: C0 = 0.022 + Wp × 0.738.   Hyper: C0 = 6.70 − Wp × 5.94.  (area fraction ≈ mass fraction)",
    "e1b": "C0 = 0.022 + 0.60 × 0.738 = 0.47 wt% C  (≈ AISI 1045).",
    "e2b": "Wp = 1 → C0 = 0.76 wt% C, eutectoid  (≈ AISI 1080).",
    "e3b": "C0 = 6.70 − 0.95 × 5.94 = 1.06 wt% C.",
    "e4a": "AISI/SAE 10xx: plain carbon steel, xx = hundredths of a percent C.  1020 → 0.20 %,  1095 → 0.95 %.",
    "e4b": "1020: Wp = (0.20 − 0.022)/0.738 = 0.24.   1095: Wp = (6.70 − 0.95)/5.94 = 0.97.",
    "try_q": "40 % pearlite + ferrite grains: C0? class?",
    "try_a": "C0 = 0.022 + 0.40 × 0.738 = 0.32 wt% C → medium-carbon (≈ AISI 1030).",
}

X0, W = -6.2, 12.4
MC = LEFT * 4.3 + DOWN * 0.35


class L08bMicrographs(Workshop):
    NUM, LETTER = 8, "B"
    TITLE, SUBTITLE = "Micrographs & Steel Names", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 9 and 11",
               "ASTM E562, Standard Test Method for Determining Volume Fraction by Systematic Manual Point Count",
               "SAE J403, Chemical Compositions of SAE Carbon Steels",
               "Micrographs drawn schematically"]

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

    def micro(self, kind, label, col):
        m = steel_micro(MC, 1.35, kind)
        lab = T(label, 22, col, HEAVY).next_to(m, DOWN, buff=0.2)
        return VGroup(m, lab)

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

        # ---- toolbox ---------------------------------------------------------------------------------------------------------
        gm = steel_micro(LEFT * 4.2 + UP * 0.2, 1.5, "hypo")
        grid = VGroup(*[Dot(LEFT * 4.2 + UP * 0.2 + np.array([x, y, 0]), radius=0.045, color=WHITE)
                        for x in np.arange(-0.9, 0.95, 0.3) for y in np.arange(-0.9, 0.95, 0.3) if x * x + y * y < 1.3])
        gl = T("count grid points on pearlite", 22, WHITE, BOLD).next_to(gm, DOWN, buff=0.2)
        tb = VGroup(T("area fraction ≈ mass fraction", 28, WHITE, HEAVY),
                    MathTex(r"\text{hypo: } C_0 = 0.022 + W_p \times 0.738", font_size=46, color="#5DADE2"),
                    MathTex(r"\text{hyper: } C_0 = 6.70 - W_p \times 5.94", font_size=46, color="#58D68D")).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 2.3 + UP * 0.1)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            self.play(FadeIn(gm), run_time=0.7)
            self.at(t, 0.1)
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in grid], lag_ratio=0.03), FadeIn(gl), run_time=1.4)
            self.at(t, 0.3)
            self.play(FadeIn(tb[0]), run_time=0.6)
            self.at(t, 0.55)
            self.play(Write(tb[1]), run_time=1.2)
            self.at(t, 0.8)
            self.play(Write(tb[2]), run_time=1.2)

        # ---- which side? ----------------------------------------------------------------------------------------------------
        trio = VGroup()
        for kind, ttl, sub, col in (("hypo", "ferrite grains + pearlite", "hypoeutectoid, below 0.76", "#5DADE2"),
                                    ("pearlite", "all pearlite", "eutectoid, 0.76", GOLD),
                                    ("hyper", "Fe3C network + pearlite", "hypereutectoid, above 0.76", "#58D68D")):
            m = steel_micro(ORIGIN, 1.25, kind)
            g = VGroup(m, T(ttl, 22, WHITE, HEAVY), T(sub, 20, col, HEAVY)).arrange(DOWN, buff=0.2)
            trio.add(g)
        trio.arrange(RIGHT, buff=0.75).move_to(DOWN * 0.15)
        with self.say("tell") as t:
            self.clear()
            self.set_chapter(2, "Hypo or hyper? Look first")
            for k, f in ((0, 0.02), (2, 0.38), (1, 0.75)):
                self.at(t, f)
                self.play(FadeIn(trio[k]), run_time=0.8)

        mc = self.method_card(["identify: ferrite grains or Fe3C network?", "measure the pearlite fraction Wp",
                               "rearranged lever rule → C0", "sanity check: side of 0.76"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.35, 0.55, 0.75)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "60 % pearlite with ferrite grains: how much carbon?", "given:  Wp = 0.60,  second constituent: ferrite grains")
        m1 = self.micro("hypo", "ferrite grains → hypo", "#5DADE2")
        l1 = self.math_lines([r"C_0 = 0.022 + W_p \times 0.738",
                              r"C_0 = 0.022 + 0.60 \times 0.738",
                              r"C_0 \approx 0.47\ \text{wt\% C}",
                              r"0.47 < 0.76 \ \checkmark \quad (\approx \text{AISI } 1045)"], x0=-1.8, top=1.3, size=42, w=7.6, buff=0.4)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.3)
            self.play(FadeIn(m1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.15, 0.5, 0.7], run=1.0)

        h2 = self.head("EXAMPLE 2", "All pearlite: how much carbon?", "given:  Wp = 1.00,  no ferrite grains,  no Fe3C network")
        m2 = self.micro("pearlite", "100 % pearlite", GOLD)
        l2 = self.math_lines([r"C_0 = 0.022 + 1 \times 0.738 = 0.76",
                              r"C_0 = 6.70 - 1 \times 5.94 = 0.76",
                              r"\text{eutectoid steel} \quad (\approx \text{AISI } 1080)"], x0=-1.8, top=1.3, size=42, w=7.6, buff=0.45)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), FadeIn(m2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.25, 0.6], run=1.0)

        h3 = self.head("EXAMPLE 3", "Pearlite outlined by a thin bright network", "given:  network ≈ 5 % of the area  →  Wp = 0.95")
        m3 = self.micro("hyper", "Fe3C network → hyper", "#58D68D")
        l3 = self.math_lines([r"C_0 = 6.70 - W_p \times 5.94",
                              r"C_0 = 6.70 - 0.95 \times 5.94",
                              r"C_0 \approx 1.06\ \text{wt\% C}",
                              r"1.06 > 0.76 \ \checkmark"], x0=-1.8, top=1.3, size=42, w=7.6, buff=0.4)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
            self.at(t, 0.3)
            self.play(FadeIn(m3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.15, 0.3, 0.62, 0.85], run=1.0)

        # ---- example 4: names --------------------------------------------------------------------------------------------------
        h4 = self.head("EXAMPLE 4", "Decode AISI 1020 and 1095, predict the microstructure", "given:  AISI / SAE 10xx = plain carbon steel")
        code = VGroup(T("10", 80, WHITE, HEAVY), T("20", 80, GOLD, HEAVY)).arrange(RIGHT, buff=0.15).move_to(LEFT * 3.6 + UP * 0.6)
        cl = VGroup(T("plain carbon", 22, WHITE, BOLD).next_to(code[0], DOWN, buff=0.2), T("0.20 % C", 22, GOLD, BOLD).next_to(code[1], DOWN, buff=0.2))
        code2 = VGroup(T("10", 80, WHITE, HEAVY), T("95", 80, GOLD, HEAVY)).arrange(RIGHT, buff=0.15).move_to(RIGHT * 3.0 + UP * 0.6)
        cl2 = VGroup(T("plain carbon", 22, WHITE, BOLD).next_to(code2[0], DOWN, buff=0.2), T("0.95 % C", 22, GOLD, BOLD).next_to(code2[1], DOWN, buff=0.2))
        p1 = MathTex(r"W_p = \frac{0.20 - 0.022}{0.738} = 0.24", font_size=38).move_to(LEFT * 3.4 + DOWN * 1.35)
        p2 = MathTex(r"W_p = \frac{6.70 - 0.95}{5.94} = 0.97", font_size=38).move_to(RIGHT * 3.0 + DOWN * 1.35)
        s1 = T("hypo: mostly ferrite", 22, "#5DADE2", HEAVY).next_to(p1, DOWN, buff=0.2)
        s2 = T("hyper: pearlite + thin Fe3C network", 22, "#58D68D", HEAVY).next_to(p2, DOWN, buff=0.2)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.7)
            self.at(t, 0.3)
            self.play(FadeIn(code), run_time=0.6)
            self.play(FadeIn(cl), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeIn(code2), FadeIn(cl2), run_time=0.7)
        with self.say("e4b") as t:
            self.at(t, 0.05)
            self.play(Write(p1), run_time=1.1)
            self.at(t, 0.35)
            self.play(FadeIn(s1), run_time=0.5)
            self.at(t, 0.55)
            self.play(Write(p2), run_time=1.1)
            self.at(t, 0.85)
            self.play(FadeIn(s2), run_time=0.5)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  hypo or hyper? decide from the micrograph first", 30, WHITE, BOLD),
                    T("2.  area fraction ≈ mass fraction: state the assumption", 30, WHITE, BOLD),
                    T("3.  1040 → 0.40 % C, not 4 %", 30, WHITE, BOLD),
                    T("4.  first digits = alloy family;  10 = plain carbon", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.25, 0.5, 0.75)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A slowly cooled steel shows 40 % pearlite, the rest ferrite grains.\nEstimate its carbon content and classify it.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"C_0 = 0.022 + 0.40 \times 0.738 \approx 0.32\ \text{wt\% C}",
                              r"0.25 < 0.32 < 0.60 \ \Rightarrow\ \text{medium-carbon}",
                              r"\approx \text{AISI } 1030"], x0=-4.0, top=1.1, size=44, w=9.0, buff=0.45)
        la[0].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.15, 0.55, 0.82], run=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(T("ferrite grains → hypo;   Fe3C network → hyper", 32, WHITE, HEAVY),
                    MathTex(r"C_0 = 0.022 + 0.738\,W_p \qquad C_0 = 6.70 - 5.94\,W_p", font_size=50, color=GOLD),
                    T("AISI 10xx: xx = hundredths of a percent carbon", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), run_time=0.6)
            self.at(t, 0.35)
            self.play(Write(sm[1]), run_time=1.4)
            self.at(t, 0.8)
            self.play(FadeIn(sm[2]), run_time=0.6)

        nxt = VGroup(T("NEXT LECTURE", 26, GREY_B, BOLD), chip("LECTURE 09", GOLD, 28), T("Heat Treatment", 64, WHITE, HEAVY),
                     T("quenching, martensite, tempering", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

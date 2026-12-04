"""Metallurgy Lecture 03, Workshop 3B: alloy composition, weight percent and atom percent (16:9, narrated).

    cd manim/lectures
    manim L03b_composition.py L03bComposition
"""
from met_workshop import *

N = {
    "intro": "Alloy compositions are written in two different ways: weight percent and atom percent. They can give very "
             "different numbers for the same alloy. In this workshop, you'll learn one simple method to convert between "
             "them, step by step.",
    "map": "This is workshop three B. It builds on the solid solutions from lecture three.",
    "def": "Weight percent compares masses: the mass of one element, divided by the total mass, times one hundred. Atom "
           "percent compares numbers of atoms, or moles: the moles of one element, divided by the total moles, times one "
           "hundred. Engineers buy and weigh metals, so specifications use weight percent. But atoms are what sit in the "
           "crystal, so the physics often needs atom percent.",
    "why": "Why are they different? Because atoms have different masses. Imagine a bag with equal masses of aluminium and "
           "copper. A copper atom is more than twice as heavy as an aluminium atom, so the bag contains more than twice as "
           "many aluminium atoms.",
    "method": "Here's the method, and it always works. Step one: imagine exactly one hundred grams of alloy. Then the weight "
              "percents become grams. Step two: convert each mass to moles, dividing by its molar mass. Step three: add the "
              "moles to get the total. Step four: divide each by the total, and multiply by one hundred.",
    "ex1a": "Example one. An aluminium alloy contains ninety-seven weight percent aluminium and three weight percent copper. "
            "What are the atom percents? Step one: in one hundred grams, we have ninety-seven grams of aluminium and three "
            "grams of copper.",
    "ex1b": "Step two: moles. Ninety-seven divided by twenty-six point nine eight is three point five nine five moles of "
            "aluminium. Three divided by sixty-three point five five is zero point zero four seven two moles of copper. "
            "Step three: the total is three point six four two moles.",
    "ex1c": "Step four: aluminium is three point five nine five over three point six four two: ninety-eight point seven atom "
            "percent. Copper is one point three atom percent. Notice: three percent by weight, but only one point three "
            "percent of the atoms, because copper atoms are heavy.",
    "ex2a": "Example two, the most important alloy of all: a steel with zero point eight weight percent carbon. In one "
            "hundred grams: ninety-nine point two grams of iron, and zero point eight grams of carbon.",
    "ex2b": "Moles of iron: ninety-nine point two over fifty-five point eight five: one point seven seven six. Moles of "
            "carbon: zero point eight over twelve point zero one: zero point zero six six six. Total: one point eight four "
            "three moles. So carbon is three point six atom percent. Less than one percent by weight, but almost four "
            "percent of the atoms. That's why so little carbon has such a big effect on steel.",
    "rev": "Now the other way: from atom percent to weight percent. Same idea, with masses instead of moles. Imagine one "
           "hundred atoms, or one hundred moles. Multiply each number of moles by its molar mass to get grams, add them, "
           "and divide.",
    "ex3": "Example three: a brass with thirty atom percent zinc and seventy atom percent copper. Zinc: thirty times "
           "sixty-five point three eight is one thousand nine hundred and sixty-one grams. Copper: seventy times "
           "sixty-three point five five is four thousand four hundred and forty-nine grams. Total: six thousand four "
           "hundred and ten. Zinc is one nine six one over six four one zero: thirty point six weight percent. Here, the "
           "atoms have similar masses, so the two numbers are close.",
    "formula": "If you prefer a formula, here it is for two elements, one and two. C one prime, the atom percent of element "
               "one, equals C one times A two, over C one times A two, plus C two times A one, times one hundred. It's "
               "exactly the same calculation as our one hundred gram method, written in one line.",
    "traps": "Exam traps. One: don't use the weight percents as if they were atom percents. Two: divide by the molar mass "
             "of the same element: aluminium mass by aluminium's A. Three: check that your answers add up to one hundred. "
             "And the sense check: the light element always has a higher atom percent than weight percent.",
    "try_q": "Your turn. A traditional solder contains sixty-three weight percent tin and thirty-seven weight percent lead. "
             "The molar masses are one hundred and eighteen point seven one for tin, and two hundred and seven point two "
             "for lead. What is the atom percent of tin? Pause the video.",
    "try_a": "In one hundred grams: sixty-three grams of tin is zero point five three zero seven moles. Thirty-seven grams "
             "of lead is zero point one seven eight six moles. The total is zero point seven zero nine three moles. So "
             "tin is seventy-four point eight atom percent, and lead is twenty-five point two. Tin, the lighter atom, has "
             "the higher atom percent, as expected.",
    "summary": "Let's summarise. To convert weight percent to atom percent: take one hundred grams, convert to moles, add, "
               "and divide. To go back: take one hundred moles, convert to grams, add, and divide. And always check that "
               "the lighter element has the higher atom percent.",
    "next": "In workshop three C, we'll measure grain size with the ASTM number, and calculate the length of the Burgers "
            "vector. This is The Science Lantern.",
}
CAPS = {
    "def": "wt% = mass of element / total mass × 100.  at% = moles of element / total moles × 100.",
    "ex1a": "97 wt% Al, 3 wt% Cu → in 100 g: 97 g Al and 3 g Cu.",
    "ex1b": "n(Al) = 97 / 26.98 = 3.595 mol. n(Cu) = 3 / 63.55 = 0.0472 mol. Total = 3.642 mol.",
    "ex1c": "Al: 3.595 / 3.642 = 98.7 at%. Cu: 1.3 at%.",
    "ex2a": "Fe-0.8 wt% C → in 100 g: 99.2 g Fe and 0.8 g C.",
    "ex2b": "n(Fe) = 1.776 mol, n(C) = 0.0666 mol, total 1.843 mol → C = 3.6 at%.",
    "ex3": "30 at% Zn: 30 × 65.38 = 1961 g; 70 × 63.55 = 4449 g; total 6410 g → Zn = 30.6 wt%.",
    "formula": "C₁′ = C₁A₂ / (C₁A₂ + C₂A₁) × 100   (C = wt%, C′ = at%)",
    "try_q": "Solder: 63 wt% Sn (A = 118.71), 37 wt% Pb (A = 207.2). Atom percent of Sn?",
    "try_a": "n(Sn) = 0.5307 mol, n(Pb) = 0.1786 mol, total 0.7093 → Sn = 74.8 at%, Pb = 25.2 at%.",
}

X0, W = -6.2, 12.4


class L03bComposition(Workshop):
    NUM, LETTER = 3, "B"
    TITLE, SUBTITLE = "Composition: wt% and at%", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 4.4",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 4",
               "IUPAC, Standard atomic weights (2021)"]

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def run_lines(self, t, lines, fracs, run=0.9):
        for m, fr in zip(lines, fracs):
            self.at(t, fr)
            self.play(Write(m), run_time=run)

    def head(self, lbl, txt, given):
        h = self.ex_head(lbl, txt, x0=X0, y=2.55, w=W)
        g = T(given, 28, GOLD, BOLD)
        fitw(g, W)
        g.move_to([X0 + 0.3 + g.width / 2, 1.95, 0])
        return VGroup(h, g)

    def bars(self, parts, c, w=5.0, h=0.55, label=""):
        """Stacked horizontal bar: parts = [(fraction, color, text)]."""
        g = VGroup()
        x = c[0] - w / 2
        for f, col, txt in parts:
            r = Rectangle(width=max(w * f, 0.02), height=h, fill_color=col, fill_opacity=1, stroke_width=0).move_to([x + w * f / 2, c[1], 0])
            g.add(r)
            x += w * f
        lab = T(label, 24, GREY_A, BOLD).next_to(g, LEFT, buff=0.3)
        return VGroup(g, lab)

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

        # ---- definitions ----------------------------------------------------------------------------------------------------
        d1 = MathTex(r"\text{wt\%}_1 = \frac{m_1}{m_1 + m_2} \times 100", font_size=56).move_to(LEFT * 3.4 + UP * 1.2)
        d2 = MathTex(r"\text{at\%}_1 = \frac{n_1}{n_1 + n_2} \times 100", font_size=56).move_to(RIGHT * 3.4 + UP * 1.2)
        t1 = VGroup(T("compares masses", 28, GOLD, BOLD), T("used in specifications", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.15).next_to(d1, DOWN, buff=0.4)
        t2 = VGroup(T("compares numbers of atoms (moles)", 28, GOLD, BOLD), T("what sits in the crystal", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.15).next_to(d2, DOWN, buff=0.4)
        mm = T("m = mass (g),   n = moles = m / A", 26, WHITE, BOLD).move_to(DOWN * 1.6)
        with self.say("def") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Two ways to count")
            self.play(Write(d1), FadeIn(t1[0]), run_time=1.2)
            self.at(t, 0.3)
            self.play(Write(d2), FadeIn(t2[0]), FadeIn(mm), run_time=1.2)
            self.at(t, 0.6)
            self.play(FadeIn(t1[1]), run_time=0.5)
            self.at(t, 0.82)
            self.play(FadeIn(t2[1]), run_time=0.5)

        # equal masses, unequal atom numbers
        AL, CU = "#AEB6BF", "#E59866"
        left = VGroup(*[Circle(0.17, fill_color=AL, fill_opacity=1, stroke_width=0) for _ in range(28)]).arrange_in_grid(rows=4, buff=0.08)
        right = VGroup(*[Circle(0.25, fill_color=CU, fill_opacity=1, stroke_width=0) for _ in range(12)]).arrange_in_grid(rows=3, buff=0.1)
        left.move_to(LEFT * 3.3 + DOWN * 0.1)
        right.move_to(RIGHT * 3.3 + DOWN * 0.1)
        la = VGroup(T("10 g of aluminium", 28, WHITE, BOLD), T("A = 26.98 g/mol", 24, GREY_A)).arrange(DOWN, buff=0.12).next_to(left, UP, buff=0.4)
        lc = VGroup(T("10 g of copper", 28, WHITE, BOLD), T("A = 63.55 g/mol", 24, GREY_A)).arrange(DOWN, buff=0.12).next_to(right, UP, buff=0.4)
        lb = T("same mass  →  about 2.4× more aluminium atoms", 30, GOLD, BOLD).move_to(DOWN * 2.2)
        sch = T("(schematic: each dot ≈ many atoms)", 20, GREY_B).next_to(lb, DOWN, buff=0.12)
        with self.say("why") as t:
            self.clear()
            self.play(FadeIn(la), FadeIn(lc), run_time=0.7)
            self.at(t, 0.3)
            self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in left], lag_ratio=0.03), LaggedStart(*[FadeIn(m, scale=0.5) for m in right], lag_ratio=0.08), run_time=1.6)
            self.at(t, 0.72)
            self.play(FadeIn(lb), FadeIn(sch), run_time=0.6)

        mc = self.method_card(["take 100 g of alloy: wt% → grams", "moles = grams / A", "add up the moles",
                               "at% = moles / total × 100"], "wt% → at%: the 100 g method").move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(2, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.15, 0.42, 0.62, 0.78)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Aluminium-copper alloy: wt% → at%", "given:  97 wt% Al (A = 26.98),   3 wt% Cu (A = 63.55)")
        tb1 = self.table(["element", "1. mass in 100 g", "2. moles = m / A", "4. at%"],
                         [["Al", "97 g", "97 / 26.98 = 3.595", "98.7"], ["Cu", "3 g", "3 / 63.55 = 0.0472", "1.3"],
                          ["3. total", "100 g", "3.642 mol", "100"]], [2.2, 3.4, 4.4, 2.0], size=30)
        tb1.move_to(DOWN * 0.2)
        wb = self.bars([(0.97, AL, ""), (0.03, CU, "")], np.array([0.8, -2.15, 0]), w=7.0, h=0.32, label="wt%")
        ab = self.bars([(0.987, AL, ""), (0.013, CU, "")], np.array([0.8, -2.6, 0]), w=7.0, h=0.32, label="at%")
        with self.say("ex1a") as t:
            self.clear()
            self.set_chapter(3, "wt% → at%")
            self.play(FadeIn(h1), run_time=0.7)
            self.play(FadeIn(tb1[0]), Create(tb1[1]), run_time=0.6)
            self.at(t, 0.62)
            self.play(FadeIn(tb1[2][0]), FadeIn(tb1[2][1]), FadeIn(tb1[3][0]), FadeIn(tb1[3][1]), run_time=0.8)
        with self.say("ex1b") as t:
            self.at(t, 0.02)
            self.play(FadeIn(tb1[2][2], shift=RIGHT * 0.2), run_time=0.7)
            self.at(t, 0.38)
            self.play(FadeIn(tb1[3][2], shift=RIGHT * 0.2), run_time=0.7)
            self.at(t, 0.75)
            self.play(FadeIn(tb1[4][0]), FadeIn(tb1[4][1]), FadeIn(tb1[4][2]), run_time=0.7)
        with self.say("ex1c") as t:
            self.play(FadeIn(tb1[2][3], scale=1.3), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(tb1[3][3], scale=1.3), FadeIn(tb1[4][3]), run_time=0.6)
            self.at(t, 0.45)
            self.play(FadeIn(wb), FadeIn(ab), run_time=0.8)
            self.play(Circumscribe(tb1[3][3], color=GOLD), run_time=0.8)

        # ---- example 2 ------------------------------------------------------------------------------------------------------
        h2 = self.head("EXAMPLE 2", "A steel: how many of the atoms are carbon?", "given:  0.8 wt% C (A = 12.01),   99.2 wt% Fe (A = 55.85)")
        tb2 = self.table(["element", "1. mass in 100 g", "2. moles = m / A", "4. at%"],
                         [["Fe", "99.2 g", "99.2 / 55.85 = 1.776", "96.4"], ["C", "0.8 g", "0.8 / 12.01 = 0.0666", "3.6"],
                          ["3. total", "100 g", "1.843 mol", "100"]], [2.2, 3.4, 4.4, 2.0], size=30).move_to(DOWN * 0.2)
        big = T("0.8 wt%  →  3.6 at%: almost 1 atom in 28 is carbon", 30, GOLD, BOLD).move_to(DOWN * 2.3)
        with self.say("ex2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.play(FadeIn(tb2[0]), Create(tb2[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(tb2[2][:2]), FadeIn(tb2[3][:2]), run_time=0.8)
        with self.say("ex2b") as t:
            self.play(FadeIn(tb2[2][2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.15)
            self.play(FadeIn(tb2[3][2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.32)
            self.play(FadeIn(tb2[4][:3]), run_time=0.6)
            self.at(t, 0.45)
            self.play(FadeIn(tb2[3][3], scale=1.3), FadeIn(tb2[2][3]), FadeIn(tb2[4][3]), run_time=0.6)
            self.at(t, 0.6)
            self.play(FadeIn(big), run_time=0.6)

        # ---- at% -> wt% -----------------------------------------------------------------------------------------------------
        rm = self.method_card(["take 100 mol of alloy: at% → moles", "grams = moles × A", "add up the grams",
                               "wt% = grams / total × 100"], "at% → wt%: the 100 mol method").move_to(ORIGIN)
        with self.say("rev") as t:
            self.clear()
            self.set_chapter(4, "at% → wt%")
            self.play(FadeIn(rm[0]), FadeIn(rm[1][0]), run_time=0.6)
            for k, f in enumerate((0.2, 0.45, 0.65, 0.78)):
                self.at(t, f)
                self.play(FadeIn(rm[1][1][k], shift=RIGHT * 0.2), run_time=0.6)
        h3 = self.head("EXAMPLE 3", "Brass: at% → wt%", "given:  30 at% Zn (A = 65.38),   70 at% Cu (A = 63.55)")
        tb3 = self.table(["element", "1. moles in 100 mol", "2. grams = n × A", "4. wt%"],
                         [["Zn", "30 mol", "30 × 65.38 = 1961", "30.6"], ["Cu", "70 mol", "70 × 63.55 = 4449", "69.4"],
                          ["3. total", "100 mol", "6410 g", "100"]], [2.2, 3.6, 4.2, 2.0], size=30).move_to(DOWN * 0.2)
        sim = T("similar atomic masses  →  similar numbers", 28, GOLD, BOLD).move_to(DOWN * 2.3)
        with self.say("ex3") as t:
            self.clear()
            self.play(FadeIn(h3), FadeIn(tb3[0]), Create(tb3[1]), run_time=0.8)
            self.play(FadeIn(tb3[2][:2]), FadeIn(tb3[3][:2]), run_time=0.6)
            self.at(t, 0.1)
            self.play(FadeIn(tb3[2][2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(tb3[3][2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(tb3[4][:3]), run_time=0.6)
            self.at(t, 0.6)
            self.play(FadeIn(tb3[2][3], scale=1.3), FadeIn(tb3[3][3]), FadeIn(tb3[4][3]), run_time=0.6)
            self.at(t, 0.82)
            self.play(FadeIn(sim), run_time=0.6)

        fm = VGroup(MathTex(r"C_1' = \frac{C_1 A_2}{C_1 A_2 + C_2 A_1} \times 100", font_size=64, color=GOLD),
                    MathTex(r"C = \text{wt\%}, \quad C' = \text{at\%}, \quad A = \text{molar mass}", font_size=40),
                    T("the same calculation as the 100 g method, in one line", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.5)
        with self.say("formula") as t:
            self.clear()
            self.set_chapter(5, "The formula")
            self.play(Write(fm[0]), run_time=1.6)
            self.play(FadeIn(fm[1]), run_time=0.6)
            self.at(t, 0.7)
            self.play(FadeIn(fm[2]), run_time=0.6)

        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  wt% and at% are different: never swap them", 32, WHITE, BOLD),
                    T("2.  divide each mass by its OWN molar mass", 32, WHITE, BOLD),
                    T("3.  your answers must add up to 100", 32, WHITE, BOLD),
                    T("check: the lighter element has the higher at%", 28, GOLD, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(6, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.25, 0.5, 0.7)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.7)

        yt = self.your_turn("Solder: 63 wt% tin (A = 118.71) and 37 wt% lead (A = 207.2).\nWhat is the atom percent of tin?").move_to(UP * 1.4)
        pb = self.pause_badge().move_to(DOWN * 0.8)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(7, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        tb4 = self.table(["element", "mass in 100 g", "moles", "at%"],
                         [["Sn", "63 g", "63 / 118.71 = 0.5307", "74.8"], ["Pb", "37 g", "37 / 207.2 = 0.1786", "25.2"],
                          ["total", "100 g", "0.7093 mol", "100"]], [1.8, 3.2, 4.6, 2.0], size=30).move_to(DOWN * 0.5)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(tb4[0]), Create(tb4[1]), FadeIn(tb4[2][:2]), FadeIn(tb4[3][:2]), run_time=0.8)
            self.at(t, 0.05)
            self.play(FadeIn(tb4[2][2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.25)
            self.play(FadeIn(tb4[3][2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.42)
            self.play(FadeIn(tb4[4][:3]), run_time=0.5)
            self.at(t, 0.55)
            self.play(FadeIn(tb4[2][3], scale=1.3), FadeIn(tb4[3][3]), FadeIn(tb4[4][3]), run_time=0.6)
            self.play(Circumscribe(tb4[2][3], color=GOLD), run_time=0.8)

        sm = VGroup(T("wt% → at%:  100 g  →  ÷ A  →  add  →  divide", 34, WHITE, BOLD),
                    T("at% → wt%:  100 mol  →  × A  →  add  →  divide", 34, WHITE, BOLD),
                    T("check: the lighter element has the higher at%", 30, GOLD, BOLD)).arrange(DOWN, buff=0.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(FadeIn(sm[0], shift=UP * 0.2), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(sm[1], shift=UP * 0.2), run_time=0.7)
            self.at(t, 0.75)
            self.play(FadeIn(sm[2]), run_time=0.6)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 3C", "#5DADE2", 28), T("Grain size & Burgers vector", 60, WHITE, HEAVY),
                     MathTex(r"N = 2^{\,n-1} \qquad |\vec b| = 2R", font_size=52, color=GOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

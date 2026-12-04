"""Metallurgy Lecture 03, Workshop 3C: ASTM grain size and the Burgers vector, step by step (16:9, narrated).

    cd manim/lectures
    manim L03c_grain_burgers.py L03cGrainBurgers
"""
from met_workshop import *
from materials_draw import micrograph

N = {
    "intro": "Two more calculations from lecture three show up in exams: the ASTM grain size number, and the length of the "
             "Burgers vector. Both are short, once you know the steps. Let's go through them slowly.",
    "map": "This is workshop three C, the last workshop for lecture three.",
    "astm_def": "First, grain size. Under the microscope at one hundred times magnification, count the grains in one square "
                "inch of the image. Call that N. The ASTM grain size number n is defined by N equals two to the power n "
                "minus one.",
    "astm_tab": "So every time n goes up by one, the number of grains doubles, and the grains get smaller. n equals one "
                "means one grain per square inch. n equals five, sixteen grains. n equals ten, five hundred and twelve.",
    "astm_inv": "In exams, you usually count N and need n. Take the logarithm of both sides. n equals one, plus the log of N "
                "divided by the log of two. Any logarithm works, natural or base ten, as long as you use the same one on "
                "top and bottom.",
    "ex1": "Example one. At one hundred times, you count twenty-four grains per square inch. Step one: the log of twenty-four "
           "is three point one seven eight. The log of two is zero point six nine three. Divide: four point five eight five. "
           "Step two: add one. n equals five point six.",
    "mag": "But what if the photo was taken at a different magnification, M? At a higher magnification, each square inch "
           "shows a smaller piece of the metal, so you count fewer grains. To correct, multiply your count by M over one "
           "hundred, squared. That gives the count you would have seen at one hundred times.",
    "ex2": "Example two. At three hundred times, you count thirty grains per square inch. Step one: correct the count. "
           "Three hundred over one hundred is three. Squared, nine. Thirty times nine is two hundred and seventy grains "
           "per square inch at one hundred times. Step two: n equals one plus log of two seventy over log of two: one plus "
           "eight point zero eight. n equals nine point one. Fine grains.",
    "ex3": "Example three, the other way round. A steel has n equal to eight. How many grains per square inch would you see "
           "at fifty times? At one hundred times, N is two to the seven: one hundred and twenty-eight. At fifty times, "
           "we see a bigger piece of metal, so more grains. Divide by fifty over one hundred, squared: one quarter. "
           "One hundred and twenty-eight divided by a quarter is five hundred and twelve grains per square inch.",
    "b_def": "Now the Burgers vector. In a metal, a dislocation's Burgers vector is the shortest step that takes one atom "
             "to the next identical position. That's along a close-packed direction, from one atom to the atom touching "
             "it. So its length is simply two R.",
    "b_fcc": "In FCC, the close-packed direction is the face diagonal, one one zero. The atoms touch along it. The full "
             "diagonal is a root two, and it holds two atom-to-atom steps. So b is a over two, in the one one zero "
             "direction, and its length is a root two over two. Which is two R.",
    "b_bcc": "In BCC, the close-packed direction is the body diagonal, one one one. The body diagonal is a root three, and "
             "it holds two steps, corner to centre and centre to corner. So b is a over two, one one one, with length a "
             "root three over two. Again, two R.",
    "b_ex": "Let's put in numbers. Copper is FCC with a equal to zero point three six one five nanometres. b equals zero "
            "point three six one five times root two over two: zero point two five six nanometres. Iron is BCC with a "
            "equal to zero point two eight six six. b equals zero point two eight six six times root three over two: zero "
            "point two four eight nanometres. In both cases, that's two R, the diameter of an atom.",
    "traps": "Exam traps. One: the grain count must be per square inch, at one hundred times. If not, correct it with M "
             "over one hundred, squared. Two: a larger n means smaller grains. Three: the Burgers vector is half a lattice "
             "vector, a over two, not a. And its length equals the atomic diameter, two R.",
    "try_q": "Your turn, two short questions. One: at two hundred times, you count forty-five grains per square inch. What "
             "is n? Two: aluminium is FCC, with a equal to zero point four zero five nanometres. What is the length of "
             "its Burgers vector? Pause the video.",
    "try_a": "One: correct the count. Two hundred over one hundred is two, squared is four. Forty-five times four is one "
             "hundred and eighty. n equals one plus log one eighty over log two: one plus seven point four nine. n equals "
             "eight point five. Two: FCC, so b equals a root two over two. Zero point four zero five times zero point seven "
             "zero seven: zero point two eight six nanometres.",
    "summary": "Let's summarise. ASTM grain size: N equals two to the n minus one, at one hundred times. Correct other "
               "magnifications with M over one hundred, squared. Use logarithms to find n. Burgers vector: a over two along "
               "the close-packed direction, with length two R: a root two over two in FCC, and a root three over two in "
               "BCC.",
    "next": "That completes lecture three and its workshops. Next, lecture four: diffusion, how atoms move through solids, "
            "jumping into those vacancies. This is The Science Lantern.",
}
CAPS = {
    "astm_def": "ASTM grain size number n: N = 2ⁿ⁻¹, where N = grains per square inch at 100× magnification.",
    "astm_inv": "n = 1 + log N / log 2   (natural or base-10 log, the same on top and bottom).",
    "ex1": "N = 24 at 100×: log 24 / log 2 = 3.178 / 0.693 = 4.585 → n = 5.6.",
    "mag": "At magnification M: N₁₀₀ = N_M × (M/100)².",
    "ex2": "30 grains/in² at 300×: N₁₀₀ = 30 × 3² = 270 → n = 1 + 8.08 = 9.1.",
    "ex3": "n = 8: N₁₀₀ = 2⁷ = 128. At 50×: N₅₀ = 128 / (50/100)² = 512 grains/in².",
    "b_fcc": "FCC: b = (a/2)⟨110⟩, |b| = a√2/2 = 2R.",
    "b_bcc": "BCC: b = (a/2)⟨111⟩, |b| = a√3/2 = 2R.",
    "b_ex": "Cu (FCC, a = 0.3615 nm): |b| = 0.256 nm. Fe (BCC, a = 0.2866 nm): |b| = 0.248 nm.",
    "try_q": "1) 45 grains/in² at 200×: n? 2) Al (FCC, a = 0.405 nm): |b|?",
    "try_a": "1) N₁₀₀ = 45 × 4 = 180 → n = 1 + 7.49 = 8.5. 2) |b| = 0.405 × √2/2 = 0.286 nm.",
}

X0, W = -6.2, 12.4


class L03cGrainBurgers(Workshop):
    NUM, LETTER = 3, "C"
    TITLE, SUBTITLE = "Grain Size & Burgers Vector", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["ASTM E112-13, Standard Test Methods for Determining Average Grain Size (2013)",
               "W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 4.10, 7.4",
               "D. Hull & D.J. Bacon, Introduction to Dislocations, 5th ed., Butterworth-Heinemann (2011)",
               "Lattice parameters: CRC Handbook of Chemistry and Physics, 97th ed. (2016)"]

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

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][2], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- ASTM definition -------------------------------------------------------------------------------------------------
        mg = micrograph(width=4.2, height=4.2, n=16, seed=6, center=LEFT * 3.6 + DOWN * 0.2)
        sq = T("1 square inch of the image, at 100×", 22, GREY_A, BOLD).next_to(mg, DOWN, buff=0.2)
        eq = MathTex(r"N = 2^{\,n-1}", font_size=90, color=GOLD).move_to(RIGHT * 2.8 + UP * 1.2)
        lg = VGroup(T("N = grains per square inch at 100×", 28, WHITE, BOLD), T("n = ASTM grain size number", 28, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(eq, DOWN, buff=0.5)
        with self.say("astm_def") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "ASTM grain size")
            self.play(FadeIn(mg), FadeIn(sq), run_time=1.0)
            self.at(t, 0.3)
            self.play(LaggedStart(*[Indicate(c, color=GOLD, scale_factor=1.0) for c in mg[0]], lag_ratio=0.05), run_time=1.6)
            self.at(t, 0.62)
            self.play(Write(eq), run_time=1.0)
            self.play(FadeIn(lg), run_time=0.6)

        tb = self.table(["n", "N at 100×", "grains"], [["1", "1", "very coarse"], ["3", "4", "coarse"], ["5", "16", "medium"], ["8", "128", "fine"], ["10", "512", "very fine"]],
                        [1.6, 2.6, 3.0], size=30).move_to(RIGHT * 2.4 + DOWN * 0.2)
        mgs = VGroup(micrograph(width=2.0, height=2.0, n=4, seed=3), micrograph(width=2.0, height=2.0, n=60, seed=8)).arrange(DOWN, buff=0.6).move_to(LEFT * 4.0 + DOWN * 0.2)
        mgl = VGroup(T("small n: big grains", 22, GREY_A, BOLD).next_to(mgs[0], UP, buff=0.12), T("large n: small grains", 22, GOLD, BOLD).next_to(mgs[1], DOWN, buff=0.12))
        with self.say("astm_tab") as t:
            self.clear()
            self.set_chapter(1, "ASTM grain size")
            self.play(FadeIn(tb[0]), Create(tb[1]), FadeIn(mgs), FadeIn(mgl), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in tb[2:]], lag_ratio=0.3), run_time=rt(t.duration * 0.5, 1.5))

        inv = VGroup(MathTex(r"N = 2^{\,n-1}", font_size=60), MathTex(r"\log N = (n-1)\log 2", font_size=60),
                     MathTex(r"n = 1 + \frac{\log N}{\log 2}", font_size=72, color=GOLD)).arrange(DOWN, buff=0.5)
        ib = SurroundingRectangle(inv[2], color=GOLD, buff=0.2, corner_radius=0.1)
        with self.say("astm_inv") as t:
            self.clear()
            self.play(Write(inv[0]), run_time=0.8)
            self.at(t, 0.25)
            self.play(Write(inv[1]), run_time=1.0)
            self.at(t, 0.45)
            self.play(Write(inv[2]), Create(ib), run_time=1.0)

        h1 = self.head("EXAMPLE 1", "Find n from a count at 100×", "given:  N = 24 grains per square inch, at 100×")
        l1 = self.math_lines([r"\text{1. } \frac{\ln 24}{\ln 2} = \frac{3.178}{0.693} = 4.585", r"\text{2. } n = 1 + 4.585 = 5.6"],
                             x0=X0 + 0.3, top=1.4, size=50, w=11.5, buff=0.45)
        with self.say("ex1") as t:
            self.clear()
            self.set_chapter(2, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.run_lines(t, l1, [0.1, 0.75], run=1.1)
            self.play(Circumscribe(l1[-1], color=GOLD), run_time=0.8)

        # magnification correction
        big = micrograph(width=3.0, height=3.0, n=8, seed=11, center=LEFT * 3.5 + DOWN * 0.2)
        small = micrograph(width=3.0, height=3.0, n=40, seed=11, center=RIGHT * 0.0 + DOWN * 0.2)
        bl = VGroup(T("at 300×", 26, GOLD, BOLD), T("few grains per in²", 22, WHITE, BOLD)).arrange(DOWN, buff=0.1).next_to(big, UP, buff=0.2)
        sl = VGroup(T("at 100×", 26, GOLD, BOLD), T("more grains per in²", 22, WHITE, BOLD)).arrange(DOWN, buff=0.1).next_to(small, UP, buff=0.2)
        cf = MathTex(r"N_{100} = N_M \left(\frac{M}{100}\right)^{2}", font_size=58, color=GOLD).move_to(RIGHT * 4.3 + DOWN * 0.2)
        fitw(cf, 4.4)
        with self.say("mag") as t:
            self.clear()
            self.set_chapter(3, "Other magnifications")
            self.play(FadeIn(big), FadeIn(bl), run_time=0.8)
            self.at(t, 0.3)
            self.play(FadeIn(small), FadeIn(sl), run_time=0.8)
            self.at(t, 0.6)
            self.play(Write(cf), run_time=1.2)

        h2 = self.head("EXAMPLE 2", "A count at 300×", "given:  N = 30 grains per square inch, at M = 300×")
        l2 = self.math_lines([r"\text{1. } N_{100} = 30 \times \left(\frac{300}{100}\right)^2 = 30 \times 9 = 270",
                              r"\text{2. } n = 1 + \frac{\ln 270}{\ln 2} = 1 + 8.08 = 9.1"], x0=X0 + 0.3, top=1.4, size=50, w=11.5, buff=0.5)
        with self.say("ex2") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.run_lines(t, l2, [0.15, 0.62], run=1.2)
            self.play(Circumscribe(l2[-1], color=GOLD), run_time=0.8)

        h3 = self.head("EXAMPLE 3", "The other way round", "given:  n = 8.   How many grains per square inch at 50×?")
        l3 = self.math_lines([r"N_{100} = 2^{8-1} = 2^7 = 128", r"N_{50} = \frac{N_{100}}{(50/100)^2} = \frac{128}{0.25} = 512\ \text{grains/in}^2"],
                             x0=X0 + 0.3, top=1.4, size=50, w=11.5, buff=0.5)
        more = T("lower magnification → a bigger area of metal → more grains", 28, GOLD, BOLD).next_to(l3, DOWN, buff=0.5).align_to(l3, LEFT)
        with self.say("ex3") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
            self.run_lines(t, l3, [0.3, 0.6], run=1.2)
            self.at(t, 0.62)
            self.play(FadeIn(more), run_time=0.6)

        # ---- Burgers vector -----------------------------------------------------------------------------------------------
        r = 0.75
        row = VGroup(*[Circle(r, fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 2 * r + RIGHT * 2 * r * i + DOWN * 0.2) for i in range(3)])
        bv = Arrow(row[0].get_center(), row[1].get_center(), buff=0, color=RED_M, stroke_width=8, max_tip_length_to_length_ratio=0.2)
        bl_ = MathTex(r"|\vec b| = 2R", font_size=60, color=RED_M).next_to(row, DOWN, buff=0.4)
        cpd = T("atoms touching along a close-packed direction", 26, GREY_A, BOLD).next_to(row, UP, buff=0.4)
        with self.say("b_def") as t:
            self.clear()
            self.set_chapter(4, "Burgers vector")
            self.play(FadeIn(row), FadeIn(cpd), run_time=0.8)
            self.at(t, 0.5)
            self.play(GrowArrow(bv), run_time=0.8)
            self.at(t, 0.82)
            self.play(Write(bl_), run_time=0.8)

        a_ = 2.6
        sqf = Square(a_, stroke_color=WHITE, stroke_width=4).move_to(LEFT * 3.4 + DOWN * 0.2)
        Rf = a_ * np.sqrt(2) / 4
        cf_ = [sqf.get_corner(d) for d in (DL, DR, UR, UL)] + [sqf.get_center()]
        atoms = VGroup(*[Intersection(Circle(Rf).move_to(p), sqf, fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=2) for p in cf_])
        diag = DashedLine(sqf.get_corner(DL), sqf.get_corner(UR), stroke_color=GREY_A, stroke_width=3)
        bf = Arrow(sqf.get_corner(DL), sqf.get_center(), buff=0, color=RED_M, stroke_width=8, max_tip_length_to_length_ratio=0.2)
        fl = self.math_lines([r"\text{FCC: close-packed } \langle 110\rangle", r"\text{face diagonal} = a\sqrt2 = 2\ \text{steps}",
                              r"\vec b = \tfrac{a}{2}\langle 110\rangle", r"|\vec b| = \frac{a\sqrt2}{2} = 2R"], x0=0.2, top=1.9, size=46, w=6.4, buff=0.4)
        with self.say("b_fcc") as t:
            self.clear()
            self.play(Create(sqf), FadeIn(atoms), run_time=0.8)
            self.play(Write(fl[0]), Create(diag), run_time=0.8)
            self.at(t, 0.35)
            self.play(Write(fl[1]), run_time=0.8)
            self.at(t, 0.55)
            self.play(GrowArrow(bf), Write(fl[2]), run_time=0.9)
            self.at(t, 0.75)
            self.play(Write(fl[3]), run_time=0.9)

        # BCC diagonal section (a x a√2 rectangle through the body diagonal)
        ab = 2.0
        rect = Rectangle(width=ab * np.sqrt(2), height=ab, stroke_color=WHITE, stroke_width=4).move_to(LEFT * 3.4 + DOWN * 0.2)
        Rb = ab * np.sqrt(3) / 4
        cb = [rect.get_corner(d) for d in (DL, DR, UR, UL)] + [rect.get_center()]
        atb = VGroup(*[Intersection(Circle(Rb).move_to(p), rect, fill_color="#AEB6BF" if k < 4 else "#EC7063", fill_opacity=1, stroke_color=WHITE, stroke_width=2) for k, p in enumerate(cb)])
        bd = DashedLine(rect.get_corner(DL), rect.get_corner(UR), stroke_color=GREY_A, stroke_width=3)
        bb = Arrow(rect.get_corner(DL), rect.get_center(), buff=0, color=RED_M, stroke_width=8, max_tip_length_to_length_ratio=0.2)
        bl2 = self.math_lines([r"\text{BCC: close-packed } \langle 111\rangle", r"\text{body diagonal} = a\sqrt3 = 2\ \text{steps}",
                               r"\vec b = \tfrac{a}{2}\langle 111\rangle", r"|\vec b| = \frac{a\sqrt3}{2} = 2R"], x0=0.2, top=1.9, size=46, w=6.4, buff=0.4)
        sec = T("section through the body diagonal", 22, GREY_A).next_to(rect, DOWN, buff=0.3)
        with self.say("b_bcc") as t:
            self.clear()
            self.play(Create(rect), FadeIn(atb), FadeIn(sec), run_time=0.8)
            self.play(Write(bl2[0]), Create(bd), run_time=0.8)
            self.at(t, 0.3)
            self.play(Write(bl2[1]), run_time=0.8)
            self.at(t, 0.6)
            self.play(GrowArrow(bb), Write(bl2[2]), run_time=0.9)
            self.at(t, 0.75)
            self.play(Write(bl2[3]), run_time=0.9)

        bx = self.math_lines([r"\text{Cu (FCC), } a = 0.3615\ \text{nm}:\quad |\vec b| = 0.3615 \times \frac{\sqrt2}{2} = 0.256\ \text{nm}",
                              r"\text{Fe (BCC), } a = 0.2866\ \text{nm}:\quad |\vec b| = 0.2866 \times \frac{\sqrt3}{2} = 0.248\ \text{nm}"],
                             x0=-6.0, top=1.4, size=46, w=12.0, buff=0.6)
        dd = T("= 2R, the diameter of one atom", 30, GOLD, BOLD).next_to(bx, DOWN, buff=0.6)
        with self.say("b_ex") as t:
            self.clear()
            self.set_chapter(5, "Worked examples")
            self.run_lines(t, bx, [0.02, 0.45], run=1.3)
            self.at(t, 0.85)
            self.play(FadeIn(dd), run_time=0.6)

        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  N must be per square inch at 100×: correct with (M/100)²", 32, WHITE, BOLD),
                    T("2.  larger n  →  smaller grains", 32, WHITE, BOLD),
                    T("3.  b = a/2 along the close-packed direction, not a", 32, WHITE, BOLD),
                    T("check: |b| = 2R, the atomic diameter", 28, GOLD, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[1:]:
            fitw(m, 12.6)
        for m in tp[2:4]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(6, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.38, 0.52, 0.78)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.7)

        yt = self.your_turn("1)  At 200×, you count 45 grains per square inch. What is n?\n"
                            "2)  Aluminium is FCC with a = 0.405 nm. What is |b|?").move_to(UP * 1.4)
        pb = self.pause_badge().move_to(DOWN * 0.8)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(7, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        ya = self.math_lines([r"\text{1) } N_{100} = 45 \times 2^2 = 180, \quad n = 1 + \frac{\ln 180}{\ln 2} = 1 + 7.49 = 8.5",
                              r"\text{2) } |\vec b| = \frac{a\sqrt2}{2} = 0.405 \times 0.707 = 0.286\ \text{nm}"], x0=-6.0, top=0.9, size=46, w=12.0, buff=0.6)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.run_lines(t, ya, [0.05, 0.62], run=1.3)

        sm = self.table(["topic", "formula", "remember"],
                        [["grain size", "N = 2ⁿ⁻¹  (per in², 100×)", "larger n = finer grains"], ["other M", "N₁₀₀ = N_M (M/100)²", "then n = 1 + log N / log 2"],
                         ["FCC b", "(a/2)<110>,  |b| = a√2/2", "= 2R"], ["BCC b", "(a/2)<111>,  |b| = a√3/2", "= 2R"]], [2.6, 5.4, 4.6], size=28).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(FadeIn(sm[0]), Create(sm[1]), run_time=0.6)
            for r_, f in zip(sm[2:], (0.05, 0.25, 0.55, 0.75)):
                self.at(t, f)
                self.play(FadeIn(r_, shift=RIGHT * 0.2), run_time=0.6)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("LECTURE 04", GOLD, 28), T("Diffusion", 64, WHITE, HEAVY),
                     T("how atoms move through solids", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

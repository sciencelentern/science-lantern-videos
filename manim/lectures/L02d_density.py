"""Metallurgy Lecture 02, Workshop 2D: theoretical density from the crystal structure (16:9, narrated).

    cd manim/lectures
    manim L02d_density.py L02dDensity
"""
from met_workshop import *

N = {
    "intro": "If you know a metal's crystal structure and the size of its atoms, you can calculate its density without "
             "ever weighing it. In this workshop, we'll do it step by step, with careful units, and then use the same "
             "formula backwards.",
    "map": "This is workshop two D. It uses everything from the first three workshops: n, and the link between a and R.",
    "idea": "Density is mass divided by volume. The trick is to use just one unit cell. Since the crystal is the same "
            "cell repeated, the density of one cell is the density of the whole metal.",
    "mass": "The mass of the cell. The cell holds n atoms. And the mass of one atom is the molar mass A, in grams per mole, "
            "divided by Avogadro's number, six point zero two two times ten to the twenty-three atoms per mole. For "
            "copper, that's sixty-three point five five over six point zero two two times ten to the twenty-three: about "
            "one times ten to the minus twenty-two grams. Tiny.",
    "vol": "The volume of the cell is V C, which for a cube is just a cubed.",
    "formula": "Put them together. The density, rho, equals n times A, divided by V C times N A. Here are the units. A in "
               "grams per mole. V C in cubic centimetres. N A in atoms per mole. So rho comes out in grams per cubic "
               "centimetre.",
    "units": "Now, the most common mistake: units. The lattice parameter is usually given in nanometres. But we want "
             "cubic centimetres. One centimetre is ten million nanometres, ten to the seven. So one nanometre is ten to "
             "the minus seven centimetres.",
    "units2": "For copper, a is zero point three six two nanometres. That's zero point three six two times ten to the "
              "minus seven centimetres, or three point six two times ten to the minus eight centimetres. And when you "
              "cube it, cube the power of ten too: ten to the minus eight, cubed, is ten to the minus twenty-four.",
    "method": "Here's the method. Step one: find n from the structure. Step two: find a, using R if needed, and convert to "
              "centimetres. Step three: cube it to get V C. Step four: put everything into the formula.",
    "cu1": "Example one. Copper is FCC, with an atomic radius of zero point one two eight nanometres, and a molar mass of "
           "sixty-three point five five grams per mole. Step one: FCC, so n equals four. Step two: for FCC, a equals two "
           "root two R. Two root two times zero point one two eight is zero point three six two nanometres. In "
           "centimetres: three point six two times ten to the minus eight.",
    "cu2": "Step three: cube it. Three point six two cubed is forty-seven point four four. And ten to the minus eight cubed "
           "is ten to the minus twenty-four. Step four: into the formula. On top, four times sixty-three point five five "
           "is two hundred and fifty-four point two. Underneath, forty-seven point four four times ten to the minus "
           "twenty-four, times six point zero two two times ten to the twenty-three. That's twenty-eight point five "
           "seven. Divide: eight point nine zero grams per cubic centimetre. The measured density of copper is eight "
           "point nine six. Very close!",
    "fe1": "Example two. Iron at room temperature is BCC. R is zero point one two four nanometres, and A is fifty-five "
           "point eight five. Step one: BCC, so n equals two. Step two: a equals four R over root three: zero point two "
           "eight six four nanometres, or two point eight six four times ten to the minus eight centimetres.",
    "fe2": "Step three: a cubed is twenty-three point four nine times ten to the minus twenty-four cubic centimetres. Step "
           "four: two times fifty-five point eight five is one hundred and eleven point seven. Underneath: twenty-three "
           "point four nine times six point zero two two, times ten to the minus one: fourteen point one five. The "
           "density is about seven point nine grams per cubic centimetre. Measured: seven point eight seven.",
    "al1": "Example three is a classic exam question, used backwards. Aluminium has a density of two point seven zero, A "
           "equals twenty-six point nine eight, and R equals zero point one four three nanometres. Is it FCC or BCC? We "
           "don't know n, so we try both. First, suppose it's FCC. n is four, and a equals two root two R: zero point "
           "four zero four five nanometres. The density comes out at two point seven one. That matches!",
    "al2": "Now suppose it's BCC. n is two, and a equals four R over root three: zero point three three zero two "
           "nanometres. The density would be two point four nine. That doesn't match. So aluminium is FCC.",
    "traps": "Three exam traps. One: convert nanometres to centimetres before cubing. Two: cube the power of ten as well. "
             "Three: n depends on the structure, four for FCC, two for BCC. Check your answer: metal densities are "
             "usually between about one and twenty-two grams per cubic centimetre. If you get ten to the twenty, you've "
             "missed a unit.",
    "try_q": "Your turn, and backwards again. Nickel is FCC, with a density of eight point nine zero grams per cubic "
             "centimetre, and a molar mass of fifty-eight point six nine. Find the lattice parameter a, and the atomic "
             "radius R. Hint: rearrange the formula for V C. Pause the video.",
    "try_a": "Rearrange: V C equals n A over rho N A. Four times fifty-eight point six nine, over eight point nine zero "
             "times six point zero two two times ten to the twenty-three. That's forty-three point eight zero times ten "
             "to the minus twenty-four cubic centimetres. The cube root: a equals three point five two five times ten to "
             "the minus eight centimetres, or zero point three five two five nanometres. And for FCC, R equals a over two "
             "root two: zero point one two four six nanometres. That's the real radius of nickel.",
    "summary": "Let's summarise. Density equals n A over V C N A. Find n from the structure, a from R, convert to "
               "centimetres, cube, and substitute. And the same formula works backwards: to find a, R, or even the "
               "crystal structure.",
    "next": "In workshop two E, we leave numbers for a moment and learn to name directions and planes in a crystal: Miller "
            "indices, step by step. This is The Science Lantern.",
}
CAPS = {
    "mass": "Mass of one atom = A / N_A. Copper: 63.55 / 6.022×10²³ ≈ 1.06×10⁻²² g.",
    "formula": "ρ = nA / (V_C N_A). A in g/mol, V_C in cm³, N_A in atoms/mol → ρ in g/cm³.",
    "units": "1 cm = 10⁷ nm, so 1 nm = 10⁻⁷ cm.",
    "units2": "0.362 nm = 0.362×10⁻⁷ cm = 3.62×10⁻⁸ cm. Cubing: (10⁻⁸)³ = 10⁻²⁴.",
    "cu1": "Copper, FCC: R = 0.128 nm, A = 63.55 g/mol. n = 4. a = 2√2 R = 0.362 nm = 3.62×10⁻⁸ cm.",
    "cu2": "V_C = 47.44×10⁻²⁴ cm³. ρ = 4×63.55 / (47.44×10⁻²⁴ × 6.022×10²³) = 254.2/28.57 = 8.90 g/cm³ (measured: 8.96).",
    "fe1": "Iron, BCC: R = 0.124 nm, A = 55.85 g/mol. n = 2. a = 4R/√3 = 0.2864 nm = 2.864×10⁻⁸ cm.",
    "fe2": "V_C = 23.49×10⁻²⁴ cm³. ρ = 111.7 / 14.15 ≈ 7.9 g/cm³ (measured: 7.87).",
    "al1": "Aluminium: ρ = 2.70 g/cm³, A = 26.98 g/mol, R = 0.143 nm. FCC? a = 0.4045 nm → ρ = 2.71 g/cm³ ✓",
    "al2": "BCC? a = 0.3302 nm → ρ = 2.49 g/cm³ ✗. So aluminium is FCC.",
    "try_q": "Nickel, FCC: ρ = 8.90 g/cm³, A = 58.69 g/mol. Find a and R.",
    "try_a": "V_C = nA/(ρ N_A) = 43.80×10⁻²⁴ cm³ → a = 3.525×10⁻⁸ cm = 0.3525 nm → R = a/(2√2) = 0.1246 nm.",
}

TH, PH = -0.5, 0.42
X0, W = -2.6, 9.2


class L02dDensity(Workshop):
    NUM, LETTER = 2, "D"
    TITLE, SUBTITLE = "Density Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 3",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 3",
               "CRC Handbook of Chemistry and Physics, 97th ed. (2016): densities and molar masses of Cu, Fe, Al, Ni",
               "BIPM, The International System of Units (SI), 9th ed. (2019): N_A = 6.022 140 76 × 10²³ mol⁻¹"]

    def small_cell(self, kind, c=LEFT * 4.9 + DOWN * 1.85, s=1.3):
        r = {"bcc": np.sqrt(3) / 4, "fcc": np.sqrt(2) / 4}[kind]
        sites = [(v, C_CORNER, r) for v in CORNERS]
        sites += [(CENTRE[0], C_INSIDE, r)] if kind == "bcc" else [(f, C_FACE, r) for f in FACES]
        return cell(sites, TH, PH, s, c)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][3], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- the idea ----------------------------------------------------------------------------------------------------
        big = self.small_cell("fcc", c=LEFT * 3.6 + DOWN * 0.3, s=2.3)
        d0 = MathTex(r"\rho = \frac{\text{mass}}{\text{volume}} = \frac{\text{mass of one cell}}{\text{volume of one cell}}", font_size=40).move_to(RIGHT * 2.9 + UP * 1.9)
        fitw(d0, 7.4)
        with self.say("idea") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The idea")
            self.play(FadeIn(big), run_time=0.8)
            self.at(t, 0.15)
            self.play(Write(d0), run_time=1.6)
            self.at(t, 0.6)
            self.play(Indicate(big, color=GOLD, scale_factor=1.05), run_time=1.2)

        m1 = MathTex(r"\text{mass of cell} = n \times \frac{A}{N_A}", font_size=44).move_to(RIGHT * 2.9 + UP * 0.55)
        m2 = MathTex(r"\text{Cu: } \frac{63.55\ \text{g/mol}}{6.022\times10^{23}\ \text{/mol}} \approx 1.06\times10^{-22}\ \text{g per atom}", font_size=32, color=GREY_A).move_to(RIGHT * 2.9 + DOWN * 0.45)
        fitw(m2, 7.4)
        with self.say("mass") as t:
            self.play(Write(m1), run_time=1.2)
            self.at(t, 0.55)
            self.play(FadeIn(m2, shift=UP * 0.2), run_time=0.9)
        v1 = MathTex(r"\text{volume of cell} = V_C = a^3", font_size=44).move_to(RIGHT * 2.9 + DOWN * 1.45)
        with self.say("vol") as t:
            self.play(Write(v1), run_time=1.0)

        rho = MathTex(r"\rho", r"=", r"\frac{n\,A}{V_C\,N_A}", font_size=80, color=GOLD).move_to(UP * 2.0)
        box = SurroundingRectangle(rho, color=GOLD, buff=0.25, corner_radius=0.12)
        leg = self.table(["symbol", "meaning", "unit"],
                         [["n", "atoms per cell (2A)", "—"], ["A", "molar mass", "g/mol"], ["Vc = a³", "cell volume", "cm³"],
                          ["NA (Avogadro)", "6.022 × 10²³", "atoms/mol"], ["ρ", "density", "g/cm³"]], [2.6, 4.2, 2.4], size=26)
        leg.next_to(box, DOWN, buff=0.3)
        with self.say("formula") as t:
            self.clear()
            self.set_chapter(1, "The idea")
            self.play(Write(rho), Create(box), run_time=1.4)
            self.at(t, 0.3)
            self.play(FadeIn(leg[0]), Create(leg[1]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in leg[2:]], lag_ratio=0.4), run_time=rt(t.duration * 0.45, 1.5))

        # ---- units ---------------------------------------------------------------------------------------------------------
        bar = VGroup()
        ruler = Line(LEFT * 5.5, RIGHT * 5.5, stroke_color=WHITE, stroke_width=4).move_to(UP * 1.3)
        bar.add(ruler, T("1 cm", 30, WHITE, BOLD).next_to(ruler, UP, buff=0.2))
        for k in range(11):
            bar.add(Line(UP * 0.12, DOWN * 0.12, stroke_color=WHITE, stroke_width=3).move_to(ruler.point_from_proportion(k / 10)))
        bar.add(T("= 10 000 000 nm  (10⁷ nm)", 30, GOLD, BOLD).next_to(ruler, DOWN, buff=0.3))
        u1 = MathTex(r"1\ \text{nm} = 10^{-7}\ \text{cm}", font_size=60, color=GOLD).move_to(DOWN * 0.9)
        u1b = SurroundingRectangle(u1, color=GOLD, buff=0.2, corner_radius=0.1)
        with self.say("units") as t:
            self.clear()
            self.set_chapter(2, "Units: nm to cm")
            self.play(Create(ruler), FadeIn(bar[1]), FadeIn(bar[2:13]), run_time=1.0)
            self.at(t, 0.4)
            self.play(FadeIn(bar[13]), run_time=0.8)
            self.at(t, 0.72)
            self.play(Write(u1), Create(u1b), run_time=1.0)
        ul = self.math_lines([r"a = 0.362\ \text{nm}",
                              r"= 0.362 \times 10^{-7}\ \text{cm}",
                              r"= 3.62 \times 10^{-8}\ \text{cm}",
                              r"a^3 = (3.62)^3 \times (10^{-8})^3 = 47.44 \times 10^{-24}\ \text{cm}^3"],
                             x0=-5.6, top=2.2, size=46, w=11.2, buff=0.4)
        with self.say("units2") as t:
            self.clear()
            self.set_chapter(2, "Units: nm to cm")
            for k, f in enumerate((0.02, 0.15, 0.35, 0.62)):
                self.at(t, f)
                self.play(Write(ul[k]), run_time=1.0)
            self.play(Circumscribe(ul[3], color=GOLD), run_time=1.0)

        mc = self.method_card(["n from the structure (2A)", "a from R (2B), then convert nm → cm",
                               "Vc = a³ (cube the power of ten too!)", "ρ = nA / (Vc × NA)"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, r in enumerate(mc[1][1]):
                self.at(t, 0.12 + 0.2 * k)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- worked examples -------------------------------------------------------------------------------------------------
        def example(head, givens, kind, k1, k2, l1, l2, f1, f2, res, check):
            h = self.ex_head(head[0], head[1], x0=X0, w=W)
            gv = self.given(givens)
            cl = self.small_cell(kind)
            ab = self.math_lines(l1 + l2, x0=X0, top=2.05, size=40, w=W, buff=0.24)
            a, b = ab[:len(l1)], ab[len(l1):]
            r_ = self.result_box(res, size=44)
            r_.move_to([X0 + r_.width / 2 + 0.1, ab[-1].get_bottom()[1] - 0.25 - r_.height / 2, 0])
            ck = T(check, 26, "#58D68D", BOLD).next_to(r_, RIGHT, buff=0.4)
            with self.say(k1) as t:
                self.clear()
                self.set_chapter(4, "Worked examples")
                self.play(FadeIn(h), FadeIn(gv), FadeIn(cl), run_time=0.8)
                for m, f in zip(a, f1):
                    self.at(t, f)
                    self.play(Write(m), run_time=0.9)
            with self.say(k2) as t:
                for m, f in zip(b, f2):
                    self.at(t, f)
                    self.play(Write(m), run_time=0.9)
                self.play(FadeIn(r_, scale=1.15), run_time=0.7)
                self.at(t, 0.85)
                self.play(FadeIn(ck), run_time=0.5)

        example(("EXAMPLE 1", "Copper (Cu): find the density"), ["FCC", "R = 0.128 nm", "A = 63.55 g/mol"], "fcc", "cu1", "cu2",
                [r"\text{1. FCC} \Rightarrow n = 4",
                 r"\text{2. } a = 2\sqrt2\,R = 2\sqrt2 \times 0.128 = 0.362\ \text{nm}",
                 r"= 3.62\times10^{-8}\ \text{cm}"],
                [r"\text{3. } V_C = a^3 = 47.44 \times 10^{-24}\ \text{cm}^3",
                 r"\text{4. } \rho = \frac{4 \times 63.55}{47.44\times10^{-24} \times 6.022\times10^{23}}",
                 r"= \frac{254.2}{28.57}"],
                [0.25, 0.45, 0.62], [0.05, 0.3, 0.6],
                r"\rho_{Cu} = 8.90\ \text{g/cm}^3", "measured: 8.96 ✓")

        example(("EXAMPLE 2", "Iron (Fe) at room temperature"), ["BCC", "R = 0.124 nm", "A = 55.85 g/mol"], "bcc", "fe1", "fe2",
                [r"\text{1. BCC} \Rightarrow n = 2",
                 r"\text{2. } a = \frac{4R}{\sqrt3} = \frac{4\times0.124}{\sqrt3} = 0.2864\ \text{nm}",
                 r"= 2.864\times10^{-8}\ \text{cm}"],
                [r"\text{3. } V_C = a^3 = 23.49 \times 10^{-24}\ \text{cm}^3",
                 r"\text{4. } \rho = \frac{2 \times 55.85}{23.49\times10^{-24} \times 6.022\times10^{23}} = \frac{111.7}{14.15}"],
                [0.3, 0.5, 0.7], [0.05, 0.3],
                r"\rho_{Fe} \approx 7.9\ \text{g/cm}^3", "measured: 7.87 ✓")

        # backwards: which structure?
        h = self.ex_head("EXAMPLE 3", "Aluminium (Al): FCC or BCC?", x0=X0, w=W)
        gv = self.given(["ρ = 2.70 g/cm³", "R = 0.143 nm", "A = 26.98 g/mol", "structure = ?"])
        cf, cb = self.small_cell("fcc"), self.small_cell("bcc")
        fl = self.math_lines([r"\text{try FCC: } n = 4,\ a = 2\sqrt2\,R = 0.4045\ \text{nm}",
                              r"\rho = \frac{4 \times 26.98}{66.17\times10^{-24} \times 6.022\times10^{23}} = 2.71\ \text{g/cm}^3"],
                             x0=X0, top=2.05, size=38, w=8.4, buff=0.26)
        bl = self.math_lines([r"\text{try BCC: } n = 2,\ a = \frac{4R}{\sqrt3} = 0.3302\ \text{nm}",
                              r"\rho = \frac{2 \times 26.98}{36.02\times10^{-24} \times 6.022\times10^{23}} = 2.49\ \text{g/cm}^3"],
                             x0=X0, top=fl[-1].get_bottom()[1] - 0.45, size=38, w=8.4, buff=0.26)
        ok = T("✓", 40, "#58D68D", HEAVY).next_to(fl[-1], RIGHT, buff=0.3)
        no = T("✗", 40, "#EC7063", HEAVY).next_to(bl[-1], RIGHT, buff=0.3)
        r3 = self.result_box(r"\rho = 2.71 \approx 2.70\ \Rightarrow\ \text{aluminium is FCC}", size=42)
        r3.move_to([X0 + r3.width / 2 + 0.1, bl[-1].get_bottom()[1] - 0.3 - r3.height / 2, 0])
        with self.say("al1") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h), FadeIn(gv), run_time=0.7)
            self.at(t, 0.35)
            self.play(FadeIn(cf), Write(fl[0]), run_time=1.0)
            self.at(t, 0.62)
            self.play(Write(fl[1]), run_time=1.0)
            self.at(t, 0.88)
            self.play(FadeIn(ok, scale=1.3), run_time=0.5)
        with self.say("al2") as t:
            self.play(FadeOut(cf), FadeIn(cb), Write(bl[0]), run_time=1.0)
            self.at(t, 0.4)
            self.play(Write(bl[1]), run_time=1.0)
            self.play(FadeIn(no, scale=1.3), run_time=0.4)
            self.at(t, 0.75)
            self.play(FadeOut(cb), FadeIn(cf), FadeIn(r3, scale=1.1), run_time=0.7)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tr = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  convert nm → cm BEFORE cubing", 32, WHITE, BOLD),
                    MathTex(r"\text{2. cube the power of ten too: } (10^{-8})^3 = 10^{-24}", font_size=42),
                    T("3.  n = 4 for FCC, 2 for BCC", 32, WHITE, BOLD),
                    T("sanity check: metals are about 1 to 22 g/cm³", 28, GOLD, BOLD)).arrange(DOWN, buff=0.42).move_to(DOWN * 0.1)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tr[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.17, 0.38, 0.6)):
                self.at(t, f)
                self.play(FadeIn(tr[1 + k], shift=RIGHT * 0.2), run_time=0.7)

        # ---- your turn ----------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Nickel (Ni) is FCC, ρ = 8.90 g/cm³, A = 58.69 g/mol.\nFind the lattice parameter a and the atomic radius R.").move_to(UP * 1.6)
        hint = MathTex(r"\text{hint: } V_C = \frac{n\,A}{\rho\,N_A}", font_size=44, color=GREY_A).move_to(DOWN * 0.2)
        pb = self.pause_badge().move_to(DOWN * 1.7)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.65)
            self.play(Write(hint), run_time=1.0)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        al = self.math_lines([r"V_C = \frac{4 \times 58.69}{8.90 \times 6.022\times10^{23}} = 43.80\times10^{-24}\ \text{cm}^3",
                              r"a = \sqrt[3]{43.80}\times10^{-8}\ \text{cm} = 3.525\times10^{-8}\ \text{cm} = 0.3525\ \text{nm}",
                              r"R = \frac{a}{2\sqrt2} = \frac{0.3525}{2.828} = 0.1246\ \text{nm}"],
                             x0=-5.9, top=1.2, size=40, w=11.8, buff=0.4)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), FadeOut(hint), yt.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            for m, f in zip(al, (0.05, 0.45, 0.75)):
                self.at(t, f)
                self.play(Write(m), run_time=1.0)
            self.at(t, 0.92)
            self.play(Circumscribe(al[2], color=GOLD), run_time=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sf = VGroup(MathTex(r"\rho = \frac{n\,A}{V_C\,N_A}", font_size=80, color=GOLD),
                    T("n from the structure  →  a from R  →  nm to cm  →  cube  →  substitute", 28, WHITE, BOLD),
                    T("backwards: find a, R, or even the structure", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.5).move_to(UP * 0.2)
        fitw(sf[1], 12.5)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sf[0]), run_time=1.0)
            self.at(t, 0.25)
            self.play(FadeIn(sf[1], shift=UP * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(sf[2], shift=UP * 0.2), run_time=0.7)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 2E", "#5DADE2", 28), T("Miller indices step by step", 60, WHITE, HEAVY),
                     MathTex(r"[1\,1\,0] \quad (1\,1\,1) \quad (1\,0\,0)", font_size=56, color=GOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

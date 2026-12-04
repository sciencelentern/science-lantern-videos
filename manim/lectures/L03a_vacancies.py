"""Metallurgy Lecture 03, Workshop 3A: vacancy calculations step by step (16:9, narrated).

    cd manim/lectures
    manim L03a_vacancies.py L03aVacancies
"""
from met_workshop import *

N = {
    "intro": "In lecture three, we met one formula that comes up in almost every exam on defects: the number of vacancies "
             "at a given temperature. In this workshop, we'll use it three ways: forwards, for a fraction, for a number, "
             "and backwards, to find the energy. Slowly, step by step.",
    "map": "This is workshop three A, the first of three workshops for lecture three.",
    "formula": "Here's the formula again. N V equals N, times the exponential of minus Q V over k T. The ratio N V over N "
               "is the fraction of sites that are empty. Notice it only depends on Q V and on T.",
    "units": "The most common mistakes are units. If Q V is given in electron volts per atom, use Boltzmann's constant k: "
             "eight point six two times ten to the minus five electron volts per kelvin. If Q V is in joules per mole, use "
             "the gas constant R instead: eight point three one four joules per mole kelvin. And T must always be in "
             "kelvin: add two hundred and seventy-three to the Celsius temperature.",
    "sites": "And when you need the number of sites N, it's the number of atoms per unit volume: N equals Avogadro's number, "
             "times the density, divided by the molar mass. With density in grams per cubic centimetre, this gives atoms "
             "per cubic centimetre. Multiply by ten to the six to get per cubic metre.",
    "method": "So, the method. Step one: convert the temperature to kelvin. Step two: compute k T, and then Q V over k T. "
              "Step three: take the exponential of minus that number: this is the fraction. Step four: if you need the "
              "number of vacancies, multiply by N.",
    "pb1": "Example one. What fraction of the sites are empty in lead, at its melting point of three hundred and twenty-seven "
           "degrees Celsius? Q V is zero point five five electron volts per atom. Step one: three hundred and twenty-seven "
           "plus two hundred and seventy-three is six hundred kelvin.",
    "pb2": "Step two: k T is eight point six two times ten to the minus five, times six hundred: zero point zero five one seven "
           "electron volts. Q V over k T is zero point five five divided by that: ten point six three. Step three: the "
           "exponential of minus ten point six three is two point four times ten to the minus five. About one site in "
           "forty thousand is empty, even at the melting point.",
    "fe1": "Example two: a number. How many vacancies per cubic metre are there in iron at eight hundred and fifty degrees "
           "Celsius? Q V is one point zero eight electron volts, the density is seven point six five grams per cubic "
           "centimetre, and A is fifty-five point eight five. First, N: six point zero two two times ten to the twenty-three, "
           "times seven point six five, over fifty-five point eight five. That's eight point two five times ten to the "
           "twenty-two per cubic centimetre, or eight point two five times ten to the twenty-eight per cubic metre.",
    "fe2": "Step one: eight hundred and fifty plus two hundred and seventy-three is one thousand one hundred and twenty-three "
           "kelvin. Step two: k T is zero point zero nine six eight electron volts, and Q V over k T is eleven point one "
           "six. Step three: the exponential of minus eleven point one six is one point four three times ten to the minus "
           "five. Step four: multiply by N. N V is about one point one eight times ten to the twenty-four vacancies per "
           "cubic metre.",
    "ag1": "Example three works backwards, and it's a favourite in exams. Silver at eight hundred degrees Celsius has three "
           "point six times ten to the twenty-three vacancies per cubic metre. Its density is nine point five, and A is one "
           "hundred and seven point nine. Find Q V. The trick is to take the natural logarithm of both sides. Then, Q V "
           "equals minus k T, times the log of N V over N.",
    "ag2": "First, N: six point zero two two times ten to the twenty-three, times nine point five, over one hundred and "
           "seven point nine: five point three zero times ten to the twenty-eight per cubic metre. The fraction N V over N "
           "is six point seven nine times ten to the minus six. Its natural log is minus eleven point nine zero.",
    "ag3": "T is one thousand and seventy-three kelvin, so k T is zero point zero nine two five electron volts. Q V equals "
           "minus zero point zero nine two five times minus eleven point nine. That's one point one zero electron volts per "
           "atom.",
    "traps": "Exam traps. One: temperature in kelvin, always. Two: electron volts go with k, and joules per mole go with R. "
             "Never mix them. Three: N is in sites per cubic metre: multiply by ten to the six when you start from grams "
             "per cubic centimetre. And a sanity check: the fraction must be much smaller than one, usually between ten to "
             "the minus three and ten to the minus twenty.",
    "try_q": "Your turn. A metal has Q V equal to one electron volt per atom. How many times more vacancies does it contain "
             "at one thousand kelvin than at five hundred kelvin? Hint: divide the two formulas, and N cancels. Pause the "
             "video.",
    "try_a": "Divide: the ratio is the exponential of Q V over k, times one over five hundred minus one over one thousand. "
             "Q V over k is one over eight point six two times ten to the minus five: eleven thousand six hundred kelvin. "
             "Times zero point zero zero one: eleven point six. The exponential of eleven point six is about one hundred "
             "thousand. Doubling the temperature gives about a hundred thousand times more vacancies.",
    "summary": "Let's summarise. The fraction of empty sites is the exponential of minus Q V over k T. Temperature in "
               "kelvin. Electron volts with k, joules per mole with R. N from Avogadro's number, density and molar mass. "
               "And to go backwards, take the natural log.",
    "next": "In workshop three B, we'll learn to convert alloy compositions between weight percent and atom percent, step "
            "by step. This is The Science Lantern.",
}
CAPS = {
    "units": "Q_v in eV/atom → k = 8.62×10⁻⁵ eV/K. Q_v in J/mol → R = 8.314 J/(mol·K). T in kelvin: T(K) = T(°C) + 273.",
    "sites": "N = N_A ρ / A (atoms per cm³ when ρ is in g/cm³). × 10⁶ → per m³.",
    "pb1": "Lead at 327 °C, Q_v = 0.55 eV/atom. T = 327 + 273 = 600 K.",
    "pb2": "kT = 8.62×10⁻⁵ × 600 = 0.0517 eV. Q_v/kT = 10.63. N_v/N = exp(−10.63) ≈ 2.4×10⁻⁵ (1 in 40 000).",
    "fe1": "Iron at 850 °C: Q_v = 1.08 eV, ρ = 7.65 g/cm³, A = 55.85 g/mol. N = 8.25×10²² cm⁻³ = 8.25×10²⁸ m⁻³.",
    "fe2": "T = 1123 K. kT = 0.0968 eV. Q_v/kT = 11.16. exp(−11.16) = 1.43×10⁻⁵. N_v ≈ 1.18×10²⁴ m⁻³.",
    "ag1": "Silver at 800 °C: N_v = 3.6×10²³ m⁻³, ρ = 9.5 g/cm³, A = 107.9 g/mol. Find Q_v: Q_v = −kT · ln(N_v/N).",
    "ag2": "N = 5.30×10²⁸ m⁻³. N_v/N = 6.79×10⁻⁶. ln(6.79×10⁻⁶) = −11.90.",
    "ag3": "T = 1073 K, kT = 0.0925 eV. Q_v = −0.0925 × (−11.90) ≈ 1.10 eV/atom.",
    "try_q": "Q_v = 1.0 eV/atom. Ratio of vacancies at 1000 K vs 500 K?",
    "try_a": "Ratio = exp[(Q_v/k)(1/500 − 1/1000)] = exp(11 600 × 0.001) = exp(11.6) ≈ 1.1×10⁵.",
}

X0, W = -6.2, 12.4


class L03aVacancies(Workshop):
    NUM, LETTER = 3, "A"
    TITLE, SUBTITLE = "Vacancy Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 4.2",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 4",
               "BIPM, The International System of Units (SI), 9th ed. (2019): k and N_A"]

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def run_lines(self, t, lines, fracs, run=0.9):
        for m, fr in zip(lines, fracs):
            self.at(t, fr)
            self.play(Write(m), run_time=run)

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

        # ---- the formula and units ----------------------------------------------------------------------------------------
        eq = MathTex(r"N_v = N \exp\!\left(-\frac{Q_v}{k\,T}\right)", font_size=76, color=GOLD).move_to(UP * 1.4)
        fr = MathTex(r"\frac{N_v}{N} = \exp\!\left(-\frac{Q_v}{k\,T}\right) = \text{fraction of empty sites}", font_size=48).move_to(DOWN * 0.6)
        with self.say("formula") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The formula")
            self.play(Write(eq), run_time=1.4)
            self.at(t, 0.45)
            self.play(Write(fr), run_time=1.4)

        ut = self.table(["Qv given in", "use", "value"],
                        [["eV per atom", "k (Boltzmann)", "8.62 × 10⁻⁵ eV/K"], ["J per mol", "R (gas constant)", "8.314 J/(mol·K)"]],
                        [3.6, 3.8, 4.4], size=32).move_to(UP * 0.6)
        tk = MathTex(r"T\,(\text{K}) = T\,(^\circ\text{C}) + 273", font_size=52, color=GOLD).move_to(DOWN * 1.6)
        with self.say("units") as t:
            self.clear()
            self.set_chapter(2, "Units first")
            self.play(FadeIn(ut[0]), Create(ut[1]), run_time=0.6)
            self.at(t, 0.05)
            self.play(FadeIn(ut[2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.42)
            self.play(FadeIn(ut[3], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.72)
            self.play(Write(tk), run_time=1.0)
        ns = VGroup(MathTex(r"N = \frac{N_A\,\rho}{A}", font_size=72, color=GOLD),
                    MathTex(r"\rho\ \text{in g/cm}^3 \Rightarrow N\ \text{in atoms/cm}^3 \quad \xrightarrow{\ \times 10^6\ } \quad \text{atoms/m}^3", font_size=42)).arrange(DOWN, buff=0.6)
        with self.say("sites") as t:
            self.clear()
            self.play(Write(ns[0]), run_time=1.2)
            self.at(t, 0.45)
            self.play(Write(ns[1]), run_time=1.6)

        mc = self.method_card(["T in kelvin", "kT, then Qv / kT", "exp(−Qv / kT) = the fraction", "number: multiply by N"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.1, 0.3, 0.55, 0.8)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1: lead fraction --------------------------------------------------------------------------------------
        def head(lbl, txt, given):
            h = self.ex_head(lbl, txt, x0=X0, y=2.55, w=W)
            g = T(given, 28, GOLD, BOLD)
            fitw(g, W)
            g.move_to([X0 + 0.3 + g.width / 2, 1.95, 0])
            return VGroup(h, g)

        h1 = head("EXAMPLE 1", "Lead at its melting point: fraction of empty sites?", "given:  T = 327 °C,   Qv = 0.55 eV/atom")
        l1 = self.math_lines([r"\text{1. } T = 327 + 273 = 600\ \text{K}",
                              r"\text{2. } kT = 8.62\times10^{-5} \times 600 = 0.0517\ \text{eV}",
                              r"\phantom{\text{2. }} \frac{Q_v}{kT} = \frac{0.55}{0.0517} = 10.63",
                              r"\text{3. } \frac{N_v}{N} = \exp(-10.63) \approx 2.4\times10^{-5}"], x0=X0 + 0.3, top=1.45, size=44, w=11.5, buff=0.35)
        r1 = T("≈ 1 empty site in 40 000", 30, GOLD, BOLD).next_to(l1[-1], RIGHT, buff=0.6)
        with self.say("pb1") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.run_lines(t, l1[:1], [0.75])
        with self.say("pb2") as t:
            self.run_lines(t, l1[1:], [0.02, 0.3, 0.55])
            self.play(Circumscribe(l1[-1], color=GOLD), run_time=0.8)
            self.at(t, 0.8)
            self.play(FadeIn(r1), run_time=0.6)

        # ---- example 2: iron number --------------------------------------------------------------------------------------
        h2 = head("EXAMPLE 2", "Iron: how many vacancies per m³?", "given:  T = 850 °C,   Qv = 1.08 eV/atom,   ρ = 7.65 g/cm³,   A = 55.85 g/mol")
        l2 = self.math_lines([r"N = \frac{6.022\times10^{23} \times 7.65}{55.85} = 8.25\times10^{22}\ \text{cm}^{-3} = 8.25\times10^{28}\ \text{m}^{-3}",
                              r"\text{1. } T = 850 + 273 = 1123\ \text{K}",
                              r"\text{2. } kT = 0.0968\ \text{eV} \qquad \frac{Q_v}{kT} = \frac{1.08}{0.0968} = 11.16",
                              r"\text{3. } \exp(-11.16) = 1.43\times10^{-5}",
                              r"\text{4. } N_v = 8.25\times10^{28} \times 1.43\times10^{-5} \approx 1.18\times10^{24}\ \text{m}^{-3}"],
                             x0=X0 + 0.3, top=1.45, size=40, w=12.0, buff=0.26)
        with self.say("fe1") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.run_lines(t, l2[:1], [0.45], run=1.4)
        with self.say("fe2") as t:
            self.run_lines(t, l2[1:], [0.02, 0.22, 0.48, 0.72])
            self.play(Circumscribe(l2[-1], color=GOLD), run_time=0.8)

        # ---- example 3: silver backwards --------------------------------------------------------------------------------------
        h3 = head("EXAMPLE 3", "Silver, backwards: find Qv", "given:  T = 800 °C,   Nv = 3.6 × 10²³ m⁻³,   ρ = 9.5 g/cm³,   A = 107.9 g/mol")
        tr = MathTex(r"\ln\frac{N_v}{N} = -\frac{Q_v}{kT} \quad\Rightarrow\quad Q_v = -kT\,\ln\frac{N_v}{N}", font_size=50, color=GOLD).move_to(UP * 0.4)
        trb = SurroundingRectangle(tr, color=GOLD, buff=0.2, corner_radius=0.1)
        l3 = self.math_lines([r"N = \frac{6.022\times10^{23} \times 9.5}{107.9} = 5.30\times10^{28}\ \text{m}^{-3}",
                              r"\frac{N_v}{N} = \frac{3.6\times10^{23}}{5.30\times10^{28}} = 6.79\times10^{-6} \qquad \ln(6.79\times10^{-6}) = -11.90",
                              r"T = 1073\ \text{K}, \quad kT = 0.0925\ \text{eV}",
                              r"Q_v = -0.0925 \times (-11.90) \approx 1.10\ \text{eV/atom}"],
                             x0=X0 + 0.3, top=0.5, size=40, w=12.0, buff=0.28)
        with self.say("ag1") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
            self.at(t, 0.6)
            self.play(Write(tr), Create(trb), run_time=1.6)
        with self.say("ag2") as t:
            self.play(VGroup(tr, trb).animate.scale(0.65).move_to(UP * 1.12), run_time=0.5)
            self.run_lines(t, l3[:2], [0.05, 0.55], run=1.2)
        with self.say("ag3") as t:
            self.run_lines(t, l3[2:], [0.02, 0.4], run=1.0)
            self.play(Circumscribe(l3[-1], color=GOLD), run_time=0.8)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  temperature in kelvin, always", 32, WHITE, BOLD),
                    T("2.  eV/atom → k,   J/mol → R   (never mix them)", 32, WHITE, BOLD),
                    T("3.  N in sites per m³: × 10⁶ from g/cm³", 32, WHITE, BOLD),
                    T("sanity check: the fraction is ≪ 1 (about 10⁻³ to 10⁻²⁰)", 28, GOLD, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.18, 0.42, 0.66)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.7)

        # ---- your turn ---------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A metal has Qv = 1.0 eV/atom.\nHow many times more vacancies at 1000 K than at 500 K?").move_to(UP * 1.6)
        hint = MathTex(r"\text{hint: } \frac{N_{v,1000}}{N_{v,500}} \ \ (N \text{ cancels})", font_size=44, color=GREY_A).move_to(DOWN * 0.2)
        pb = self.pause_badge().move_to(DOWN * 1.7)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(Write(hint), run_time=1.0)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\frac{N_{v,1000}}{N_{v,500}} = \exp\!\left[\frac{Q_v}{k}\left(\frac{1}{500} - \frac{1}{1000}\right)\right]",
                              r"\frac{Q_v}{k} = \frac{1.0}{8.62\times10^{-5}} = 11\,600\ \text{K} \qquad 11\,600 \times 0.001 = 11.6",
                              r"\exp(11.6) \approx 1.1\times10^{5}"], x0=-5.8, top=1.2, size=44, w=11.6, buff=0.4)
        lr = T("about 100 000 times more vacancies", 30, GOLD, BOLD).next_to(la[-1], RIGHT, buff=0.6)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), FadeOut(hint), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.3, 0.6], run=1.1)
            self.at(t, 0.75)
            self.play(FadeIn(lr), run_time=0.6)

        # ---- summary -----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\frac{N_v}{N} = \exp\!\left(-\frac{Q_v}{kT}\right) \qquad N = \frac{N_A\,\rho}{A}", font_size=56, color=GOLD),
                    T("T in kelvin  ·  eV with k, J/mol with R  ·  × 10⁶ for m⁻³", 30, WHITE, BOLD),
                    MathTex(r"\text{backwards: } Q_v = -kT\,\ln\frac{N_v}{N}", font_size=46)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.4)
            self.at(t, 0.3)
            self.play(FadeIn(sm[1]), run_time=0.7)
            self.at(t, 0.75)
            self.play(Write(sm[2]), run_time=1.0)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 3B", "#5DADE2", 28), T("Composition: wt% and at%", 60, WHITE, HEAVY),
                     T("converting alloy compositions, step by step", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

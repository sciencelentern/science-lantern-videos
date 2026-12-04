"""Metallurgy Lecture 12, Workshop 12B: corrosion rates and Faraday's law, step by step (16:9, narrated). Last workshop.

    cd manim/lectures
    manim L12b_corrosion_rates.py L12bCorrosionRates

Formulas (Callister ch. 17): CPR = K W / (rho A t), K = 87.6 for mm/yr (W in mg, rho in g/cm^3, A in cm^2, t in h);
  Faraday: m = I t M / (n F), F = 96 485 C/mol;  penetration rate = i M / (n F rho).
Numbers (checked with Python; 1 year = 3.156e7 s = 8766 h):
  Ex1  steel coupon, A = 100 cm^2, loses 2.5 g in 720 h, rho = 7.87: CPR = 87.6 x 2500 / (7.87 x 100 x 720) = 0.386 mm/yr
  Ex2  plate 800 in^2 = 5161 cm^2, 7.6 kg lost, CPR = 4 mm/yr, rho = 7.9: t = 87.6 x 7.6e6 / (7.9 x 5161 x 4) = 4082 h = 0.47 yr
  Ex3  zinc anode, 2 A for 1 year: m = 2 x 3.156e7 x 65.38 / (2 x 96 485) = 21.4 kg
  Ex4  iron, i = 1e-5 A/cm^2: rate = 1e-5 x 55.85 / (2 x 96 485 x 7.87) = 3.68e-10 cm/s = 0.116 mm/yr
  Try  magnesium anode, 0.5 A for half a year: m = 0.5 x 1.578e7 x 24.31 / (2 x 96 485) = 0.99 kg
"""
from met_workshop import *

N = {
    "intro": "This is the last workshop of the series. In lecture twelve, we learned which metal corrodes. Now: how fast? We'll "
             "calculate corrosion penetration rates from weight loss, the life of a plate, and the mass a current dissolves, "
             "with Faraday's law. Step by step.",
    "map": "This is workshop twelve B, the second, and final, workshop.",
    "tools": "The toolbox. The corrosion penetration rate: C P R equals K W over rho A t. With W in milligrams, rho in grams per "
             "cubic centimetre, A in square centimetres, and t in hours, K is eighty-seven point six, and C P R comes out in "
             "millimetres per year. Faraday's law: the mass dissolved equals I t M over n F. And from a current density, the "
             "penetration rate is i M over n F rho.",
    "method": "The method. Step one: convert to the units the formula wants: milligrams, square centimetres, hours, or "
              "seconds for Faraday. Step two: plug in. Step three: convert the answer to something meaningful, like "
              "millimetres per year, or kilograms per year. Step four: sanity check: steel in seawater loses about a tenth of "
              "a millimetre a year, not metres.",
    "e1a": "Example one. A steel test coupon, with a surface area of one hundred square centimetres, loses two point five "
           "grams in thirty days. Its density is seven point eight seven. Find the corrosion penetration rate.",
    "e1b": "Units first. W is two thousand five hundred milligrams. Thirty days is seven hundred twenty hours. C P R equals "
           "eighty-seven point six times two thousand five hundred, over seven point eight seven times one hundred times seven "
           "twenty. That's zero point three eight six millimetres per year.",
    "e2a": "Example two. A corroded steel plate is found on a sunken vessel. Its original area was eight hundred square inches, "
           "and about seven point six kilograms has corroded away. If the C P R in seawater is four millimetres per year, how "
           "long was it submerged? Density: seven point nine.",
    "e2b": "Convert the area: eight hundred times six point four five two: five thousand one hundred sixty-one square "
           "centimetres. W is seven point six times ten to the six milligrams. Rearranged, t equals K W over rho A C P R. "
           "That's about four thousand and eighty hours: zero point four seven years. Just under six months.",
    "e3a": "Example three. A zinc anode protecting a ship carries an average current of two amps. How much zinc dissolves in "
           "one year? Zinc: molar mass sixty-five point three eight, and n equals two.",
    "e3b": "One year is three point one five six times ten to the seven seconds. m equals I t M over n F: two times three point "
           "one five six times ten to the seven, times sixty-five point three eight, over two times ninety-six thousand four "
           "hundred eighty-five. That's twenty-one thousand four hundred grams: twenty-one point four kilograms of zinc, each "
           "year.",
    "e4a": "Example four. Iron corrodes at a current density of ten to the minus five amps per square centimetre. What's the "
           "penetration rate in millimetres per year?",
    "e4b": "Rate equals i M over n F rho: ten to the minus five times fifty-five point eight five, over two times ninety-six "
           "thousand four hundred eighty-five times seven point eight seven. That's three point six eight times ten to the "
           "minus ten centimetres per second. Times the seconds in a year: zero point zero one one six centimetres: about "
           "zero point one two millimetres per year.",
    "traps": "Exam traps. One: in C P R, W in milligrams and t in hours, or K changes. Two: in Faraday, time in seconds. Three: "
             "n is the charge of the ion: two for zinc, iron and magnesium, three for aluminium. Four: count the area that is "
             "actually exposed.",
    "try_q": "Your turn. A magnesium anode on a buried pipe carries half an amp for six months. How much magnesium dissolves? "
             "Molar mass twenty-four point three one, n equals two. Pause the video.",
    "try_a": "Six months is one point five seven eight times ten to the seven seconds. m equals zero point five times one point "
             "five seven eight times ten to the seven times twenty-four point three one, over two times ninety-six thousand "
             "four hundred eighty-five. About nine hundred ninety grams: one kilogram of magnesium.",
    "summary": "Let's summarise. C P R equals eighty-seven point six W over rho A t, in millimetres per year, with milligrams and "
               "hours. Faraday: mass equals I t M over n F, with seconds. And penetration from current density: i M over n F "
               "rho.",
    "next": "And that's it. You've completed the whole metallurgy and materials science series: twelve lectures, and their "
            "step-by-step workshops. Thank you for learning with us. This is The Science Lantern.",
}
CAPS = {
    "tools": "CPR = KW/(ρAt),  K = 87.6 (mm/yr; mg, g/cm³, cm², h).   m = ItM/(nF).   rate = iM/(nFρ).",
    "e1b": "CPR = 87.6 × 2500 / (7.87 × 100 × 720) = 0.386 mm/yr.",
    "e2b": "A = 800 × 6.452 = 5161 cm².  t = 87.6 × 7.6 × 10⁶ / (7.9 × 5161 × 4) ≈ 4080 h ≈ 0.47 yr.",
    "e3b": "m = 2 × 3.156 × 10⁷ × 65.38 / (2 × 96 485) ≈ 21 400 g = 21.4 kg per year.",
    "e4b": "rate = 10⁻⁵ × 55.85 / (2 × 96 485 × 7.87) = 3.68 × 10⁻¹⁰ cm/s ≈ 0.12 mm/yr.",
    "try_q": "Mg anode, I = 0.5 A, t = 6 months, M = 24.31 g/mol, n = 2:  mass?",
    "try_a": "m = 0.5 × 1.578 × 10⁷ × 24.31 / (2 × 96 485) ≈ 990 g ≈ 1 kg.",
}

X0, W = -6.2, 12.4
CR = "#EC7063"


class L12bCorrosionRates(Workshop):
    NUM, LETTER = 12, "B"
    TITLE, SUBTITLE = "Corrosion Rates & Faraday's Law", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 17",
               "ASTM G31, Standard Guide for Laboratory Immersion Corrosion Testing of Metals",
               "M.G. Fontana, Corrosion Engineering, 3rd ed., McGraw-Hill (1986)"]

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

        tb = VGroup(MathTex(r"\text{CPR} = \frac{K\,W}{\rho\,A\,t}", font_size=54, color=GOLD),
                    T("K = 87.6 → mm/yr   (W mg,  ρ g/cm³,  A cm²,  t h)", 26, WHITE, BOLD),
                    MathTex(r"m = \frac{I\,t\,M}{n\,F} \qquad F = 96\,485\ \text{C/mol}", font_size=50, color=GOLD),
                    MathTex(r"\text{penetration rate} = \frac{i\,M}{n\,F\,\rho}", font_size=48)).arrange(DOWN, buff=0.42).move_to(DOWN * 0.05)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.15, 0.6, 0.8)):
                self.at(t, f)
                self.play(Write(tb[k]) if k != 1 else FadeIn(tb[k]), run_time=1.0)

        mc = self.method_card(["convert units first", "plug in", "convert: mm/yr, kg/yr", "sanity check"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(2, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.4, 0.5, 0.7)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- examples ---------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Penetration rate from a weight-loss test", "given:  A = 100 cm²,  2.5 g lost in 30 days,  ρ = 7.87 g/cm³")
        cp = VGroup(Rectangle(width=2.0, height=1.4, fill_color="#AEB6BF", fill_opacity=1, stroke_color=WHITE, stroke_width=2),
                    *[Dot(np.array([x, y, 0]), radius=0.06, color="#A04000") for x, y in ((-0.6, 0.3), (0.2, -0.4), (0.7, 0.4), (-0.2, 0.1), (0.5, -0.1))]).move_to(LEFT * 5.0 + DOWN * 0.3)
        cpl = T("test coupon", 20, GREY_A, BOLD).next_to(cp, DOWN, buff=0.15)
        l1 = self.math_lines([r"W = 2.5\ \text{g} = 2500\ \text{mg}, \quad t = 30 \times 24 = 720\ \text{h}",
                              r"\text{CPR} = \frac{87.6 \times 2500}{7.87 \times 100 \times 720}",
                              r"\text{CPR} \approx 0.386\ \text{mm/yr}"], x0=-3.2, top=1.25, size=44, w=9.2, buff=0.5)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(3, "Worked examples")
            self.play(FadeIn(h1), run_time=0.8)
            self.play(FadeIn(cp), FadeIn(cpl), run_time=0.6)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.35, 0.8], run=1.1)

        h2 = self.head("EXAMPLE 2", "How long was the plate under the sea?", "given:  A = 800 in²,  7.6 kg lost,  CPR = 4 mm/yr,  ρ = 7.9 g/cm³")
        l2 = self.math_lines([r"A = 800 \times 6.452 = 5161\ \text{cm}^2, \quad W = 7.6 \times 10^{6}\ \text{mg}",
                              r"t = \frac{K\,W}{\rho\,A\,\text{CPR}} = \frac{87.6 \times 7.6 \times 10^{6}}{7.9 \times 5161 \times 4}",
                              r"t \approx 4080\ \text{h} \approx 0.47\ \text{yr} \ (\text{under 6 months})"], x0=-5.4, top=1.25, size=44, w=11.0, buff=0.5)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.4, 0.75], run=1.1)

        h3 = self.head("EXAMPLE 3", "Zinc consumed by a sacrificial anode", "given:  I = 2 A,  t = 1 year,  M = 65.38 g/mol,  n = 2")
        l3 = self.math_lines([r"t = 1\ \text{yr} = 3.156 \times 10^{7}\ \text{s}",
                              r"m = \frac{I\,t\,M}{n\,F} = \frac{2 \times 3.156 \times 10^{7} \times 65.38}{2 \times 96\,485}",
                              r"m \approx 21\,400\ \text{g} = 21.4\ \text{kg per year}"], x0=-4.8, top=1.25, size=46, w=10.0, buff=0.5)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.2, 0.75], run=1.1)

        h4 = self.head("EXAMPLE 4", "From current density to mm per year", "given:  iron,  i = 1 × 10⁻⁵ A/cm²,  M = 55.85 g/mol,  n = 2,  ρ = 7.87 g/cm³")
        l4 = self.math_lines([r"\text{rate} = \frac{i\,M}{n\,F\,\rho} = \frac{10^{-5} \times 55.85}{2 \times 96\,485 \times 7.87}",
                              r"\text{rate} = 3.68 \times 10^{-10}\ \text{cm/s}",
                              r"\times\, 3.156 \times 10^{7}\ \text{s/yr} = 0.0116\ \text{cm/yr} \approx 0.12\ \text{mm/yr}"], x0=-5.4, top=1.25, size=44, w=11.0, buff=0.5)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.5, 0.72], run=1.1)

        # ---- traps --------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", CR, 26, WHITE),
                    T("1.  CPR with K = 87.6: W in mg, t in hours", 30, WHITE, BOLD),
                    T("2.  Faraday: time in seconds", 30, WHITE, BOLD),
                    T("3.  n = ion charge: Zn, Fe, Mg = 2;  Al = 3", 30, WHITE, BOLD),
                    T("4.  use the area actually exposed", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(4, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.48, 0.78)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn ------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A Mg anode on a buried pipe carries 0.5 A for 6 months.\nM = 24.31 g/mol, n = 2. How much Mg dissolves?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(5, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"t = 0.5\ \text{yr} = 1.578 \times 10^{7}\ \text{s}",
                              r"m = \frac{0.5 \times 1.578 \times 10^{7} \times 24.31}{2 \times 96\,485} \approx 990\ \text{g} \approx 1\ \text{kg}"], x0=-4.8, top=1.0, size=46, w=10.0, buff=0.5)
        la[1].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.35], run=1.1)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\text{CPR} = \frac{87.6\,W}{\rho A t} \qquad m = \frac{I t M}{n F} \qquad \text{rate} = \frac{i M}{n F \rho}", font_size=48, color=GOLD),
                    T("CPR: mg, g/cm³, cm², h → mm/yr", 28, WHITE, HEAVY),
                    T("Faraday: seconds", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(6, "Summary")
            self.play(Write(sm[0]), run_time=1.6)
            self.at(t, 0.4)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.7)
            self.play(FadeIn(sm[2]), run_time=0.5)

        fin = VGroup(T("SERIES COMPLETE", 28, GOLD, HEAVY), T("12 lectures + step-by-step workshops", 34, WHITE, BOLD),
                     T("Thank you for learning with us", 52, WHITE, HEAVY)).arrange(DOWN, buff=0.45)
        fitw(fin, 12.6)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in fin], lag_ratio=0.3), run_time=rt(t.duration * 0.5))

        self.outro()

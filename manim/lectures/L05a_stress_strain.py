"""Metallurgy Lecture 05, Workshop 5A: stress, strain, Hooke's law and Poisson's ratio, step by step (16:9, narrated).

    cd manim/lectures
    manim L05a_stress_strain.py L05aStressStrain

Numbers (checked with Python):
  Ex1  Al rod d = 12 mm, F = 15 kN, l0 = 250 mm, E = 69 GPa, sy = 275 MPa: A0 = 113.1 mm2, s = 132.6 MPa (elastic),
       eps = 1.92e-3, dl = 0.48 mm
  Ex2  brass d = 10 mm, dd = -2.5e-3 mm, nu = 0.34, E = 97 GPa: eps_x = -2.5e-4, eps_z = 7.35e-4, s = 71.3 MPa, F = 5.6 kN
  Ex3  steel sy = 400 MPa, N = 2, F = 50 kN: sw = 200 MPa, A = 250 mm2, d = 17.8 mm -> 18 mm
  Try  Ti rod d = 8 mm, l0 = 400 mm, F = 10 kN, E = 107 GPa: A0 = 50.3 mm2, s = 199 MPa, dl = 0.74 mm
"""
from met_workshop import *

N = {
    "intro": "In lecture five, we met stress, strain, Hooke's law and Poisson's ratio. Exam questions on them are short, "
             "but full of unit traps. In this workshop, we'll solve them step by step: forwards, sideways, and backwards, "
             "to design a part.",
    "map": "This is workshop five A, the first of two workshops for lecture five.",
    "tools": "Here's the toolbox. Stress is force over the original area. For a round bar, the area is pi d squared over "
             "four. Strain is the change in length over the original length. In the elastic region, stress equals E "
             "times strain. And sideways, the diameter shrinks by Poisson's ratio times the axial strain.",
    "units": "Now the trick that makes everything easy: work in newtons and millimetres. Newtons per square millimetre are "
             "exactly megapascals. So convert kilonewtons to newtons, and gigapascals to megapascals, by multiplying by a "
             "thousand. Then all the numbers fit together.",
    "method": "The method. Step one: the area, A zero equals pi d squared over four. Step two: the stress, F over A zero, "
              "and check that it's below the yield strength, otherwise Hooke's law doesn't apply. Step three: the strain, "
              "sigma over E. Step four: the elongation, strain times l zero.",
    "e1a": "Example one. An aluminium rod, twelve millimetres in diameter and two hundred and fifty millimetres long, "
           "carries fifteen kilonewtons. E is sixty-nine gigapascals, and the yield strength is two hundred and "
           "seventy-five megapascals. How much does it stretch?",
    "e1b": "Step one: pi times twelve squared, over four: one hundred and thirteen point one square millimetres. Step two: "
           "fifteen thousand newtons over one hundred and thirteen point one: one hundred and thirty-two point six "
           "megapascals. That's below two seventy-five, so it's elastic, and Hooke's law applies.",
    "e1c": "Step three: strain equals one thirty-two point six over sixty-nine thousand: one point nine two times ten to "
           "the minus three. Step four: times two hundred and fifty millimetres: zero point four eight millimetres.",
    "e2a": "Example two uses Poisson's ratio. A brass cylinder, ten millimetres in diameter, is pulled along its axis. What "
           "force reduces its diameter by two point five thousandths of a millimetre, elastically? Poisson's ratio is "
           "zero point three four, and E is ninety-seven gigapascals.",
    "e2b": "We go backwards. The lateral strain is the change in diameter over the diameter: minus two point five times ten "
           "to the minus four. Poisson's ratio gives the axial strain: two point five times ten to the minus four over "
           "zero point three four: seven point three five times ten to the minus four. Positive: it stretches.",
    "e2c": "Then Hooke: the stress is ninety-seven thousand times seven point three five times ten to the minus four: "
           "seventy-one point three megapascals. And the force is stress times area: seventy-one point three times "
           "seventy-eight point five: about five thousand six hundred newtons.",
    "e3a": "Example three is a design question. A steel bar with a yield strength of four hundred megapascals must carry "
           "fifty kilonewtons, with a safety factor of two. What's the minimum diameter?",
    "e3b": "First, the working stress: four hundred over two, two hundred megapascals. The area needed is the force over "
           "the working stress: fifty thousand over two hundred, two hundred and fifty square millimetres. Then d is the "
           "square root of four A over pi: seventeen point eight millimetres. In practice we round up: eighteen "
           "millimetres. Always round up in design, never down.",
    "traps": "Exam traps. One: diameter, not radius: pi d squared over four, or pi r squared, but don't mix them. Two: "
             "kilonewtons to newtons, gigapascals to megapascals. Three: check that the stress is below the yield "
             "strength before using Hooke's law. Four: the lateral strain is negative when you pull.",
    "try_q": "Your turn. A titanium alloy rod, eight millimetres in diameter and four hundred millimetres long, carries ten "
             "kilonewtons. E is one hundred and seven gigapascals, and it stays elastic. Find the stress, and the "
             "elongation. Pause the video.",
    "try_a": "The area is pi times eight squared over four: fifty point three square millimetres. The stress: ten thousand "
             "over fifty point three, one hundred and ninety-nine megapascals. The strain: one ninety-nine over one "
             "hundred and seven thousand, one point eight six times ten to the minus three. Times four hundred "
             "millimetres: zero point seven four millimetres.",
    "summary": "Let's summarise. Newtons and millimetres give megapascals. Area, stress, strain, elongation. Check that you "
               "are below yield. Poisson's ratio links sideways and axial strain. And in design, divide the yield "
               "strength by the safety factor, then round the size up.",
    "next": "In workshop five B, we'll read a real stress-strain curve, step by step: modulus, yield strength by the offset "
            "method, tensile strength, ductility and toughness. This is The Science Lantern.",
}
CAPS = {
    "tools": "σ = F/A0, A0 = πd²/4.  ε = Δl/l0.  σ = Eε (elastic).  ε_lat = −ν ε_axial,  Δd = ε_lat d0.",
    "units": "N and mm → N/mm² = MPa.  1 kN = 1000 N.  1 GPa = 1000 MPa.",
    "e1b": "A0 = π × 12²/4 = 113.1 mm². σ = 15 000 / 113.1 = 132.6 MPa < 275 MPa → elastic.",
    "e1c": "ε = 132.6 / 69 000 = 1.92×10⁻³. Δl = 1.92×10⁻³ × 250 mm = 0.48 mm.",
    "e2b": "ε_x = −2.5×10⁻³ / 10 = −2.5×10⁻⁴. ε_z = −ε_x / ν = 2.5×10⁻⁴ / 0.34 = 7.35×10⁻⁴.",
    "e2c": "σ = 97 000 × 7.35×10⁻⁴ = 71.3 MPa. F = σ A0 = 71.3 × 78.5 ≈ 5600 N.",
    "e3b": "σw = 400/2 = 200 MPa. A = 50 000/200 = 250 mm². d = √(4A/π) = 17.8 mm → 18 mm.",
    "try_q": "Ti rod: d = 8 mm, l0 = 400 mm, F = 10 kN, E = 107 GPa. Find σ and Δl.",
    "try_a": "A0 = 50.3 mm². σ = 199 MPa. ε = 1.86×10⁻³. Δl = 0.74 mm.",
}

X0, W = -6.2, 12.4
STEEL = "#AEB6BF"


class L05aStressStrain(Workshop):
    NUM, LETTER = 5, "A"
    TITLE, SUBTITLE = "Stress, Strain, Hooke & Poisson", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 6",
               "R.C. Hibbeler, Mechanics of Materials, 10th ed., Pearson (2017), ch. 1-3",
               "Moduli and Poisson's ratios: Callister Table 6.1"]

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

    def rod(self, d_label, l_label, c=LEFT * 4.6 + DOWN * 0.6, h=2.8, w=0.9):
        r = Rectangle(width=w, height=h, fill_color=STEEL, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(c)
        fu = Arrow(r.get_top(), r.get_top() + UP * 0.6, buff=0, color=GOLD, stroke_width=7, max_tip_length_to_length_ratio=0.35)
        fd = Arrow(r.get_bottom(), r.get_bottom() + DOWN * 0.6, buff=0, color=GOLD, stroke_width=7, max_tip_length_to_length_ratio=0.35)
        dd = DoubleArrow(r.get_left(), r.get_right(), buff=0, color=BLACK, stroke_width=3, tip_length=0.14).shift(DOWN * 0.2)
        dl = T(d_label, 20, WHITE, BOLD).next_to(r, RIGHT, buff=0.15).shift(DOWN * 0.2)
        lb = T(l_label, 20, GREY_A, BOLD).next_to(r, LEFT, buff=0.15)
        return VGroup(r, fu, fd, dd, dl, lb)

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

        tb = VGroup(MathTex(r"\sigma = \frac{F}{A_0}, \qquad A_0 = \frac{\pi d^2}{4}", font_size=54),
                    MathTex(r"\varepsilon = \frac{\Delta l}{l_0}", font_size=54),
                    MathTex(r"\sigma = E\,\varepsilon \quad (\text{elastic})", font_size=54, color=GOLD),
                    MathTex(r"\varepsilon_{\text{lat}} = -\nu\, \varepsilon_{\text{axial}}, \qquad \Delta d = \varepsilon_{\text{lat}}\, d_0", font_size=50)
                    ).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.35, 0.55, 0.75)):
                self.at(t, f)
                self.play(Write(tb[k]), run_time=1.0)

        ut = self.table(["quantity", "use", "because"], [["force", "N   (kN × 1000)", "N / mm² = MPa"], ["length, area", "mm, mm²", "same"],
                                                       ["E", "MPa   (GPa × 1000)", "σ = Eε in MPa"]], [3.2, 4.4, 4.0], size=30).move_to(UP * 0.3)
        big = MathTex(r"1\ \frac{\text{N}}{\text{mm}^2} = 1\ \text{MPa}", font_size=60, color=GOLD).move_to(DOWN * 1.9)
        with self.say("units") as t:
            self.clear()
            self.set_chapter(2, "Units: N and mm")
            self.play(Write(big), run_time=1.0)
            self.play(FadeIn(ut[0]), Create(ut[1]), run_time=0.5)
            for k, f in enumerate((0.4, 0.55, 0.7)):
                self.at(t, f)
                self.play(FadeIn(ut[2 + k], shift=RIGHT * 0.2), run_time=0.5)

        mc = self.method_card(["A0 = π d² / 4", "σ = F / A0   (check σ < σy)", "ε = σ / E", "Δl = ε × l0"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.25, 0.62, 0.8)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Aluminium rod: how much does it stretch?", "given:  d = 12 mm,  l0 = 250 mm,  F = 15 kN,  E = 69 GPa,  σy = 275 MPa")
        r1 = self.rod("12 mm", "250 mm")
        l1 = self.math_lines([r"\text{1. } A_0 = \frac{\pi \times 12^2}{4} = 113.1\ \text{mm}^2",
                              r"\text{2. } \sigma = \frac{15\,000}{113.1} = 132.6\ \text{MPa} < 275 \ \checkmark",
                              r"\text{3. } \varepsilon = \frac{132.6}{69\,000} = 1.92\times10^{-3}",
                              r"\text{4. } \Delta l = 1.92\times10^{-3} \times 250 = 0.48\ \text{mm}"], x0=-3.2, top=1.45, size=42, w=9.6, buff=0.32)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.5)
            self.play(FadeIn(r1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:2], [0.02, 0.45], run=1.2)
        with self.say("e1c") as t:
            self.run_lines(t, l1[2:], [0.02, 0.6], run=1.1)
            self.play(Circumscribe(l1[3], color=GOLD), run_time=0.8)

        # ---- example 2 ------------------------------------------------------------------------------------------------
        h2 = self.head("EXAMPLE 2", "Brass: what force shrinks the diameter?", "given:  d0 = 10 mm,  Δd = −2.5 × 10⁻³ mm,  ν = 0.34,  E = 97 GPa")
        r2 = self.rod("10 mm", "pulled")
        sq = VGroup(Arrow(r2[0].get_right() + RIGHT * 0.45, r2[0].get_right() + RIGHT * 0.05, buff=0, color=BLUE_M, stroke_width=5, max_tip_length_to_length_ratio=0.4),
                    Arrow(r2[0].get_left() + LEFT * 0.45, r2[0].get_left() + LEFT * 0.05, buff=0, color=BLUE_M, stroke_width=5, max_tip_length_to_length_ratio=0.4)).shift(UP * 0.6)
        l2 = self.math_lines([r"\varepsilon_x = \frac{\Delta d}{d_0} = \frac{-2.5\times10^{-3}}{10} = -2.5\times10^{-4}",
                              r"\varepsilon_z = -\frac{\varepsilon_x}{\nu} = \frac{2.5\times10^{-4}}{0.34} = 7.35\times10^{-4}",
                              r"\sigma = E\,\varepsilon_z = 97\,000 \times 7.35\times10^{-4} = 71.3\ \text{MPa}",
                              r"F = \sigma A_0 = 71.3 \times 78.5 \approx 5600\ \text{N}"], x0=-3.2, top=1.45, size=42, w=9.6, buff=0.32)
        l2[3].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
            self.at(t, 0.45)
            self.play(FadeIn(r2), FadeIn(sq), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2[:2], [0.02, 0.45], run=1.3)
        with self.say("e2c") as t:
            self.run_lines(t, l2[2:], [0.02, 0.6], run=1.2)
            self.play(Circumscribe(l2[3], color=GOLD), run_time=0.8)

        # ---- example 3: design --------------------------------------------------------------------------------------------
        h3 = self.head("EXAMPLE 3", "Design: minimum diameter", "given:  σy = 400 MPa,  safety factor N = 2,  F = 50 kN")
        l3 = self.math_lines([r"\sigma_w = \frac{\sigma_y}{N} = \frac{400}{2} = 200\ \text{MPa}",
                              r"A = \frac{F}{\sigma_w} = \frac{50\,000}{200} = 250\ \text{mm}^2",
                              r"d = \sqrt{\frac{4A}{\pi}} = \sqrt{\frac{4 \times 250}{\pi}} = 17.8\ \text{mm}",
                              r"\Rightarrow\ d = 18\ \text{mm} \quad (\text{round up})"], x0=X0 + 0.3, top=1.45, size=44, w=12.0, buff=0.32)
        l3[3].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.25, 0.5, 0.75], run=1.0)
            self.play(Circumscribe(l3[3], color=GOLD), run_time=0.8)

        # ---- traps ----------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  π d² / 4  or  π r²: never π d²", 32, WHITE, BOLD),
                    T("2.  kN → N,  GPa → MPa", 32, WHITE, BOLD),
                    T("3.  check σ < σy before using σ = Eε", 32, WHITE, BOLD),
                    T("4.  pulling: the lateral strain is negative", 32, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.35, 0.55, 0.78)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Titanium rod: d = 8 mm, l0 = 400 mm, F = 10 kN, E = 107 GPa (elastic).\nFind the stress and the elongation.").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"A_0 = \frac{\pi \times 8^2}{4} = 50.3\ \text{mm}^2, \qquad \sigma = \frac{10\,000}{50.3} = 199\ \text{MPa}",
                              r"\varepsilon = \frac{199}{107\,000} = 1.86\times10^{-3}",
                              r"\Delta l = 1.86\times10^{-3} \times 400 = 0.74\ \text{mm}"], x0=-5.8, top=1.2, size=44, w=11.6, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.5, 0.78], run=1.1)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(T("N and mm  →  MPa", 34, GOLD, HEAVY),
                    MathTex(r"A_0 \to \sigma = \frac{F}{A_0} \to \varepsilon = \frac{\sigma}{E} \to \Delta l = \varepsilon\, l_0", font_size=52),
                    MathTex(r"\varepsilon_{\text{lat}} = -\nu\,\varepsilon_{\text{axial}} \qquad \sigma_w = \frac{\sigma_y}{N}", font_size=50)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), run_time=0.6)
            self.play(Write(sm[1]), run_time=1.4)
            self.at(t, 0.55)
            self.play(Write(sm[2]), run_time=1.2)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 5B", "#5DADE2", 28), T("Reading a stress-strain curve", 56, WHITE, HEAVY),
                     T("yield, tensile strength, ductility, toughness", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

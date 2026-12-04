"""Metallurgy Lecture 11, Workshop 11A: fracture toughness calculations, step by step (16:9, narrated).

    cd manim/lectures
    manim L11a_fracture_toughness.py L11aFractureToughness

Data (Callister Table 8.1, typical): Al 7075-T651 KIc = 24 MPa sqrt m; 4340 steel tempered at 260 C: KIc = 50 MPa sqrt m,
  yield strength 1640 MPa; Ti-6Al-4V KIc = 55 MPa sqrt m; soda-lime glass KIc = 0.75 MPa sqrt m.
Numbers (checked with Python):
  Ex1  internal crack 0.4 mm long (a = 0.2 mm), rho = 0.001 mm, sigma0 = 120 MPa: sigma_m = 240 sqrt(200) = 3394 MPa
  Ex2  Al 7075, surface crack a = 2 mm, Y = 1.1: sqrt(pi a) = 0.0793 -> sigma_c = 24 / (1.1 x 0.0793) = 275 MPa
  Ex3  4340, sigma = 820 MPa (half of yield), Y = 1: a_c = (1/pi)(50/820)^2 = 1.18e-3 m = 1.18 mm
  Ex4  sigma = 500 MPa, a = 3 mm, Y = 1: K = 500 x 0.0971 = 48.5 MPa sqrt m -> Al no; 4340 SF 1.03 (marginal); Ti SF 1.13
  Ex5  plane strain: B >= 2.5 (KIc/sigma_y)^2 = 2.5 (50/1640)^2 = 2.3e-3 m = 2.3 mm
  Try  glass, surface crack a = 50 um, Y = 1.1: sqrt(pi a) = 0.01253 -> sigma_c = 54 MPa
"""
from met_workshop import *

N = {
    "intro": "In lecture eleven, we saw that cracks control fracture, through the fracture toughness, K I c. In this "
             "workshop we use it like engineers do: to find the stress a cracked part can carry, the largest crack it can "
             "tolerate, and the right material. Step by step.",
    "map": "This is workshop eleven A, the first of two workshops for lecture eleven.",
    "tools": "The toolbox. The stress at a crack tip: sigma m equals two sigma naught root a over rho t. The stress "
             "intensity: K equals Y sigma root pi a. Fracture happens when K reaches K I c. Rearranged, that gives the "
             "critical stress, and the critical crack size. And for a valid plane strain K I c, the thickness must be at "
             "least two point five times K I c over the yield strength, squared.",
    "geom": "One definition causes more mistakes than any other: a. For a crack at the surface, a is the full crack depth. "
            "For a crack inside the material, a is half the crack length. Always draw the crack first.",
    "method": "The method. Step one: identify the crack, and find a, in metres. Step two: pick the formula: K, sigma c or a "
              "c. Step three: keep units consistent: mega pascals, metres, and mega pascal root metres. Step four: compare, "
              "and state a safety factor.",
    "e1a": "Example one. A plate carries a stress of one hundred twenty mega pascals. Inside it is a crack zero point four "
           "millimetres long, with a tip radius of one micrometre. What is the stress at the crack tip?",
    "e1b": "The crack is internal, so a is half the length: zero point two millimetres. The tip radius is zero point zero "
           "zero one millimetres. a over rho is two hundred. Its square root is fourteen point one four. So sigma m equals "
           "two times one hundred twenty times fourteen point one four: about three thousand four hundred mega pascals. "
           "Twenty-eight times the applied stress.",
    "e2a": "Example two. An aluminium 7075 plate, K I c twenty-four, has a surface crack two millimetres deep. Y is one point "
           "one. What stress will break it?",
    "e2b": "First, root pi a, with a in metres: root of pi times zero point zero zero two: zero point zero seven nine three. "
           "Then sigma c equals twenty-four, over one point one times zero point zero seven nine three. About two hundred "
           "seventy-five mega pascals.",
    "e3a": "Example three. A 4340 steel part works at half its yield strength: eight hundred twenty mega pascals. K I c is "
           "fifty, Y is one. What's the largest crack it can tolerate? And can an inspection that detects cracks of one "
           "point five millimetres keep it safe?",
    "e3b": "A c equals one over pi, times fifty over eight hundred twenty, squared. That's one point one eight times ten to "
           "the minus three metres: one point one eight millimetres. The inspection only finds cracks bigger than one point "
           "five. A crack of one point three would be missed, and would break the part. Not safe.",
    "e4a": "Example four. Material selection. A part will carry five hundred mega pascals, and may contain cracks up to "
           "three millimetres deep, with Y equal to one. Which material: aluminium 7075, 4340 steel, or titanium six four?",
    "e4b": "Compute the applied K: five hundred times root pi times zero point zero zero three: forty-eight point five mega "
           "pascal root metres. Aluminium, at twenty-four: fails. Steel, at fifty: a safety factor of only one point zero "
           "three. Too close. Titanium, at fifty-five: one point one three. The best of the three, though a designer would "
           "still want a bigger margin, or a smaller crack.",
    "e5a": "Example five. To measure a valid plane strain K I c for this 4340 steel, how thick must the test specimen be? "
           "Yield strength: sixteen hundred forty mega pascals.",
    "e5b": "B must be at least two point five times fifty over sixteen forty, squared. That's two point three times ten to "
           "the minus three metres: two point three millimetres. Thinner specimens give a higher, non-conservative value.",
    "traps": "Exam traps. One: internal crack, a is half the length. Two: a in metres, not millimetres, inside the root. "
             "Three: square the whole bracket in a c. Four: K I c is a material property; K is what the load applies.",
    "try_q": "Your turn. A glass plate, K I c zero point seven five, has a surface scratch fifty micrometres deep. Y is one "
             "point one. What tensile stress breaks it? Pause the video.",
    "try_a": "Root pi a: root of pi times fifty times ten to the minus six: zero point zero one two five. Sigma c equals zero "
             "point seven five, over one point one times zero point zero one two five: about fifty-four mega pascals. A "
             "tiny scratch, and glass is weak.",
    "summary": "Let's summarise. K equals Y sigma root pi a. The critical stress is K I c over Y root pi a. The critical "
               "crack is one over pi, times K I c over Y sigma, squared. Internal cracks: use half the length. And always "
               "compare with a safety factor.",
    "next": "In workshop eleven B, we calculate fatigue stresses, shaft sizes and creep lives, with the Larson-Miller "
            "parameter. This is The Science Lantern.",
}
CAPS = {
    "tools": "σm = 2σ0√(a/ρt).   K = Yσ√(πa).   σc = KIc/(Y√(πa)).   ac = (1/π)(KIc/Yσ)².   B ≥ 2.5(KIc/σy)².",
    "e1b": "a = 0.2 mm (internal).  σm = 2 × 120 × √200 = 240 × 14.14 ≈ 3394 MPa.",
    "e2b": "√(π × 0.002) = 0.0793.   σc = 24 / (1.1 × 0.0793) ≈ 275 MPa.",
    "e3b": "ac = (1/π)(50/820)² = 1.18 × 10⁻³ m = 1.18 mm  <  1.5 mm detection limit → not safe.",
    "e4b": "K = 500 × √(π × 0.003) = 48.5 MPa√m.  Al 24: fails.  4340: SF 1.03.  Ti-6Al-4V: SF 1.13.",
    "e5b": "B ≥ 2.5 (50/1640)² = 2.3 × 10⁻³ m = 2.3 mm.",
    "try_q": "Glass, KIc = 0.75 MPa√m, surface crack a = 50 µm, Y = 1.1:  σc?",
    "try_a": "√(π × 50 × 10⁻⁶) = 0.0125.   σc = 0.75 / (1.1 × 0.0125) ≈ 54 MPa.",
}

X0, W = -6.2, 12.4
CR = "#EC7063"


class L11aFractureToughness(Workshop):
    NUM, LETTER = 11, "A"
    TITLE, SUBTITLE = "Fracture Toughness Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 8, Table 8.1",
               "T.L. Anderson, Fracture Mechanics: Fundamentals and Applications, 4th ed., CRC Press (2017)",
               "ASTM E399, Standard Test Method for Linear-Elastic Plane-Strain Fracture Toughness of Metallic Materials"]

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
            self.play(Indicate(wm[1][0], color=GOLD, scale_factor=1.04), run_time=1.0)

        tb = VGroup(MathTex(r"\sigma_m = 2\,\sigma_0\sqrt{\frac{a}{\rho_t}}", font_size=46),
                    MathTex(r"K = Y\,\sigma\sqrt{\pi a}\qquad \text{fracture when } K = K_{Ic}", font_size=46, color=GOLD),
                    MathTex(r"\sigma_c = \frac{K_{Ic}}{Y\sqrt{\pi a}}\qquad a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2", font_size=46, color=GOLD),
                    MathTex(r"B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 \quad \text{(plane strain)}", font_size=42)).arrange(DOWN, buff=0.42).move_to(DOWN * 0.05)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.22, 0.48, 0.75)):
                self.at(t, f)
                self.play(Write(tb[k]), run_time=1.0)

        # ---- geometry: what is a? ----------------------------------------------------------------------------------------
        p1 = Rectangle(width=4.6, height=3.0, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(LEFT * 3.4 + DOWN * 0.1)
        p2 = Rectangle(width=4.6, height=3.0, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(RIGHT * 3.4 + DOWN * 0.1)
        c1 = Polygon(p1.get_left() + UP * 0.08, p1.get_left() + RIGHT * 1.6, p1.get_left() + DOWN * 0.08, fill_color=BLACK, fill_opacity=1, stroke_color=CR, stroke_width=3)
        c2 = Ellipse(width=2.4, height=0.18, fill_color=BLACK, fill_opacity=1, stroke_color=CR, stroke_width=3).move_to(p2)
        b1 = Brace(Line(p1.get_left(), p1.get_left() + RIGHT * 1.6), DOWN, buff=0.15, color=GOLD)
        b1l = MathTex("a", font_size=44, color=GOLD).next_to(b1, DOWN, buff=0.08)
        b2 = Brace(Line(p2.get_center(), p2.get_center() + RIGHT * 1.2), DOWN, buff=0.15, color=GOLD)
        b2l = MathTex("a", font_size=44, color=GOLD).next_to(b2, DOWN, buff=0.08)
        b3 = Brace(Line(p2.get_center() + LEFT * 1.2, p2.get_center() + RIGHT * 1.2), UP, buff=0.15, color=GREY_A)
        b3l = MathTex("2a", font_size=40, color=GREY_A).next_to(b3, UP, buff=0.08)
        gl = VGroup(T("SURFACE crack: a = full depth", 26, WHITE, HEAVY).next_to(p1, UP, buff=0.3),
                    T("INTERNAL crack: a = half length", 26, WHITE, HEAVY).next_to(p2, UP, buff=0.3))
        with self.say("geom") as t:
            self.clear()
            self.set_chapter(2, "What is a?")
            self.play(FadeIn(p1), FadeIn(p2), run_time=0.5)
            self.at(t, 0.3)
            self.play(FadeIn(c1), Create(b1), FadeIn(b1l), FadeIn(gl[0]), run_time=0.8)
            self.at(t, 0.55)
            self.play(FadeIn(c2), Create(b3), FadeIn(b3l), run_time=0.7)
            self.play(Create(b2), FadeIn(b2l), FadeIn(gl[1]), run_time=0.7)

        mc = self.method_card(["draw the crack, find a (in m)", "pick: K, σc or ac", "units: MPa, m, MPa√m", "compare: safety factor"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.55, 0.78)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- examples ---------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Stress at the tip of an internal crack", "given:  σ0 = 120 MPa,  crack length 0.4 mm (internal),  ρt = 0.001 mm")
        l1 = self.math_lines([r"a = \tfrac{0.4}{2} = 0.2\ \text{mm}, \qquad \frac{a}{\rho_t} = \frac{0.2}{0.001} = 200",
                              r"\sigma_m = 2 \times 120 \times \sqrt{200} = 240 \times 14.14",
                              r"\sigma_m \approx 3394\ \text{MPa} \quad (\approx 28 \times \sigma_0)"], x0=-5.2, top=1.25, size=46, w=10.5, buff=0.55)
        l1[2].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.45, 0.75], run=1.1)

        h2 = self.head("EXAMPLE 2", "Critical stress for a cracked Al 7075 plate", "given:  KIc = 24 MPa√m,  surface crack a = 2 mm,  Y = 1.1")
        l2 = self.math_lines([r"\sqrt{\pi a} = \sqrt{\pi \times 0.002\ \text{m}} = 0.0793\ \sqrt{\text{m}}",
                              r"\sigma_c = \frac{K_{Ic}}{Y\sqrt{\pi a}} = \frac{24}{1.1 \times 0.0793}",
                              r"\sigma_c \approx 275\ \text{MPa}"], x0=-4.8, top=1.25, size=46, w=9.8, buff=0.5)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.5, 0.82], run=1.1)

        h3 = self.head("EXAMPLE 3", "Largest tolerable crack in 4340 steel", "given:  KIc = 50 MPa√m,  σ = 820 MPa (half of σy),  Y = 1,  detection limit 1.5 mm")
        l3 = self.math_lines([r"a_c = \frac{1}{\pi}\left(\frac{50}{1 \times 820}\right)^2",
                              r"a_c = 1.18 \times 10^{-3}\ \text{m} = 1.18\ \text{mm}",
                              r"1.18\ \text{mm} < 1.5\ \text{mm} \ \Rightarrow\ \text{cracks can be missed}"], x0=-4.8, top=1.25, size=46, w=10.0, buff=0.5)
        l3[1].set_color(GOLD)
        verdict = T("NOT SAFE", 40, CR, HEAVY).move_to(DOWN * 1.9)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.3, 0.6], run=1.1)
            self.at(t, 0.85)
            self.play(FadeIn(verdict, scale=1.3), run_time=0.5)

        h4 = self.head("EXAMPLE 4", "Material selection", "given:  σ = 500 MPa,  surface cracks up to a = 3 mm,  Y = 1")
        l4 = self.math_lines([r"K = 500 \times \sqrt{\pi \times 0.003} = 500 \times 0.0971 = 48.5\ \text{MPa}\sqrt{\text{m}}"], x0=-5.6, top=1.25, size=44, w=11.0)
        tbl = self.table(["material", "KIc (MPa√m)", "KIc / K", "verdict"],
                         [["Al 7075-T651", "24", "0.49", "fails"], ["4340 steel", "50", "1.03", "marginal"], ["Ti-6Al-4V", "55", "1.13", "best of three"]],
                         [3.4, 2.8, 2.0, 3.0], size=26).move_to(DOWN * 1.05)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02], run=1.3)
            self.play(FadeIn(tbl[0]), Create(tbl[1]), run_time=0.5)
            for k, f in enumerate((0.35, 0.5, 0.68)):
                self.at(t, f)
                self.play(FadeIn(tbl[2 + k], shift=RIGHT * 0.2), run_time=0.5)

        h5 = self.head("EXAMPLE 5", "Thickness for a valid plane-strain test", "given:  4340 steel,  KIc = 50 MPa√m,  σy = 1640 MPa")
        l5 = self.math_lines([r"B \ge 2.5\left(\frac{50}{1640}\right)^2 = 2.5 \times 9.30 \times 10^{-4}",
                              r"B \ge 2.3 \times 10^{-3}\ \text{m} = 2.3\ \text{mm}",
                              r"\text{thinner} \Rightarrow \text{higher, non-conservative value}"], x0=-4.8, top=1.25, size=46, w=10.0, buff=0.5)
        l5[1].set_color(GOLD)
        with self.say("e5a") as t:
            self.clear()
            self.play(FadeIn(h5), run_time=0.8)
        with self.say("e5b") as t:
            self.run_lines(t, l5, [0.02, 0.4, 0.7], run=1.1)

        # ---- traps --------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", CR, 26, WHITE),
                    T("1.  internal crack: a = half the length", 30, WHITE, BOLD),
                    T("2.  a in metres inside the square root", 30, WHITE, BOLD),
                    T("3.  ac: square the whole bracket", 30, WHITE, BOLD),
                    T("4.  KIc = material;  K = what the load applies", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.55, 0.75)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn ------------------------------------------------------------------------------------------------------
        yt = self.your_turn("A glass plate (KIc = 0.75 MPa√m) has a surface scratch\n50 µm deep, Y = 1.1. What stress breaks it?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\sqrt{\pi \times 50 \times 10^{-6}} = 0.0125\ \sqrt{\text{m}}",
                              r"\sigma_c = \frac{0.75}{1.1 \times 0.0125} \approx 54\ \text{MPa}"], x0=-4.0, top=1.0, size=46, w=8.5, buff=0.5)
        la[1].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.45], run=1.1)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"K = Y\sigma\sqrt{\pi a} \qquad \sigma_c = \frac{K_{Ic}}{Y\sqrt{\pi a}} \qquad a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2", font_size=46, color=GOLD),
                    T("internal crack: a = half length;  a in metres", 30, WHITE, HEAVY),
                    T("always state a safety factor", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.6)
            self.at(t, 0.6)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.85)
            self.play(FadeIn(sm[2]), run_time=0.5)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 11B", "#5DADE2", 28), T("Fatigue & creep calculations", 56, WHITE, HEAVY),
                     T("stress cycles, shafts and Larson–Miller", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        fitw(nxt, 12.6)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

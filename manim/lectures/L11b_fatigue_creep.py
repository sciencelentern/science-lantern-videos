"""Metallurgy Lecture 11, Workshop 11B: fatigue and creep calculations, step by step (16:9, narrated).

    cd manim/lectures
    manim L11b_fatigue_creep.py L11bFatigueCreep

Numbers (checked with Python):
  Ex1  smax = 280, smin = -70 MPa: sm = 105, sr = 350, sa = 175 MPa, R = -0.25
  Ex2  sm = 50, sa = 150 MPa: smax = 200, smin = -100 MPa, R = -0.5
  Ex3  fully reversed +/-40 kN, endurance limit 310 MPa (given), SF 2: s_allow = 155 MPa, A = 2.58e-4 m^2, d = 18.1 mm
  Ex4  steady creep rate 1.0e-5 /h at 100 MPa, 5.0e-5 /h at 150 MPa: n = ln 5 / ln 1.5 = 3.97;  at 120 MPa: 2.06e-5 /h
  Ex5  Larson-Miller P = T (20 + log tr), T in K, tr in h; P = 24 000 at the service stress (given):
       800 C: log tr = 24000/1073 - 20 = 2.37 -> 233 h;  750 C: 3.46 -> 2890 h (about 12x longer)
  Ex6  10 000 h: T = 24000 / 24 = 1000 K = 727 C
  Try  1000 h: T = 24000 / 23 = 1043 K = 770 C
"""
from met_workshop import *

N = {
    "intro": "In lecture eleven, we met two slow killers: fatigue, from repeated loads, and creep, at high temperature. In "
             "this workshop, we put numbers on both. Stress cycles, a shaft size, a creep exponent, and creep lives with the "
             "Larson-Miller parameter. Step by step.",
    "map": "This is workshop eleven B, the second workshop for lecture eleven.",
    "tools": "The toolbox. For a stress cycle: the mean stress is max plus min over two. The range is max minus min. The "
             "amplitude is half the range. And R is min over max. For creep: the steady rate equals K sigma to the n, at "
             "fixed temperature. And the Larson-Miller parameter: P equals T times twenty plus log t r, with T in kelvin, "
             "and t r in hours.",
    "method": "The method. Step one: write down what's given, with signs: compression is negative. Step two: pick the "
              "formula. Step three: watch the units: kelvin for Larson-Miller, hours for the time, and metres squared for "
              "areas. Step four: sanity check.",
    "e1a": "Example one. A part sees a stress cycle from a maximum of two hundred eighty mega pascals to a minimum of minus "
           "seventy. Find the mean stress, the range, the amplitude and R.",
    "e1b": "Mean: two eighty plus minus seventy, over two: one hundred five. Range: two eighty minus minus seventy: three "
           "hundred fifty. Amplitude: half of that, one seventy-five. And R: minus seventy over two eighty: minus zero point "
           "two five.",
    "e2a": "Example two. Backwards. A cycle has a mean stress of fifty and an amplitude of one hundred fifty mega pascals. "
           "Find the maximum, the minimum, and R.",
    "e2b": "Maximum: mean plus amplitude, two hundred. Minimum: mean minus amplitude, minus one hundred. So R is minus one "
           "hundred over two hundred: minus zero point five.",
    "e3a": "Example three. A steel rod carries a fully reversed axial load of plus or minus forty kilonewtons. The steel's "
           "endurance limit is three hundred ten mega pascals. With a safety factor of two, what's the minimum diameter for "
           "infinite life?",
    "e3b": "Allowable stress: three ten over two, one hundred fifty-five mega pascals. Area: force over stress: forty "
           "thousand newtons over one five five times ten to the six: two point five eight times ten to the minus four "
           "square metres. Diameter: root of four A over pi: zero point zero one eight one metres. About eighteen "
           "millimetres.",
    "e4a": "Example four. Creep tests at one temperature give a steady rate of one times ten to the minus five per hour at one "
           "hundred mega pascals, and five times ten to the minus five at one hundred fifty. Find the stress exponent n, and "
           "the rate at one hundred twenty.",
    "e4b": "Divide the two rates: K cancels. Five equals one point five to the n. So n equals ln five over ln one point five: "
           "three point nine seven, about four. At one hundred twenty: one times ten to the minus five, times one point two "
           "to the three point nine seven: two point zero six times ten to the minus five per hour.",
    "e5a": "Example five. Larson-Miller. For an alloy at its service stress, the chart gives P equals twenty-four thousand. "
           "How long will it last at eight hundred degrees Celsius? And at seven fifty?",
    "e5b": "At eight hundred: T is ten seventy-three kelvin. Log t r equals twenty-four thousand over ten seventy-three, minus "
           "twenty: two point three seven. So t r is about two hundred thirty-three hours. At seven fifty: ten twenty-three "
           "kelvin, log t r is three point four six, about two thousand eight hundred ninety hours. Fifty degrees cooler: "
           "twelve times longer.",
    "e6a": "Example six. Same alloy, same stress. What's the highest temperature for a life of ten thousand hours?",
    "e6b": "Log of ten thousand is four. T equals twenty-four thousand over twenty plus four: one thousand kelvin. That's "
           "seven hundred twenty-seven degrees Celsius.",
    "traps": "Exam traps. One: compression is negative: keep the sign in sigma min. Two: amplitude is half the range, not "
             "the range. Three: Larson-Miller needs kelvin, and hours, and log base ten. Four: area in square metres, so "
             "stress comes out in pascals.",
    "try_q": "Your turn. Same alloy, P equals twenty-four thousand. What's the highest temperature for a life of one "
             "thousand hours? Pause the video.",
    "try_a": "Log of one thousand is three. T equals twenty-four thousand over twenty-three: one thousand forty-three kelvin. "
             "That's about seven hundred seventy degrees Celsius.",
    "summary": "Let's summarise. Mean is max plus min over two, amplitude is half the range, R is min over max. For infinite "
               "life, keep the amplitude below the endurance limit, with a safety factor. Creep rate goes as sigma to the "
               "n. And Larson-Miller trades temperature for time: T times twenty plus log t r.",
    "next": "Next, the final lecture of the series: corrosion. Why metals rust, and how we stop it. This is The Science "
            "Lantern.",
}
CAPS = {
    "tools": "σm = (σmax + σmin)/2,  σr = σmax − σmin,  σa = σr/2,  R = σmin/σmax.   ε̇s = K σⁿ.   P = T(20 + log tr).",
    "e1b": "σm = 105 MPa,  σr = 350 MPa,  σa = 175 MPa,  R = −70/280 = −0.25.",
    "e2b": "σmax = 50 + 150 = 200 MPa,  σmin = 50 − 150 = −100 MPa,  R = −0.5.",
    "e3b": "σallow = 310/2 = 155 MPa.  A = 40 000 / 155 × 10⁶ = 2.58 × 10⁻⁴ m².  d = √(4A/π) = 18.1 mm.",
    "e4b": "5 = 1.5ⁿ → n = ln 5 / ln 1.5 = 3.97.   At 120 MPa: 10⁻⁵ × 1.2^3.97 = 2.06 × 10⁻⁵ per hour.",
    "e5b": "800 °C = 1073 K: log tr = 2.37 → 233 h.   750 °C = 1023 K: log tr = 3.46 → 2890 h.",
    "e6b": "T = 24 000 / (20 + 4) = 1000 K = 727 °C.",
    "try_q": "P = 24 000:  highest temperature for tr = 1000 h?",
    "try_a": "T = 24 000 / 23 = 1043 K ≈ 770 °C.",
}

X0, W = -6.2, 12.4
CR = "#EC7063"


class L11bFatigueCreep(Workshop):
    NUM, LETTER = 11, "B"
    TITLE, SUBTITLE = "Fatigue & Creep Calculations", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 8",
               "F.R. Larson & J. Miller, A time-temperature relationship for rupture and creep stresses, Trans. ASME 74 (1952) 765",
               "N.E. Dowling, Mechanical Behavior of Materials, 4th ed., Pearson (2013)",
               "Larson–Miller value P = 24 000 is an illustrative chart reading"]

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

    def wave(self, smax, smin, c, w=4.6, h=2.6):
        ax = Axes(x_range=[0, 4 * PI, PI], y_range=[-150, 300, 50], x_length=w, y_length=h, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(c)
        m, a = (smax + smin) / 2, (smax - smin) / 2
        wv = ax.plot(lambda x: m + a * np.sin(x), x_range=[0, 4 * PI], color=GOLD, stroke_width=5)
        lines = VGroup(*[DashedLine(ax.c2p(0, v), ax.c2p(4 * PI, v), stroke_color=col, stroke_width=2) for v, col in ((smax, CR), (smin, "#5DADE2"), (m, WHITE))])
        labs = VGroup(*[T(f"{v:g}", 20, col, HEAVY).next_to(ax.c2p(4 * PI, v), RIGHT, buff=0.1) for v, col in ((smax, CR), (smin, "#5DADE2"), (m, WHITE))])
        return VGroup(ax, lines, wv, labs)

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

        tb = VGroup(MathTex(r"\sigma_m = \frac{\sigma_{max}+\sigma_{min}}{2} \qquad \sigma_r = \sigma_{max}-\sigma_{min}", font_size=44),
                    MathTex(r"\sigma_a = \frac{\sigma_r}{2} \qquad R = \frac{\sigma_{min}}{\sigma_{max}}", font_size=44),
                    MathTex(r"\dot\varepsilon_s = K\,\sigma^n \quad (\text{fixed } T)", font_size=44, color=GOLD),
                    MathTex(r"P = T\,(20 + \log_{10} t_r) \quad (T\ \text{in K},\ t_r\ \text{in h})", font_size=44, color=GOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.05)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.3, 0.55, 0.72)):
                self.at(t, f)
                self.play(Write(tb[k]), run_time=1.0)

        mc = self.method_card(["write the givens, with signs", "pick the formula", "units: K, h, m², Pa", "sanity check"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(2, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.5, 0.82)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- fatigue examples -----------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Describe a stress cycle", "given:  σmax = 280 MPa,  σmin = −70 MPa")
        w1 = self.wave(280, -70, LEFT * 3.7 + DOWN * 0.5)
        l1 = self.math_lines([r"\sigma_m = \frac{280 + (-70)}{2} = 105\ \text{MPa}",
                              r"\sigma_r = 280 - (-70) = 350\ \text{MPa}",
                              r"\sigma_a = \frac{350}{2} = 175\ \text{MPa}",
                              r"R = \frac{-70}{280} = -0.25"], x0=0.0, top=1.3, size=42, w=6.2, buff=0.38)
        for m in l1:
            m.set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(3, "Fatigue examples")
            self.play(FadeIn(h1), run_time=0.8)
            self.play(FadeIn(w1[0]), Create(w1[2]), run_time=1.2)
            self.play(FadeIn(w1[1]), FadeIn(w1[3]), run_time=0.6)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.3, 0.55, 0.75], run=1.0)

        h2 = self.head("EXAMPLE 2", "Backwards: from mean and amplitude", "given:  σm = 50 MPa,  σa = 150 MPa")
        l2 = self.math_lines([r"\sigma_{max} = \sigma_m + \sigma_a = 50 + 150 = 200\ \text{MPa}",
                              r"\sigma_{min} = \sigma_m - \sigma_a = 50 - 150 = -100\ \text{MPa}",
                              r"R = \frac{-100}{200} = -0.5"], x0=-5.0, top=1.25, size=46, w=10.0, buff=0.5)
        l2[2].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.35, 0.7], run=1.0)

        h3 = self.head("EXAMPLE 3", "Size a rod for infinite fatigue life", "given:  ±40 kN fully reversed,  endurance limit 310 MPa,  safety factor 2")
        rodd = VGroup(Rectangle(width=0.7, height=2.8, fill_color="#AEB6BF", fill_opacity=0.9, stroke_color=WHITE, stroke_width=2),
                      DoubleArrow(UP * 1.45, UP * 2.2, buff=0, color=GOLD, stroke_width=4, tip_length=0.18),
                      DoubleArrow(DOWN * 1.45, DOWN * 2.2, buff=0, color=GOLD, stroke_width=4, tip_length=0.18)).move_to(LEFT * 5.3 + DOWN * 0.45).scale(0.85)
        rl = T("±40 kN", 24, GOLD, HEAVY).next_to(rodd, RIGHT, buff=0.15).shift(UP * 1.2)
        l3 = self.math_lines([r"\sigma_{allow} = \frac{310}{2} = 155\ \text{MPa}",
                              r"A = \frac{F}{\sigma} = \frac{40\,000\ \text{N}}{155 \times 10^{6}\ \text{Pa}} = 2.58 \times 10^{-4}\ \text{m}^2",
                              r"d = \sqrt{\frac{4A}{\pi}} = 0.0181\ \text{m}",
                              r"d \approx 18\ \text{mm}"], x0=-3.6, top=1.3, size=42, w=9.6, buff=0.38)
        l3[3].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
            self.at(t, 0.3)
            self.play(FadeIn(rodd), FadeIn(rl), run_time=0.7)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.25, 0.65, 0.85], run=1.0)

        # ---- creep examples -------------------------------------------------------------------------------------------
        h4 = self.head("EXAMPLE 4", "Find the creep stress exponent n", "given:  1.0 × 10⁻⁵ /h at 100 MPa;  5.0 × 10⁻⁵ /h at 150 MPa;  same T")
        l4 = self.math_lines([r"\frac{5.0 \times 10^{-5}}{1.0 \times 10^{-5}} = \left(\frac{150}{100}\right)^n \ \Rightarrow\ 5 = 1.5^n",
                              r"n = \frac{\ln 5}{\ln 1.5} = \frac{1.609}{0.405} = 3.97",
                              r"\dot\varepsilon_{120} = 1.0 \times 10^{-5} \times 1.2^{3.97} = 2.06 \times 10^{-5}\ \text{h}^{-1}"], x0=-5.4, top=1.25, size=44, w=11.0, buff=0.5)
        l4[1].set_color(GOLD)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.set_chapter(4, "Creep examples")
            self.play(FadeIn(h4), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.35, 0.65], run=1.1)

        h5 = self.head("EXAMPLE 5", "Creep life from Larson–Miller", "given:  P = 24 000 at the service stress (chart);  C = 20")
        l5 = self.math_lines([r"800\,^\circ\text{C} = 1073\ \text{K}:\ \log t_r = \frac{24\,000}{1073} - 20 = 2.37",
                              r"t_r = 10^{2.37} \approx 233\ \text{h}",
                              r"750\,^\circ\text{C} = 1023\ \text{K}:\ \log t_r = \frac{24\,000}{1023} - 20 = 3.46",
                              r"t_r = 10^{3.46} \approx 2890\ \text{h}"], x0=-5.2, top=1.3, size=42, w=10.4, buff=0.36)
        l5[1].set_color(GOLD)
        l5[3].set_color(GOLD)
        n5 = T("50 °C cooler → about 12× longer", 28, GOLD, HEAVY).move_to(DOWN * 2.15)
        with self.say("e5a") as t:
            self.clear()
            self.play(FadeIn(h5), run_time=0.8)
        with self.say("e5b") as t:
            self.run_lines(t, l5, [0.02, 0.3, 0.48, 0.68], run=1.0)
            self.at(t, 0.85)
            self.play(FadeIn(n5), run_time=0.5)

        h6 = self.head("EXAMPLE 6", "Highest temperature for a 10 000 h life", "given:  P = 24 000,  tr = 10 000 h")
        l6 = self.math_lines([r"\log 10\,000 = 4",
                              r"T = \frac{24\,000}{20 + 4} = 1000\ \text{K}",
                              r"T = 1000 - 273 = 727\,^\circ\text{C}"], x0=-3.6, top=1.25, size=48, w=8.0, buff=0.5)
        l6[2].set_color(GOLD)
        with self.say("e6a") as t:
            self.clear()
            self.play(FadeIn(h6), run_time=0.8)
        with self.say("e6b") as t:
            self.run_lines(t, l6, [0.02, 0.3, 0.7], run=1.0)

        # ---- traps --------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", CR, 26, WHITE),
                    T("1.  compression is negative: keep the sign of σmin", 30, WHITE, BOLD),
                    T("2.  amplitude = HALF the range", 30, WHITE, BOLD),
                    T("3.  Larson–Miller: kelvin, hours, log base 10", 30, WHITE, BOLD),
                    T("4.  area in m² → stress in Pa", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.5, 0.75)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn ------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Same alloy, P = 24 000.\nHighest temperature for a life of 1000 h?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\log 1000 = 3",
                              r"T = \frac{24\,000}{23} = 1043\ \text{K} \approx 770\,^\circ\text{C}"], x0=-3.6, top=1.0, size=48, w=8.0, buff=0.5)
        la[1].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.3], run=1.1)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\sigma_m = \frac{\sigma_{max}+\sigma_{min}}{2} \qquad \sigma_a = \frac{\sigma_{max}-\sigma_{min}}{2} \qquad R = \frac{\sigma_{min}}{\sigma_{max}}", font_size=44, color=GOLD),
                    T("infinite life: σa below endurance limit / safety factor", 28, WHITE, HEAVY),
                    MathTex(r"\dot\varepsilon_s = K\sigma^n \qquad P = T\,(20 + \log t_r)", font_size=46, color=GOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.6)
            self.at(t, 0.45)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.7)
            self.play(Write(sm[2]), run_time=1.0)

        nxt = VGroup(T("NEXT LECTURE", 26, GREY_B, BOLD), chip("LECTURE 12", GOLD, 28), T("Corrosion", 64, WHITE, HEAVY),
                     T("why metals rust, and how we stop it", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

"""Metallurgy Lecture 12, Workshop 12A: cell potentials and the galvanic series, step by step (16:9, narrated).

    cd manim/lectures
    manim L12a_cell_potentials.py L12aCellPotentials

Data: standard emf (Callister Table 17.1): Cu +0.340, Ni -0.250, Cd -0.403, Fe -0.440, Zn -0.763 V.
Nernst (25 C): dV = (V2 - V1) - (0.0592/n) log([M1 n+]/[M2 n+]), metal 1 is oxidised (Callister Eq. 17.20).
Numbers (checked with Python):
  Ex1  Fe-Cu standard: 0.340 - (-0.440) = 0.780 V, Fe anode;  Fe + Cu2+ -> Fe2+ + Cu
  Ex2  Zn-Ni standard: -0.250 - (-0.763) = 0.513 V, Zn anode
  Ex3  Cd in 0.5 M Cd2+, Ni in 1e-3 M Ni2+ (Callister Example 17.1): 0.153 - 0.0296 log(500) = 0.153 - 0.080 = 0.073 V, Cd oxidised
  Ex4  reversal when log ratio = 0.153 / 0.0296 = 5.17 -> [Cd2+]/[Ni2+] = 1.5e5
  Try  Zn in 0.1 M, Fe in 0.001 M: 0.323 - 0.0296 x 2 = 0.264 V, Zn corrodes
"""
from met_workshop import *

N = {
    "intro": "In lecture twelve, we saw that corrosion is an electrochemical cell, and that the more active metal corrodes. "
             "In this workshop we calculate cell voltages, correct them for concentration with the Nernst equation, and use "
             "the galvanic series to make real decisions. Step by step.",
    "map": "This is workshop twelve A, the first of the two final workshops.",
    "tools": "The toolbox. The standard cell potential: delta V naught equals V of the cathode, minus V of the anode. The "
             "metal with the more negative potential is the anode, and is oxidised. If the concentrations are not one molar, "
             "use the Nernst equation: subtract zero point zero five nine two over n, times log of the anode ion "
             "concentration over the cathode ion concentration.",
    "data": "Our data: standard electrode potentials, at twenty-five degrees, against hydrogen. Copper plus zero point three "
            "four zero volts. Nickel minus zero point two five zero. Cadmium minus zero point four zero three. Iron minus zero "
            "point four four zero. Zinc minus zero point seven six three.",
    "method": "The method. Step one: find both potentials. Step two: the more negative one is the anode. Step three: delta V "
              "equals cathode minus anode: it must come out positive. Step four: if concentrations differ from one molar, "
              "apply the Nernst correction, with n, the number of electrons.",
    "e1a": "Example one. Iron and copper electrodes, in one molar solutions of their own ions. Which corrodes, and what's the "
           "cell voltage?",
    "e1b": "Iron is more negative: it's the anode. Iron gives Fe two plus and two electrons. Copper ions take them, and plate "
           "out as copper. Overall: iron plus copper two plus gives iron two plus plus copper. Delta V equals zero point three "
           "four zero minus minus zero point four four zero: zero point seven eight zero volts.",
    "e2a": "Example two. Zinc and nickel, standard conditions.",
    "e2b": "Zinc, at minus zero point seven six three, is more negative: zinc corrodes. Delta V equals minus zero point two "
           "five zero, minus minus zero point seven six three: zero point five one three volts.",
    "e3a": "Example three. Now non-standard concentrations. Cadmium in zero point five molar cadmium ions, and nickel in one "
           "times ten to the minus three molar nickel ions. Find the cell voltage.",
    "e3b": "Cadmium is more negative, so cadmium is the anode, metal one. Both ions carry two plus, so n equals two. The "
           "standard part: minus zero point two five zero minus minus zero point four zero three: zero point one five three. "
           "The correction: zero point zero two nine six, times log of zero point five over ten to the minus three. Log "
           "of five hundred is two point seven zero. That's zero point zero eight zero. So delta V is zero point zero seven "
           "three volts. Still positive: cadmium still corrodes, but with much less push.",
    "e4a": "Example four. How large would the concentration ratio have to be, for the reaction to stop?",
    "e4b": "Set delta V to zero. Then log of the ratio equals zero point one five three over zero point zero two nine six: "
           "five point one seven. The ratio is ten to the five point one seven: about one point five times ten to the "
           "five. Beyond that, the reaction reverses, and nickel would corrode.",
    "e5a": "Example five. In seawater, which metal corrodes? An aluminium boat hull with stainless steel fittings. Steel bolts "
           "in a brass plate. And a magnesium anode wired to a steel pipe.",
    "e5b": "Use the galvanic series. Aluminium is more active than passive stainless: the aluminium hull corrodes around the "
           "fittings. Steel is more active than brass: the bolts corrode, and they're small anodes on a large cathode: "
           "bad. And magnesium is more active than steel: the magnesium corrodes, and protects the pipe. That one is by "
           "design.",
    "traps": "Exam traps. One: delta V is cathode minus anode, and should be positive. Two: in Nernst, the anode ion goes on "
             "top of the log. Three: n is the number of electrons per ion. Four: the emf series is for one molar solutions; "
             "for seawater, use the galvanic series.",
    "try_q": "Your turn. Zinc in zero point one molar zinc ions, and iron in zero point zero zero one molar iron ions. Both two "
             "plus. Find delta V, and which metal corrodes. Pause the video.",
    "try_a": "Zinc is the anode. Standard part: minus zero point four four zero minus minus zero point seven six three: zero "
             "point three two three. Correction: zero point zero two nine six times log of one hundred, which is two: zero "
             "point zero five nine. Delta V equals zero point two six four volts. Zinc corrodes.",
    "summary": "Let's summarise. The more negative metal is the anode. Delta V equals cathode minus anode. For other "
               "concentrations, subtract zero point zero five nine two over n, times log of anode ions over cathode ions. "
               "And in real environments, use the galvanic series.",
    "next": "In workshop twelve B, the very last one, we calculate how fast metals corrode: corrosion penetration rates, and "
            "Faraday's law. This is The Science Lantern.",
}
CAPS = {
    "tools": "ΔV° = V(cathode) − V(anode).   Nernst: ΔV = ΔV° − (0.0592/n) log([M1ⁿ⁺]/[M2ⁿ⁺]),  M1 = anode.",
    "data": "Cu +0.340,  Ni −0.250,  Cd −0.403,  Fe −0.440,  Zn −0.763 V  (Callister Table 17.1).",
    "e1b": "Fe → Fe²⁺ + 2e⁻;  Cu²⁺ + 2e⁻ → Cu.   ΔV° = 0.340 − (−0.440) = 0.780 V.",
    "e2b": "ΔV° = −0.250 − (−0.763) = 0.513 V.  Zinc corrodes.",
    "e3b": "ΔV = 0.153 − 0.0296 × log(0.5 / 10⁻³) = 0.153 − 0.080 = 0.073 V.",
    "e4b": "log ratio = 0.153 / 0.0296 = 5.17  →  ratio ≈ 1.5 × 10⁵.",
    "try_q": "Zn in 0.1 M Zn²⁺, Fe in 0.001 M Fe²⁺:  ΔV?  which corrodes?",
    "try_a": "ΔV = 0.323 − 0.0296 × 2 = 0.264 V.  Zinc corrodes.",
}

X0, W = -6.2, 12.4
CR = "#EC7063"


class L12aCellPotentials(Workshop):
    NUM, LETTER = 12, "A"
    TITLE, SUBTITLE = "Cell Potentials & Galvanic Series", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 17, Table 17.1, Example 17.1",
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
            self.play(Indicate(wm[1][0], color=GOLD, scale_factor=1.04), run_time=1.0)

        tb = VGroup(MathTex(r"\Delta V^\circ = V_{cathode} - V_{anode} \;>\; 0", font_size=50, color=GOLD),
                    T("more negative potential = anode = corrodes", 28, WHITE, HEAVY),
                    MathTex(r"\Delta V = \Delta V^\circ - \frac{0.0592}{n}\,\log\frac{[M_1^{n+}]}{[M_2^{n+}]}", font_size=50, color=GOLD),
                    T("M1 = the anode (oxidised),  25 °C", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.4).move_to(DOWN * 0.05)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            for k, f in enumerate((0.02, 0.3, 0.55, 0.8)):
                self.at(t, f)
                self.play(Write(tb[k]) if k % 2 == 0 else FadeIn(tb[k]), run_time=1.0)

        dt = self.table(["half-reaction", "V° (V)"], [["Cu²⁺ + 2e⁻ → Cu", "+0.340"], ["Ni²⁺ + 2e⁻ → Ni", "−0.250"], ["Cd²⁺ + 2e⁻ → Cd", "−0.403"],
                                                      ["Fe²⁺ + 2e⁻ → Fe", "−0.440"], ["Zn²⁺ + 2e⁻ → Zn", "−0.763"]], [5.6, 3.4], size=28).move_to(DOWN * 0.1)
        src = T("standard emf series, 25 °C, 1 M  (Callister, Table 17.1)", 20, GREY_A, BOLD).next_to(dt, DOWN, buff=0.3)
        with self.say("data") as t:
            self.clear()
            self.set_chapter(2, "The data")
            self.play(FadeIn(dt[0]), Create(dt[1]), FadeIn(src), run_time=0.6)
            for k, f in enumerate((0.2, 0.35, 0.5, 0.68, 0.83)):
                self.at(t, f)
                self.play(FadeIn(dt[2 + k], shift=RIGHT * 0.2), run_time=0.5)

        mc = self.method_card(["find both potentials", "more negative = anode", "ΔV = cathode − anode > 0", "Nernst if not 1 M"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.25, 0.45, 0.72)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- examples ---------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "Iron-copper cell, standard conditions", "given:  Fe in 1 M Fe²⁺,  Cu in 1 M Cu²⁺")
        l1 = self.math_lines([r"\text{anode: } \text{Fe} \rightarrow \text{Fe}^{2+} + 2e^- \quad (-0.440\ \text{V, more negative})",
                              r"\text{cathode: } \text{Cu}^{2+} + 2e^- \rightarrow \text{Cu}",
                              r"\text{overall: } \text{Fe} + \text{Cu}^{2+} \rightarrow \text{Fe}^{2+} + \text{Cu}",
                              r"\Delta V^\circ = 0.340 - (-0.440) = 0.780\ \text{V}"], x0=-5.6, top=1.3, size=42, w=11.2, buff=0.42)
        l1[3].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1, [0.02, 0.2, 0.42, 0.68], run=1.0)

        h2 = self.head("EXAMPLE 2", "Zinc-nickel cell, standard conditions", "given:  Zn −0.763 V,  Ni −0.250 V")
        l2 = self.math_lines([r"-0.763 < -0.250 \ \Rightarrow\ \text{Zn is the anode}",
                              r"\Delta V^\circ = -0.250 - (-0.763) = 0.513\ \text{V}"], x0=-4.8, top=1.1, size=48, w=10.0, buff=0.55)
        l2[1].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.8)
        with self.say("e2b") as t:
            self.run_lines(t, l2, [0.02, 0.4], run=1.1)

        h3 = self.head("EXAMPLE 3", "Nernst: cadmium-nickel cell", "given:  Cd in 0.5 M Cd²⁺,  Ni in 1 × 10⁻³ M Ni²⁺,  n = 2  (Callister Example 17.1)")
        l3 = self.math_lines([r"\text{Cd } (-0.403) \text{ is the anode} = M_1", r"\Delta V^\circ = -0.250 - (-0.403) = 0.153\ \text{V}",
                              r"\Delta V = 0.153 - \frac{0.0592}{2}\log\frac{0.5}{10^{-3}} = 0.153 - 0.0296 \times 2.70",
                              r"\Delta V = 0.153 - 0.080 = 0.073\ \text{V} \quad (\text{Cd still corrodes})"], x0=-5.6, top=1.3, size=42, w=11.2, buff=0.4)
        l3[3].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.18, 0.4, 0.75], run=1.1)

        h4 = self.head("EXAMPLE 4", "When does the reaction stop?", "given:  same Cd-Ni cell,  set ΔV = 0")
        l4 = self.math_lines([r"0 = 0.153 - 0.0296\,\log\frac{[\text{Cd}^{2+}]}{[\text{Ni}^{2+}]}",
                              r"\log\frac{[\text{Cd}^{2+}]}{[\text{Ni}^{2+}]} = \frac{0.153}{0.0296} = 5.17",
                              r"\frac{[\text{Cd}^{2+}]}{[\text{Ni}^{2+}]} = 10^{5.17} \approx 1.5 \times 10^{5}"], x0=-4.6, top=1.3, size=46, w=9.8, buff=0.45)
        l4[2].set_color(GOLD)
        with self.say("e4a") as t:
            self.clear()
            self.play(FadeIn(h4), run_time=0.8)
        with self.say("e4b") as t:
            self.run_lines(t, l4, [0.02, 0.25, 0.55], run=1.1)

        h5 = self.head("EXAMPLE 5", "Galvanic series decisions, in seawater", "given:  three metal couples, galvanic series in seawater")
        gs = VGroup(T("noble", 22, GOLD, HEAVY), T("stainless (passive)", 22, WHITE, BOLD), T("brass", 22, WHITE, BOLD), T("steel", 22, WHITE, BOLD),
                    T("aluminium", 22, WHITE, BOLD), T("magnesium", 22, WHITE, BOLD), T("active", 22, CR, HEAVY)).arrange(DOWN, buff=0.22).move_to(LEFT * 5.1 + DOWN * 0.35)
        arr = Arrow(gs[0].get_bottom(), gs[6].get_top(), buff=0.05, color=GREY_B, stroke_width=3).shift(LEFT * 1.25)
        tbl = self.table(["couple", "corrodes", "note"],
                         [["Al hull + stainless fittings", "aluminium", "around each fitting"], ["steel bolts in brass plate", "steel bolts", "small anode: bad"],
                          ["Mg anode + steel pipe", "magnesium", "by design: protects pipe"]], [4.4, 2.2, 3.4], size=22).move_to(RIGHT * 1.6 + DOWN * 0.4)
        with self.say("e5a") as t:
            self.clear()
            self.play(FadeIn(h5), run_time=0.8)
            self.play(FadeIn(gs), GrowArrow(arr), run_time=0.8)
        with self.say("e5b") as t:
            self.play(FadeIn(tbl[0]), Create(tbl[1]), run_time=0.5)
            for k, f in enumerate((0.05, 0.38, 0.72)):
                self.at(t, f)
                self.play(FadeIn(tbl[2 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- traps --------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", CR, 26, WHITE),
                    T("1.  ΔV = cathode − anode: should be positive", 30, WHITE, BOLD),
                    T("2.  Nernst: anode ions on top of the log", 30, WHITE, BOLD),
                    T("3.  n = electrons per ion (Fe²⁺: n = 2)", 30, WHITE, BOLD),
                    T("4.  emf series = 1 M;  seawater = galvanic series", 30, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.52, 0.72)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn ------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Zn in 0.1 M Zn²⁺ and Fe in 0.001 M Fe²⁺.\nFind ΔV. Which metal corrodes?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"\Delta V^\circ = -0.440 - (-0.763) = 0.323\ \text{V}",
                              r"\Delta V = 0.323 - 0.0296\,\log\frac{0.1}{0.001} = 0.323 - 0.059",
                              r"\Delta V = 0.264\ \text{V} \quad \Rightarrow \ \text{zinc corrodes}"], x0=-4.8, top=1.1, size=44, w=10.0, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.4, 0.78], run=1.1)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\Delta V = (V_{cathode} - V_{anode}) - \frac{0.0592}{n}\log\frac{[\text{anode ions}]}{[\text{cathode ions}]}", font_size=44, color=GOLD),
                    T("more negative = anode = corrodes", 30, WHITE, HEAVY),
                    T("real environments: use the galvanic series", 28, GREY_A, BOLD)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        fitw(sm, 12.6)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(Write(sm[0]), run_time=1.6)
            self.at(t, 0.55)
            self.play(FadeIn(sm[1]), run_time=0.5)
            self.at(t, 0.82)
            self.play(FadeIn(sm[2]), run_time=0.5)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 12B", "#5DADE2", 28), T("Corrosion rates & Faraday", 56, WHITE, HEAVY),
                     T("the very last workshop of the series", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        fitw(nxt, 12.6)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

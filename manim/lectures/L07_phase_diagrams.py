"""Metallurgy & Materials Science, Lecture 07: Phase Diagrams (16:9, narrated).

    cd manim/lectures
    manim L07_phase_diagrams.py L07PhaseDiagrams
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-07_phase-diagrams_EN_16x9.mp4 \
        --clips media/videos/L07_phase_diagrams/1080p30/L07PhaseDiagrams.mp4 --srt media/videos/L07_phase_diagrams/1080p30/L07PhaseDiagrams.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Numbers (Callister ch. 9; checked with Python):
  Cu-Ni, C0 = 35 wt% Ni at 1250 C: CL = 31.5, C_alpha = 42.5 wt% Ni; WL = (42.5-35)/(42.5-31.5) = 0.68, W_alpha = 0.32 (Ex. 9.2)
  Pb-Sn eutectic: 183 C, 61.9 wt% Sn; alpha max 18.3, beta max 97.8 wt% Sn
  40 wt% Sn at 150 C: C_alpha = 11, C_beta = 98; W_alpha = (98-40)/(98-11) = 0.67, W_beta = 0.33 (Ex. 9.3)
  40 wt% Sn just below 183 C: primary alpha = (61.9-40)/(61.9-18.3) = 0.50, eutectic = 0.50
  Gibbs (constant P): F = C - P + 1; eutectic point: 2 - 3 + 1 = 0
"""
from met_kit import *
from phase_diag import CuNi, PbSn, cuni_tie, L_COL, A_COL, B_COL

HOT = "#F5B041"


def lamellae(c, w, h, n=11, angle=0.0):
    """Eutectic microstructure: alternating alpha (dark) / beta (light) plates."""
    g = VGroup()
    sw = w / n
    for i in range(n):
        g.add(Rectangle(width=sw, height=h, fill_color="#5D6D7E" if i % 2 == 0 else "#D5D8DC", fill_opacity=1, stroke_width=0)
              .move_to(c + RIGHT * (-w / 2 + sw * (i + 0.5))))
    return g.rotate(angle, about_point=c)


def micro_circle(c, r=1.15, kind="eutectic"):
    frame = Circle(r, stroke_color=WHITE, stroke_width=3)
    frame.move_to(c)
    inner = VGroup()
    if kind == "liquid":
        inner.add(Circle(r, fill_color=L_COL, fill_opacity=0.35, stroke_width=0).move_to(c))
    elif kind == "few_alpha":
        inner.add(Circle(r, fill_color=L_COL, fill_opacity=0.35, stroke_width=0).move_to(c))
        for p in ((-0.4, 0.3), (0.45, -0.2), (-0.1, -0.55)):
            inner.add(Circle(0.22, fill_color=A_COL, fill_opacity=0.9, stroke_width=0).move_to(c + np.array([p[0], p[1], 0])))
    elif kind == "more_alpha":
        inner.add(Circle(r, fill_color=L_COL, fill_opacity=0.35, stroke_width=0).move_to(c))
        for p in ((-0.4, 0.3), (0.45, -0.2), (-0.1, -0.55), (0.35, 0.5)):
            inner.add(Circle(0.38, fill_color=A_COL, fill_opacity=0.9, stroke_width=0).move_to(c + np.array([p[0], p[1], 0])))
    elif kind == "all_alpha":
        inner.add(Circle(r, fill_color=A_COL, fill_opacity=0.75, stroke_width=0).move_to(c))
        inner.add(*[Line(c + np.array([a, b, 0]), c + np.array([a2, b2, 0]), stroke_color="#7E5109", stroke_width=3)
                    for a, b, a2, b2 in ((-1.0, 0.3, 0.2, 0.1), (0.2, 0.1, 0.6, 0.95), (0.2, 0.1, 0.5, -1.0), (-0.3, 0.2, -0.6, -0.95))])
    elif kind == "eutectic":
        inner.add(lamellae(c, 2.5 * r, 2.5 * r, n=15, angle=0.5))
    elif kind == "hypo":
        inner.add(lamellae(c, 2.5 * r, 2.5 * r, n=15, angle=0.5))
        for p in ((-0.55, 0.4), (0.5, -0.35), (0.4, 0.62), (-0.35, -0.6)):
            inner.add(Circle(0.38, fill_color=A_COL, fill_opacity=1, stroke_color=WHITE, stroke_width=1).move_to(c + np.array([p[0], p[1], 0])))
    disk = Circle(r).move_to(c)
    clipped = VGroup()
    for m in inner.family_members_with_points():
        if isinstance(m, Rectangle):
            x = Intersection(m, disk, fill_color=m.get_fill_color(), fill_opacity=m.get_fill_opacity(), stroke_width=0)
            if len(x.points):
                clipped.add(x)
        else:
            clipped.add(m)
    return VGroup(clipped, frame)


N = {
    "intro": "Stir sugar into a glass of tea. It dissolves. Keep adding: at some point, no more will dissolve, and crystals "
             "pile up at the bottom. That's the solubility limit. Heat the tea, and the limit goes up. Metals behave the "
             "same way, and a phase diagram is the map of these limits. Welcome to lecture seven: phase diagrams.",
    "roadmap": "We've seen how to make metals stronger. Now we learn to read the maps that tell us what's inside an alloy.",
    "objectives": "By the end, you'll be able to: define components and phases; read a binary phase diagram; find the "
                  "phases present, their compositions, and their amounts with the lever rule; describe a eutectic system "
                  "and its microstructures; and use the Gibbs phase rule.",
    "defs": "Some vocabulary. Components are the pure substances, like copper and nickel. A phase is a region with uniform "
            "structure and composition: a liquid, or one type of crystal. Equilibrium means the alloy has had time to "
            "settle into its lowest energy state. And a phase diagram shows which phases are present at each "
            "temperature and composition, at equilibrium.",
    "cuni": "The simplest case: copper and nickel. Both are FCC, with similar atomic sizes, so they mix completely, at "
            "every composition. This is an isomorphous system. Above the liquidus line, everything is liquid. Below the "
            "solidus line, everything is a single solid solution, alpha. Between them: liquid plus alpha.",
    "rule1": "Reading a diagram is three steps. Step one: which phases are present? Find the point, and read the region. "
             "Sixty percent nickel at eleven hundred degrees: only alpha. Thirty-five percent nickel at twelve hundred "
             "and fifty: liquid plus alpha.",
    "rule2": "Step two: what are their compositions? In a two-phase region, draw a horizontal tie line through the point, "
             "across the region. Where it hits the liquidus gives the liquid composition: thirty-one point five percent "
             "nickel. Where it hits the solidus gives the alpha composition: forty-two point five percent.",
    "rule3": "Step three: how much of each phase? Use the lever rule. Think of the tie line as a lever balanced at the "
             "alloy composition. The fraction of liquid is the length of the opposite arm, divided by the whole tie line. "
             "W L equals forty-two point five minus thirty-five, over forty-two point five minus thirty-one point five: "
             "zero point six eight. So sixty-eight percent liquid, thirty-two percent alpha.",
    "cool": "Now cool this alloy slowly. At the liquidus, the first alpha crystals appear, richer in nickel. As it cools, "
            "more alpha forms, and both compositions slide along the lines. At the solidus, the last liquid freezes: we "
            "have polycrystalline alpha. If cooling is too fast, the grains stay non-uniform, with a nickel-rich centre: "
            "a cored structure.",
    "eut": "Most systems are not that friendly. Lead and tin barely dissolve in each other in the solid state. We get two "
           "solid phases: alpha, rich in lead, and beta, rich in tin. And there's a special point: the eutectic, at one "
           "hundred and eighty-three degrees and sixty-one point nine percent tin. It's the lowest temperature at which "
           "any liquid can exist.",
    "eut2": "At the eutectic point, the liquid transforms directly into two solids at once: liquid gives alpha at eighteen "
            "point three percent tin, plus beta at ninety-seven point eight percent tin. That's the eutectic reaction. "
            "Eutectic means easily melted, in Greek.",
    "ex": "Same three steps. An alloy with forty percent tin at one hundred and fifty degrees. Phases: alpha plus beta. "
          "Tie line: alpha has eleven percent tin, beta ninety-eight. Lever rule: the fraction of alpha is ninety-eight "
          "minus forty, over ninety-eight minus eleven: zero point six seven. So beta is zero point three three.",
    "micro": "What does it look like under the microscope? At exactly the eutectic composition, the liquid freezes into "
             "thin alternating plates of alpha and beta: a lamellar eutectic structure. The atoms only need to diffuse "
             "short distances, sideways between plates.",
    "micro2": "At forty percent tin, the alloy first passes through alpha plus liquid. Big primary alpha grains grow. At one "
              "eighty-three, the remaining liquid, now at the eutectic composition, freezes as eutectic. So we see primary "
              "alpha islands in a lamellar eutectic. Just below the eutectic, the lever rule gives fifty percent of each.",
    "gibbs": "One more tool, the Gibbs phase rule. At constant pressure: F equals C minus P plus one. F is the degrees of "
             "freedom: how many variables you can change, temperature or composition, and stay in the same phase field. "
             "In a single-phase region of a binary alloy: two. In a two-phase region: one. At the eutectic point, with "
             "three phases: zero. It's fixed: an invariant point.",
    "inv": "The eutectic is one of several invariant reactions. In a eutectoid, a solid, not a liquid, splits into two "
           "solids. That's the key to steel, in the next lecture. In a peritectic, a solid and a liquid react to form a "
           "new solid.",
    "check_q": "Check yourself. Classic electronics solder was sixty-three percent tin and thirty-seven percent lead. Why "
               "that particular composition? Pause and think.",
    "check_a": "Because it's almost exactly the eutectic composition. It melts at the lowest possible temperature, one "
               "eighty-three degrees, which protects the electronic components. And it melts and freezes at one single "
               "temperature, with no pasty range, so joints set instantly. Today, lead-free tin-silver-copper solders use "
               "the same eutectic idea.",
    "summary": "Let's summarise. A phase diagram maps the equilibrium phases against temperature and composition. To read "
               "a point: find the phases, draw a tie line for their compositions, and use the lever rule for their "
               "amounts. Isomorphous systems like copper-nickel mix completely. Eutectic systems like lead-tin have a "
               "lowest melting point, where a liquid becomes two solids. And the phase rule counts the degrees of "
               "freedom.",
    "next": "Next, two step-by-step workshops: tie lines and the lever rule, then eutectic microstructures. After that, "
            "lecture eight: the most important phase diagram of all, iron-carbon, and steels. This is The Science Lantern.",
}
CAPS = {
    "rule1": "60 wt% Ni, 1100 °C → α only.   35 wt% Ni, 1250 °C → L + α.",
    "rule2": "Tie line at 1250 °C: CL = 31.5 wt% Ni,  Cα = 42.5 wt% Ni.",
    "rule3": "Lever rule: WL = (Cα − C0)/(Cα − CL) = (42.5 − 35)/(42.5 − 31.5) = 0.68;  Wα = 0.32.",
    "eut": "Pb–Sn eutectic: 183 °C, 61.9 wt% Sn (Callister Fig. 9.8).",
    "eut2": "Eutectic reaction: L (61.9 Sn) → α (18.3 Sn) + β (97.8 Sn) at 183 °C.",
    "ex": "40 wt% Sn, 150 °C: Cα = 11, Cβ = 98 wt% Sn.  Wα = (98 − 40)/(98 − 11) = 0.67,  Wβ = 0.33.",
    "micro2": "Just below 183 °C: primary α = (61.9 − 40)/(61.9 − 18.3) = 0.50; eutectic = 0.50.",
    "gibbs": "Gibbs phase rule (constant pressure): F = C − P + 1.  Eutectic: F = 2 − 3 + 1 = 0.",
    "inv": "Eutectic L → α + β.  Eutectoid γ → α + β.  Peritectic α + L → β.",
}


class L07PhaseDiagrams(MetLecture):
    NUM, TITLE, SUBTITLE = 7, "Phase Diagrams", "reading the maps of alloys"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 9",
               "D.A. Porter, K.E. Easterling & M.Y. Sherif, Phase Transformations in Metals and Alloys, 3rd ed., CRC Press (2009)",
               "ASM Handbook Vol. 3, Alloy Phase Diagrams, ASM International (2016)",
               "Diagrams drawn schematically through Callister's key points"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def construct(self):
        self.setup_lecture()

        # ---- intro: sugar in tea --------------------------------------------------------------------------------------
        cup = VGroup(Line(LEFT * 1.3 + UP * 1.2, LEFT * 1.0 + DOWN * 1.6), Line(LEFT * 1.0 + DOWN * 1.6, RIGHT * 1.0 + DOWN * 1.6),
                     Line(RIGHT * 1.0 + DOWN * 1.6, RIGHT * 1.3 + UP * 1.2)).set_stroke(WHITE, 5).move_to(LEFT * 3.2 + DOWN * 0.2)
        tea = Polygon(LEFT * 1.25 + UP * 0.8, LEFT * 1.0 + DOWN * 1.6, RIGHT * 1.0 + DOWN * 1.6, RIGHT * 1.25 + UP * 0.8,
                      fill_color="#A04000", fill_opacity=0.55, stroke_width=0).move_to(cup.get_center() + DOWN * 0.2)
        rng = np.random.default_rng(3)
        piles = VGroup(*[Square(0.13, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(cup.get_bottom() + UP * (0.12 + 0.11 * (k // 9)) + RIGHT * (-0.8 + 0.2 * (k % 9)))
                         for k in range(18)])
        drops = VGroup(*[Square(0.13, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(cup.get_top() + UP * 0.5 + RIGHT * rng.uniform(-0.6, 0.6)) for _ in range(6)])
        it = VGroup(T("dissolves...", 30, WHITE, HEAVY), T("limit reached: crystals settle", 30, GOLD, HEAVY),
                    T("hotter → limit goes up", 30, RED_M, HEAVY), T("phase diagram = map of these limits", 30, L_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(RIGHT * 2.8)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(Create(cup), FadeIn(tea), run_time=0.8)
            for d in drops[:3]:
                self.play(d.animate.move_to(tea.get_center()).set_opacity(0), run_time=0.45)
            self.play(FadeIn(it[0]), run_time=0.4)
            self.at(t, 0.2)
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.8) for p in piles], lag_ratio=0.05), FadeIn(it[1]), run_time=1.2)
            self.at(t, 0.42)
            self.play(tea.animate.set_fill("#E74C3C", 0.55), FadeOut(piles[9:]), FadeIn(it[2]), run_time=1.0)
            self.at(t, 0.55)
            self.play(FadeIn(it[3]), run_time=0.6)
            self.at(t, 0.75)
            self.play(FadeOut(VGroup(cup, tea, piles[:9], it)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][6], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["define components, phases and equilibrium",
                              "read a binary phase diagram",
                              "find phases, compositions (tie line) and amounts (lever rule)",
                              "describe a eutectic system and its microstructures",
                              "use the Gibbs phase rule"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. definitions ----------------------------------------------------------------------------------------------
        df = self.table(["term", "meaning", "example"],
                        [["component", "a pure substance", "Cu, Ni"], ["phase", "uniform structure and composition", "liquid; FCC α"],
                         ["equilibrium", "lowest energy, given time", "slow cooling"], ["phase diagram", "phases vs T and composition", "Cu–Ni, Pb–Sn"]],
                        [3.0, 5.6, 3.4], size=28).move_to(DOWN * 0.1)
        with self.say("defs") as t:
            self.clear()
            self.set_chapter(1, "Vocabulary")
            self.play(FadeIn(df[0]), Create(df[1]), run_time=0.6)
            for k, f in enumerate((0.05, 0.25, 0.5, 0.7)):
                self.at(t, f)
                self.play(FadeIn(df[2 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- 2. Cu-Ni -----------------------------------------------------------------------------------------------------
        cn = CuNi(c=LEFT * 2.3 + UP * 0.05, w=6.6, h=4.0, labels=False)
        lq = T("liquidus", 24, WHITE, BOLD).next_to(cn.p(22, 1210), UP + LEFT, buff=0.05).shift(UP * 0.15)
        sd = T("solidus", 24, WHITE, BOLD).next_to(cn.p(55, 1270), DOWN + RIGHT, buff=0.1)
        iso = VGroup(T("isomorphous system", 30, GOLD, HEAVY), T("Cu and Ni: both FCC,\nsimilar atom size", 24, WHITE, BOLD),
                     T("→ mix at every\n    composition", 24, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.6 + UP * 0.6)
        with self.say("cuni") as t:
            self.clear()
            self.set_chapter(2, "An isomorphous system: Cu–Ni")
            self.play(Create(cn.ax), FadeIn(cn.xt), FadeIn(cn.yt), FadeIn(cn.xl), FadeIn(cn.yl), FadeIn(cn.ends), run_time=0.8)
            self.play(FadeIn(iso[0]), FadeIn(iso[1]), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(iso[2]), run_time=0.5)
            self.at(t, 0.45)
            self.play(FadeIn(cn.Lreg), Create(cn.liq), FadeIn(lq), FadeIn(cn.rlab[0]), run_time=1.0)
            self.at(t, 0.65)
            self.play(FadeIn(cn.Areg), Create(cn.sol), FadeIn(sd), FadeIn(cn.rlab[1]), run_time=1.0)
            self.at(t, 0.85)
            self.play(FadeIn(cn.LAreg), FadeIn(cn.rlab[2]), run_time=0.7)

        pA = VGroup(Dot(cn.p(60, 1100), color=WHITE, radius=0.09), T("A", 24, WHITE, HEAVY))
        pA[1].next_to(pA[0], UR, buff=0.05)
        pB = VGroup(Dot(cn.p(35, 1250), color=WHITE, radius=0.09), T("B", 24, WHITE, HEAVY))
        pB[1].next_to(pB[0], UL, buff=0.05)
        r1 = VGroup(chip("STEP 1", "#5DADE2", 22), T("which phases?", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.2)
        r1a = T("A: 60 wt% Ni, 1100 °C → α", 24, A_COL, BOLD)
        r1b = T("B: 35 wt% Ni, 1250 °C → L + α", 24, "#D2B4DE", BOLD)
        steps = VGroup(r1, r1a, r1b).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.3 + UP * 0.3)
        with self.say("rule1") as t:
            self.play(FadeOut(iso), FadeOut(lq), FadeOut(sd), run_time=0.4)
            self.play(FadeIn(r1), run_time=0.5)
            self.at(t, 0.35)
            self.play(FadeIn(pA, scale=1.4), FadeIn(r1a), run_time=0.7)
            self.at(t, 0.7)
            self.play(FadeIn(pB, scale=1.4), FadeIn(r1b), run_time=0.7)

        cl, ca = cuni_tie(1250)
        tie = Line(cn.p(cl, 1250), cn.p(ca, 1250), stroke_color=RED_M, stroke_width=6)
        dl_ = DashedLine(cn.p(cl, 1250), cn.p(cl, 1000), stroke_color=L_COL, stroke_width=3)
        da_ = DashedLine(cn.p(ca, 1250), cn.p(ca, 1000), stroke_color=A_COL, stroke_width=3)
        cll = T("CL = 31.5", 22, L_COL, HEAVY).next_to(cn.p(cl, 1000), UP, buff=0.12).shift(LEFT * 0.55)
        cal = T("Cα = 42.5", 22, A_COL, HEAVY).next_to(cn.p(ca, 1000), UP, buff=0.12).shift(RIGHT * 0.6)
        r2 = VGroup(chip("STEP 2", "#5DADE2", 22), T("compositions: tie line", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.2)
        fitw(r2, 4.2)
        r2.next_to(steps, DOWN, buff=0.5).align_to(steps, LEFT)
        with self.say("rule2") as t:
            self.play(FadeOut(pA), FadeIn(r2), run_time=0.5)
            self.at(t, 0.2)
            self.play(Create(tie), run_time=0.9)
            self.at(t, 0.5)
            self.play(Create(dl_), FadeIn(cll), run_time=0.7)
            self.at(t, 0.75)
            self.play(Create(da_), FadeIn(cal), run_time=0.7)

        # lever rule (new screen)
        lv_c = UP * 0.6
        scale_ = 0.55
        x_of = lambda c: (c - 37) * scale_
        bar = Line(lv_c + RIGHT * x_of(31.5), lv_c + RIGHT * x_of(42.5), stroke_color=RED_M, stroke_width=10)
        fulc = Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(0.25).next_to(lv_c + RIGHT * x_of(35), DOWN, buff=0.02)
        ends = VGroup(T("CL = 31.5", 24, L_COL, HEAVY).next_to(lv_c + RIGHT * x_of(31.5), DOWN, buff=0.3),
                      T("C0 = 35", 24, WHITE, HEAVY).next_to(fulc, DOWN, buff=0.15),
                      T("Cα = 42.5", 24, A_COL, HEAVY).next_to(lv_c + RIGHT * x_of(42.5), DOWN, buff=0.3))
        armR = BraceBetweenPoints(lv_c + RIGHT * x_of(35), lv_c + RIGHT * x_of(42.5), UP, color=A_COL).shift(UP * 0.1)
        lev = VGroup(MathTex(r"W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L} = \frac{42.5 - 35}{42.5 - 31.5} = 0.68", font_size=50),
                     MathTex(r"W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L} = 0.32", font_size=50)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 1.65)
        lev[0][0][:2].set_color(L_COL)
        lev[1][0][:2].set_color(A_COL)
        r3 = VGroup(chip("STEP 3", "#5DADE2", 22), T("amounts: the lever rule", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.2).move_to(UP * 2.45)
        opp = T("opposite arm", 22, A_COL, BOLD).next_to(armR, UP, buff=0.1)
        with self.say("rule3") as t:
            self.clear()
            self.play(FadeIn(r3), run_time=0.5)
            self.play(Create(bar), FadeIn(fulc), FadeIn(ends), run_time=0.9)
            self.at(t, 0.35)
            self.play(GrowFromCenter(armR), FadeIn(opp), run_time=0.7)
            self.at(t, 0.5)
            self.play(Write(lev[0]), run_time=1.4)
            self.at(t, 0.85)
            self.play(Write(lev[1]), run_time=1.0)

        # cooling of 35 wt% Ni
        cn2 = CuNi(c=LEFT * 3.0 + UP * 0.05, w=5.6, h=4.0)
        Tt = ValueTracker(1350)
        dot = always_redraw(lambda: Dot(cn2.p(35, Tt.get_value()), color=WHITE, radius=0.1))
        path = DashedLine(cn2.p(35, 1350), cn2.p(35, 1150), stroke_color=GREY_B, stroke_width=3)
        mcs = [micro_circle(RIGHT * 3.6 + UP * 0.2, 1.15, k) for k in ("liquid", "few_alpha", "more_alpha", "all_alpha")]
        mlab = [T(s, 24, c, HEAVY).next_to(mcs[0], DOWN, buff=0.2) for s, c in (("all liquid", L_COL), ("first α crystals", A_COL),
                                                                                  ("more α", A_COL), ("polycrystalline α", A_COL))]
        cored = T("too fast → cored grains", 22, GREY_A, BOLD).next_to(mlab[3], DOWN, buff=0.15)
        Tl, Ts = 1265.6, 1221.7
        with self.say("cool") as t:
            self.clear()
            self.add(cn2)
            self.play(FadeIn(cn2), run_time=0.6)
            self.play(Create(path), FadeIn(mcs[0]), FadeIn(mlab[0]), run_time=0.6)
            self.add(dot)
            self.play(Tt.animate.set_value(Tl - 2), run_time=1.0)
            self.play(Transform(mcs[0], mcs[1]), Transform(mlab[0], mlab[1]), run_time=0.6)
            self.at(t, 0.35)
            self.play(Tt.animate.set_value(1245), run_time=1.2)
            self.play(Transform(mcs[0], mcs[2]), Transform(mlab[0], mlab[2]), run_time=0.6)
            self.at(t, 0.6)
            self.play(Tt.animate.set_value(Ts - 15), run_time=1.2)
            self.play(Transform(mcs[0], mcs[3]), Transform(mlab[0], mlab[3]), run_time=0.6)
            self.at(t, 0.82)
            self.play(FadeIn(cored), run_time=0.5)
        self.remove(dot)

        # ---- 3. eutectic Pb-Sn ----------------------------------------------------------------------------------------------
        ps = PbSn(c=LEFT * 2.3 + UP * 0.05, w=6.8, h=4.0)
        ep = Dot(ps.p(61.9, 183), color=RED_M, radius=0.12)
        epl = T("eutectic: 183 °C, 61.9 wt% Sn", 24, RED_M, HEAVY).next_to(ps.p(61.9, 183), DOWN, buff=0.25)
        info = VGroup(T("two solids:", 26, WHITE, HEAVY), T("α: Pb-rich (≤ 18.3 % Sn)", 24, A_COL, BOLD), T("β: Sn-rich (≥ 97.8 % Sn)", 24, B_COL, BOLD),
                      T("lowest T for any liquid", 24, RED_M, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.6 + UP * 0.6)
        with self.say("eut") as t:
            self.clear()
            self.set_chapter(3, "A eutectic system: Pb–Sn")
            self.play(Create(ps.ax), FadeIn(ps.xt), FadeIn(ps.yt), FadeIn(ps.xl), FadeIn(ps.yl), FadeIn(ps.ends), run_time=0.8)
            self.play(Create(ps.lines), run_time=1.4)
            self.play(FadeIn(VGroup(ps.Lreg, ps.ALreg, ps.BLreg, ps.Areg, ps.Breg, ps.ABreg)), FadeIn(ps.rlab), run_time=0.8)
            self.at(t, 0.3)
            self.play(FadeIn(info[0]), FadeIn(info[1]), run_time=0.5)
            self.play(FadeIn(info[2]), run_time=0.5)
            self.at(t, 0.62)
            self.play(FadeIn(ep, scale=2), FadeIn(epl), run_time=0.8)
            self.at(t, 0.85)
            self.play(FadeIn(info[3]), run_time=0.5)

        rx = MathTex(r"L\,(61.9\ \text{Sn})", r"\ \xrightarrow{\ \text{cool}\ }\ ", r"\alpha\,(18.3\ \text{Sn})", r"+", r"\beta\,(97.8\ \text{Sn})", font_size=56).move_to(UP * 0.4)
        rx[0].set_color(L_COL)
        rx[2].set_color(A_COL)
        rx[4].set_color(B_COL)
        rxn = VGroup(T("eutectic reaction at 183 °C", 30, GOLD, HEAVY).next_to(rx, UP, buff=0.6),
                     T("eutectic = 'easily melted' (Greek)", 26, GREY_A, BOLD).next_to(rx, DOWN, buff=0.6))
        with self.say("eut2") as t:
            self.clear()
            self.play(FadeIn(rxn[0]), run_time=0.5)
            self.at(t, 0.15)
            self.play(Write(rx), run_time=1.6)
            self.at(t, 0.8)
            self.play(FadeIn(rxn[1]), run_time=0.6)

        ps2 = PbSn(c=LEFT * 2.6 + UP * 0.05, w=6.4, h=4.0)
        pt = Dot(ps2.p(40, 150), color=WHITE, radius=0.1)
        tie2 = Line(ps2.p(11, 150), ps2.p(98, 150), stroke_color=RED_M, stroke_width=6)
        e_l = VGroup(MathTex(r"C_\alpha = 11", font_size=38, color=A_COL), MathTex(r"C_\beta = 98", font_size=38, color=B_COL)).arrange(RIGHT, buff=0.6).move_to(RIGHT * 4.0 + UP * 1.1)
        e_w = VGroup(MathTex(r"W_\alpha = \frac{98 - 40}{98 - 11} = 0.67", font_size=44), MathTex(r"W_\beta = 0.33", font_size=44)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 4.0 + DOWN * 0.6)
        e_h = VGroup(chip("EXAMPLE", GOLD, 22), T("40 wt% Sn at 150 °C", 26, WHITE, HEAVY)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 4.0 + UP * 2.5)
        e_p = T("phases: α + β", 26, WHITE, BOLD).next_to(e_l, UP, buff=0.3)
        with self.say("ex") as t:
            self.clear()
            self.add(ps2)
            self.play(FadeIn(ps2), FadeIn(e_h), run_time=0.7)
            self.play(FadeIn(pt, scale=1.5), run_time=0.5)
            self.at(t, 0.2)
            self.play(FadeIn(e_p), run_time=0.5)
            self.at(t, 0.35)
            self.play(Create(tie2), FadeIn(e_l), run_time=0.9)
            self.at(t, 0.6)
            self.play(Write(e_w[0]), run_time=1.2)
            self.at(t, 0.88)
            self.play(Write(e_w[1]), run_time=0.7)

        # microstructures
        m1 = micro_circle(LEFT * 3.2 + DOWN * 0.45, 1.3, "eutectic")
        m1l = VGroup(T("61.9 wt% Sn: eutectic", 28, GOLD, HEAVY), T("alternating α / β plates", 24, WHITE, BOLD)).arrange(DOWN, buff=0.15).next_to(m1, UP, buff=0.3)
        m1n = VGroup(T("α", 30, "#5D6D7E", HEAVY), T("β", 30, "#D5D8DC", HEAVY)).arrange(RIGHT, buff=0.6).next_to(m1, DOWN, buff=0.25)
        m2 = micro_circle(RIGHT * 3.2 + DOWN * 0.45, 1.3, "hypo")
        m2l = VGroup(T("40 wt% Sn", 28, GOLD, HEAVY), T("primary α + eutectic", 24, WHITE, BOLD)).arrange(DOWN, buff=0.15).next_to(m2, UP, buff=0.3)
        m2n = MathTex(r"W_{\alpha'} = \frac{61.9 - 40}{61.9 - 18.3} = 0.50", font_size=38).next_to(m2, DOWN, buff=0.25)
        with self.say("micro") as t:
            self.clear()
            self.set_chapter(4, "Eutectic microstructures")
            self.play(FadeIn(m1), FadeIn(m1l), run_time=1.0)
            self.at(t, 0.4)
            self.play(FadeIn(m1n), run_time=0.5)
        with self.say("micro2") as t:
            self.at(t, 0.1)
            self.play(FadeIn(m2), FadeIn(m2l), run_time=1.0)
            self.at(t, 0.75)
            self.play(Write(m2n), run_time=1.0)

        # ---- 5. Gibbs ---------------------------------------------------------------------------------------------------------
        gb = MathTex(r"F", r"=", r"C", r"-", r"P", r"+", r"1", font_size=96).move_to(UP * 1.5)
        gb[0].set_color(GOLD)
        gbn = T("F: degrees of freedom    C: components    P: phases    (constant pressure)", 22, GREY_A, BOLD).next_to(gb, DOWN, buff=0.3)
        gt = self.table(["binary alloy (C = 2)", "P", "F", "meaning"], [["single phase (L or α)", "1", "2", "change T and C freely"],
                                                                       ["two phases (L + α)", "2", "1", "choose T → compositions fixed"],
                                                                       ["eutectic point", "3", "0", "invariant: fixed T and C"]], [4.4, 1.0, 1.0, 5.4], size=26).move_to(DOWN * 1.2)
        with self.say("gibbs") as t:
            self.clear()
            self.set_chapter(5, "The Gibbs phase rule")
            self.play(Write(gb), run_time=1.0)
            self.play(FadeIn(gbn), run_time=0.5)
            self.at(t, 0.45)
            self.play(FadeIn(gt[0]), Create(gt[1]), FadeIn(gt[2]), run_time=0.7)
            self.at(t, 0.62)
            self.play(FadeIn(gt[3]), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeIn(gt[4]), run_time=0.5)

        iv = self.table(["reaction", "on cooling", "where we meet it"], [["eutectic", "L → α + β", "Pb–Sn solder"],
                                                                         ["eutectoid", "γ → α + β   (solid → 2 solids)", "steel: lecture 8"],
                                                                         ["peritectic", "α + L → β", "Fe–C, Cu–Zn"]], [3.0, 5.4, 3.6], size=28).move_to(DOWN * 0.1)
        with self.say("inv") as t:
            self.clear()
            self.play(FadeIn(iv[0]), Create(iv[1]), FadeIn(iv[2]), run_time=0.7)
            self.at(t, 0.25)
            self.play(FadeIn(iv[3], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.65)
            self.play(FadeIn(iv[4], shift=RIGHT * 0.2), run_time=0.6)

        # ---- check yourself -------------------------------------------------------------------------------------------------
        qc = self.check_card("Classic electronics solder was 63 % tin, 37 % lead.\nWhy that composition?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(6, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(T("≈ the eutectic composition (61.9 % Sn)", 32, GOLD, HEAVY),
                     T("lowest melting point, 183 °C → protects the components", 28, WHITE, BOLD),
                     T("melts and freezes at ONE temperature → joints set instantly", 28, WHITE, BOLD),
                     T("today: lead-free Sn–Ag–Cu solders, same eutectic idea", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.7)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), run_time=0.6)
            self.at(t, 0.25)
            self.play(FadeIn(ans[1]), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(ans[2]), run_time=0.6)
            self.at(t, 0.78)
            self.play(FadeIn(ans[3]), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        st = self.table(["question", "tool"],
                        [["which phases?", "find the point, read the region"], ["their compositions?", "tie line → ends"],
                         ["how much of each?", "lever rule: opposite arm / total"], ["isomorphous (Cu–Ni)", "complete solubility"],
                         ["eutectic (Pb–Sn)", "L → α + β at the lowest T"], ["degrees of freedom", "F = C − P + 1"]], [4.8, 6.6], size=28).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.12, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 7{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

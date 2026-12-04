"""Metallurgy & Materials Science, Lecture 10: Phase Transformations (16:9, narrated).

    cd manim/lectures
    manim L10_phase_transformations.py L10PhaseTransformations
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-10_phase-transformations_EN_16x9.mp4 \
        --clips media/videos/L10_phase_transformations/1080p30/L10PhaseTransformations.mp4 \
        --srt media/videos/L10_phase_transformations/1080p30/L10PhaseTransformations.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Facts and numbers (Callister ch. 10; checked with Python):
  homogeneous nucleation: dG = (4/3) pi r^3 dGv + 4 pi r^2 gamma;  r* = -2 gamma / dGv;  dG* = 16 pi gamma^3 / (3 dGv^2)
  dGv = dHf dT / Tm   (dHf < 0)  -> r* and dG* fall as undercooling dT grows (dG* ~ 1/dT^2)
  heterogeneous: dG*het = S(theta) dG*hom,  S = (2 + cos theta)(1 - cos theta)^2 / 4;  S(60 deg) = 0.156
  Avrami: y = 1 - exp(-k t^n);  rate = 1 / t0.5
  eutectoid steel TTT: schematic (ttt.py), nose ~540 C below 1 s, Ms ~220 C
  critical cooling rate for 100 % martensite in a eutectoid plain carbon steel: about 140 C/s (Callister Fig. 10.29)
"""
import math
from met_kit import *
from ttt import TTT, times, P_COL, B_COL, M_COL, A_COL

SOL, LIQ = "#F5B041", "#5DADE2"

N = {
    "intro": "Put a bottle of pure water in the freezer, carefully. It can cool below zero and still be liquid. Then you "
             "tap it, and ice races through the bottle in seconds. Why did it wait? Because a new phase has to be born "
             "before it can grow. Welcome to lecture ten: phase transformations.",
    "roadmap": "Phase diagrams told us what should form. Now we ask how, and how fast.",
    "objectives": "By the end, you'll be able to: explain nucleation and growth; derive the critical radius and energy "
                  "barrier; explain why undercooling and surfaces help; describe transformation kinetics with the Avrami "
                  "equation; and read a TTT diagram for steel, including pearlite, bainite and martensite.",
    "ng": "Every transformation has two stages. Nucleation: tiny clusters of the new phase appear. Growth: the clusters that "
          "survive get bigger, until the old phase is used up. Both need a driving force. Below the melting point, the "
          "solid has lower free energy than the liquid. The further below, the bigger the push. That gap is the "
          "undercooling, delta T.",
    "hom": "Imagine a tiny spherical solid cluster of radius r, inside the liquid. Two terms compete. The volume term is "
           "negative, and grows like r cubed: the solid is more stable. The surface term is positive, and grows like r "
           "squared: making an interface costs energy.",
    "hom2": "Add them, and the total has a hump. Small clusters, below the critical radius r star, lower their energy by "
            "shrinking, so they dissolve. Clusters bigger than r star lower their energy by growing: they become stable "
            "nuclei. The height of the hump, delta G star, is the energy barrier.",
    "hom3": "Setting the slope to zero gives r star equals minus two gamma over delta G v, and delta G star equals sixteen pi "
            "gamma cubed, over three delta G v squared. And delta G v equals the latent heat times the undercooling, over "
            "the melting temperature. More undercooling: a smaller critical nucleus, and a barrier that drops like one "
            "over delta T squared.",
    "het": "In practice, nuclei rarely form in the middle of the liquid. They form on surfaces: mould walls, impurity "
           "particles, grain boundaries. A nucleus shaped like a cap, with contact angle theta, needs fewer atoms. The "
           "barrier is multiplied by S of theta. For sixty degrees, S is zero point one five six: about six times easier.",
    "het2": "That's why clouds need dust to make rain, why a scratch in a glass starts bubbles, and why foundries add grain "
            "refiners to aluminium: millions of nucleation sites give many small grains, and a stronger casting.",
    "kin": "Now the overall speed. The fraction transformed, y, follows an S-curve in time: slow at first, while nuclei "
           "form, then fast as they grow, then slow again as the grains run into each other. The Avrami equation "
           "describes it: y equals one minus the exponential of minus k t to the n. We define the rate as one over the "
           "time to reach fifty percent.",
    "kin2": "Temperature does two opposite things. Just below the transformation temperature, the driving force is tiny: "
            "nucleation is slow. Far below, the driving force is huge, but atoms diffuse slowly. The fastest "
            "transformation is in between. That's why transformation curves look like a C, with a nose.",
    "ttt": "For steel, we plot those C-curves on a TTT diagram: time, temperature, transformation. This one is for a "
           "eutectoid steel, cooled instantly to a temperature and held there. The left curve marks the start of the "
           "transformation, the right curve the finish. Time is on a log scale.",
    "ttt2": "Above the nose, around five hundred forty degrees, austenite becomes pearlite: coarse just below seven "
            "twenty-seven, finer at lower temperatures. Below the nose, it becomes bainite: fine needles of ferrite with "
            "tiny cementite particles, strong and tough.",
    "ttt3": "And below M s, about two hundred twenty degrees here, martensite forms. It doesn't depend on time at all: it "
            "depends only on temperature. Fifty percent at M fifty, ninety percent at M ninety. We call it athermal.",
    "path": "Let's follow one path. Quench to six hundred fifty degrees. Wait three seconds: nothing yet. At fifteen seconds, "
            "half the austenite has become fine pearlite. After about a minute, it's all pearlite. Now quench to room "
            "temperature: fine pearlite stays.",
    "cct": "Real parts cool continuously, not in steps. Continuous cooling diagrams shift the curves to longer times and "
           "lower temperatures. For a plain eutectoid steel, cooling faster than about one hundred forty degrees per "
           "second misses the nose entirely, and gives one hundred percent martensite. That's the critical cooling rate, "
           "and it's why the surface and core of a thick part can end up different.",
    "check_q": "Check yourself. Foundries add a little titanium and boron to molten aluminium before casting. The "
               "particles don't change the alloy's composition much. Why do it? Pause and think.",
    "check_a": "They are heterogeneous nucleation sites. Each particle lowers the nucleation barrier, so many grains start "
               "at once. Many grains means small grains, and by Hall-Petch, a stronger and tougher casting. Nucleation "
               "control is grain-size control.",
    "summary": "Let's summarise. Transformations need nucleation and growth. A nucleus must beat a barrier: r star equals "
               "minus two gamma over delta G v, and the barrier falls with undercooling. Surfaces lower it further. The "
               "fraction transformed follows the Avrami S-curve. And in steel, the TTT diagram shows when we get "
               "pearlite, bainite, or athermal martensite.",
    "next": "Next, two step-by-step workshops: nucleation calculations, and Avrami kinetics with TTT paths. Then lecture "
            "eleven: failure. This is The Science Lantern.",
}
CAPS = {
    "hom3": "r* = −2γ/ΔGv,   ΔG* = 16πγ³/(3ΔGv²),   ΔGv = ΔHf ΔT / Tm.",
    "het": "ΔG*het = S(θ) ΔG*hom,  S(θ) = (2 + cos θ)(1 − cos θ)²/4;  S(60°) = 0.156.",
    "kin": "Avrami: y = 1 − exp(−k tⁿ).  Rate = 1/t0.5.",
    "ttt3": "Martensite: athermal. Ms ≈ 220 °C on this schematic diagram (after Callister Fig. 10.22).",
    "path": "650 °C: start ≈ 3 s, 50 % ≈ 15 s, finish ≈ 1 min (schematic diagram).",
    "cct": "Critical cooling rate, eutectoid plain carbon steel: about 140 °C/s (Callister Fig. 10.29).",
}


class L10PhaseTransformations(MetLecture):
    NUM, TITLE, SUBTITLE = 10, "Phase Transformations", "how new phases are born, and how fast"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 10",
               "D.A. Porter, K.E. Easterling & M.Y. Sherif, Phase Transformations in Metals and Alloys, 3rd ed., CRC Press (2009), ch. 4-5",
               "M. Avrami, Kinetics of phase change, J. Chem. Phys. 7 (1939) 1103; 8 (1940) 212",
               "TTT diagram drawn schematically after Callister Fig. 10.22"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def construct(self):
        self.setup_lecture()

        # ---- intro: supercooled water ----------------------------------------------------------------------------------
        bottle = VGroup(RoundedRectangle(width=1.6, height=3.2, corner_radius=0.3, stroke_color=WHITE, stroke_width=5),
                        Rectangle(width=0.6, height=0.5, stroke_color=WHITE, stroke_width=5)).arrange(UP, buff=0).move_to(LEFT * 3.2 + DOWN * 0.1)
        water = RoundedRectangle(width=1.5, height=2.9, corner_radius=0.27, fill_color=LIQ, fill_opacity=0.45, stroke_width=0).move_to(bottle[0])
        th = T("−5 °C  and still liquid", 28, LIQ, HEAVY).move_to(RIGHT * 2.6 + UP * 1.2)
        tap = T("tap!", 40, GOLD, HEAVY).next_to(bottle, UP, buff=0.3).shift(RIGHT * 0.9)
        rng = np.random.default_rng(4)
        ice = VGroup()
        for k in range(42):
            y = 1.35 - k * 0.065
            ice.add(Line(bottle[0].get_center() + np.array([-0.7, y, 0]), bottle[0].get_center() + np.array([0.7, y + rng.uniform(-0.05, 0.05), 0]),
                         stroke_color=WHITE, stroke_width=3, stroke_opacity=0.7))
        why = T("why did it wait?", 30, WHITE, HEAVY).move_to(RIGHT * 2.6 + DOWN * 0.4)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(Create(bottle), FadeIn(water), run_time=0.8)
            self.at(t, 0.15)
            self.play(FadeIn(th), run_time=0.6)
            self.at(t, 0.42)
            self.play(FadeIn(tap, scale=1.5), run_time=0.4)
            self.play(LaggedStart(*[Create(l) for l in ice], lag_ratio=0.04), water.animate.set_fill(WHITE, 0.6), run_time=1.6)
            self.at(t, 0.6)
            self.play(FadeIn(why), run_time=0.5)
            self.at(t, 0.8)
            self.play(FadeOut(VGroup(bottle, water, ice, th, tap, why)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][9], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["explain nucleation and growth",
                              "find the critical radius r* and barrier ΔG*",
                              "explain why undercooling and surfaces help",
                              "use the Avrami equation for kinetics",
                              "read a TTT diagram: pearlite, bainite, martensite"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. nucleation and growth --------------------------------------------------------------------------------------
        box = lambda c: Square(2.6, stroke_color=WHITE, stroke_width=3, fill_color=LIQ, fill_opacity=0.2).move_to(c)
        b1, b2, b3 = box(LEFT * 4.2 + UP * 0.6), box(UP * 0.6), box(RIGHT * 4.2 + UP * 0.6)
        pos = [(-0.7, 0.6), (0.6, 0.3), (-0.2, -0.7), (0.75, -0.75)]
        n1 = VGroup(*[Dot(b1.get_center() + np.array([x, y, 0]), radius=0.08, color=SOL) for x, y in pos])
        n2 = VGroup(*[Circle(0.42, fill_color=SOL, fill_opacity=0.9, stroke_width=0).move_to(b2.get_center() + np.array([x, y, 0])) for x, y in pos])
        n3 = Square(2.6, fill_color=SOL, fill_opacity=0.9, stroke_color=WHITE, stroke_width=3).move_to(b3)
        gb = VGroup(Line(b3.get_center() + LEFT * 1.3 + UP * 0.1, b3.get_center() + RIGHT * 0.1), Line(b3.get_center() + RIGHT * 0.1, b3.get_center() + UP * 1.3 + RIGHT * 0.4),
                    Line(b3.get_center() + RIGHT * 0.1, b3.get_center() + DOWN * 1.3 + RIGHT * 0.3)).set_stroke("#7E5109", 4)
        labs = VGroup(*[T(s, 24, WHITE, HEAVY).next_to(b, DOWN, buff=0.2) for s, b in (("1. nucleation", b1), ("2. growth", b2), ("3. complete", b3))])
        dT = T("driving force grows with undercooling ΔT = Tm − T", 26, GOLD, HEAVY).move_to(DOWN * 2.2)
        with self.say("ng") as t:
            self.clear()
            self.set_chapter(1, "Nucleation and growth")
            self.play(FadeIn(VGroup(b1, b2, b3)), run_time=0.6)
            self.at(t, 0.1)
            self.play(FadeIn(n1, scale=0.3), FadeIn(labs[0]), run_time=0.7)
            self.at(t, 0.25)
            self.play(FadeIn(n2), FadeIn(labs[1]), run_time=0.8)
            self.at(t, 0.4)
            self.play(FadeIn(n3), Create(gb), FadeIn(labs[2]), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(dT), run_time=0.6)

        # ---- 2. homogeneous nucleation ----------------------------------------------------------------------------------------
        gax = Axes(x_range=[0, 3, 1], y_range=[-3, 3, 1], x_length=6.4, y_length=4.2, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 2.6 + DOWN * 0.15)
        gxl = T("cluster radius r", 22, GREY_A, BOLD).next_to(gax.c2p(3, 0), DOWN, buff=0.15).shift(LEFT * 0.9)
        gyl = T("ΔG", 24, GREY_A, BOLD).next_to(gax.y_axis, UP, buff=0.1)
        surf = gax.plot(lambda r: 1.5 * r ** 2, x_range=[0, 1.41], color="#EC7063", stroke_width=5)
        vol = gax.plot(lambda r: -1.0 * r ** 3, x_range=[0, 1.44], color=LIQ, stroke_width=5)
        tot = gax.plot(lambda r: 1.5 * r ** 2 - r ** 3, x_range=[0, 2.15], color=WHITE, stroke_width=7)
        sl = MathTex(r"+4\pi r^2\gamma", font_size=38, color="#EC7063").next_to(gax.c2p(1.35, 2.7), RIGHT, buff=0.1)
        vl = MathTex(r"\tfrac{4}{3}\pi r^3 \Delta G_v", font_size=38, color=LIQ).next_to(gax.c2p(1.44, -2.9), LEFT, buff=0.15)
        rs = DashedLine(gax.c2p(1, 0), gax.c2p(1, 0.5), stroke_color=GOLD, stroke_width=3)
        rsl = MathTex(r"r^*", font_size=40, color=GOLD).next_to(gax.c2p(1, 0), DOWN, buff=0.12)
        gs = MathTex(r"\Delta G^*", font_size=40, color=GOLD).next_to(gax.c2p(1, 0.5), UP, buff=0.12)
        side = VGroup(T("r below r*: shrinks, dissolves", 24, "#EC7063", HEAVY), T("r above r*: grows, stable nucleus", 24, "#58D68D", HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 4.0 + UP * 0.9)
        with self.say("hom") as t:
            self.clear()
            self.set_chapter(2, "Homogeneous nucleation")
            self.play(Create(gax), FadeIn(gxl), FadeIn(gyl), run_time=0.7)
            self.at(t, 0.2)
            self.play(Create(vol), FadeIn(vl), run_time=1.0)
            self.at(t, 0.6)
            self.play(Create(surf), FadeIn(sl), run_time=1.0)
        with self.say("hom2") as t:
            self.play(Create(tot), run_time=1.2)
            self.at(t, 0.15)
            self.play(Create(rs), FadeIn(rsl), run_time=0.6)
            self.at(t, 0.22)
            self.play(FadeIn(side[0]), run_time=0.5)
            self.at(t, 0.5)
            self.play(FadeIn(side[1]), run_time=0.5)
            self.at(t, 0.8)
            self.play(FadeIn(gs), Indicate(gs, color=GOLD), run_time=0.8)

        eqs = VGroup(MathTex(r"r^* = -\frac{2\gamma}{\Delta G_v}", font_size=54, color=GOLD),
                     MathTex(r"\Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta G_v^2}", font_size=54, color=GOLD),
                     MathTex(r"\Delta G_v = \frac{\Delta H_f\,\Delta T}{T_m}", font_size=50)).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.9 + DOWN * 0.3)
        more = T("bigger ΔT → smaller r*, ΔG* ∝ 1/ΔT²", 24, WHITE, HEAVY).move_to(DOWN * 2.45)
        with self.say("hom3") as t:
            self.play(FadeOut(side), run_time=0.4)
            self.play(Write(eqs[0]), run_time=1.0)
            self.at(t, 0.25)
            self.play(Write(eqs[1]), run_time=1.2)
            self.at(t, 0.5)
            self.play(Write(eqs[2]), run_time=1.0)
            self.at(t, 0.75)
            self.play(FadeIn(more), run_time=0.6)

        # ---- 3. heterogeneous nucleation ---------------------------------------------------------------------------------------
        wall = Line(LEFT * 6.0 + DOWN * 0.6, LEFT * 0.4 + DOWN * 0.6, stroke_color=GREY_B, stroke_width=8)
        wallf = Rectangle(width=5.6, height=0.6, fill_color=GREY_D, fill_opacity=1, stroke_width=0).next_to(wall, DOWN, buff=0)
        cap = Arc(radius=1.6, start_angle=PI / 6, angle=2 * PI / 3, arc_center=LEFT * 3.2 + DOWN * 1.4, stroke_color=SOL, stroke_width=6)
        capf = Intersection(Circle(1.6).move_to(LEFT * 3.2 + DOWN * 1.4), Rectangle(width=5, height=3).move_to(LEFT * 3.2 + UP * 0.9), fill_color=SOL, fill_opacity=0.6, stroke_width=0)
        tang = Line(LEFT * 3.2 + DOWN * 1.4 + 1.6 * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]), LEFT * 3.2 + DOWN * 1.4 + 1.6 * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]) + 1.0 * np.array([-np.sin(PI / 6), np.cos(PI / 6), 0]),
                    stroke_color=WHITE, stroke_width=3)
        thl = MathTex(r"\theta", font_size=44).move_to(LEFT * 3.2 + DOWN * 1.4 + 1.6 * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]) + LEFT * 0.2 + UP * 0.32)
        lbl = VGroup(T("liquid", 24, LIQ, HEAVY).move_to(LEFT * 4.8 + UP * 1.4), T("solid cap", 22, SOL, HEAVY).move_to(LEFT * 3.2 + DOWN * 0.25),
                     T("wall or particle", 22, GREY_A, HEAVY).next_to(wallf, DOWN, buff=0.15))
        he = VGroup(MathTex(r"\Delta G^*_{het} = S(\theta)\,\Delta G^*_{hom}", font_size=46),
                    MathTex(r"S(\theta) = \frac{(2+\cos\theta)(1-\cos\theta)^2}{4}", font_size=44),
                    MathTex(r"S(60^\circ) = 0.156", font_size=46, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.4 + UP * 0.4)
        with self.say("het") as t:
            self.clear()
            self.set_chapter(3, "Heterogeneous nucleation")
            self.play(Create(wall), FadeIn(wallf), FadeIn(lbl[0]), FadeIn(lbl[2]), run_time=0.7)
            self.at(t, 0.3)
            self.play(FadeIn(capf), Create(cap), FadeIn(lbl[1]), run_time=0.9)
            self.play(Create(tang), FadeIn(thl), run_time=0.6)
            self.at(t, 0.55)
            self.play(Write(he[0]), run_time=1.0)
            self.play(Write(he[1]), run_time=1.0)
            self.at(t, 0.85)
            self.play(Write(he[2]), run_time=0.8)
        ex = VGroup(T("clouds need dust for rain", 26, WHITE, BOLD), T("bubbles start on a scratch", 26, WHITE, BOLD),
                    T("grain refiners → many small grains", 26, GOLD, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.4 + DOWN * 1.55)
        with self.say("het2") as t:
            self.play(he.animate.scale(0.75).move_to(RIGHT * 3.4 + UP * 1.2), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.55)):
                self.at(t, f)
                self.play(FadeIn(ex[k], shift=RIGHT * 0.2), run_time=0.5)

        # ---- 4. kinetics -------------------------------------------------------------------------------------------------------
        kax = Axes(x_range=[0, 10, 2], y_range=[0, 1, 0.5], x_length=6.0, y_length=3.6, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 2.8 + DOWN * 0.1)
        kxl = T("time", 22, GREY_A, BOLD).next_to(kax.c2p(10, 0), DOWN, buff=0.15).shift(LEFT * 0.4)
        kyl = T("fraction transformed y", 22, GREY_A, BOLD).next_to(kax.y_axis, UP, buff=0.12).align_to(kax.y_axis, LEFT)
        kyt = VGroup(*[T(s, 20, GREY_A).next_to(kax.c2p(0, v), LEFT, buff=0.1) for s, v in (("0", 0), ("0.5", 0.5), ("1", 1))])
        k_, n_ = math.log(2) / 4 ** 3, 3
        sc = kax.plot(lambda x: 1 - math.exp(-k_ * x ** n_), x_range=[0, 10], color=GOLD, stroke_width=6)
        half = VGroup(DashedLine(kax.c2p(0, 0.5), kax.c2p(4, 0.5), stroke_color=WHITE, stroke_width=2), DashedLine(kax.c2p(4, 0.5), kax.c2p(4, 0), stroke_color=WHITE, stroke_width=2))
        t05 = MathTex(r"t_{0.5}", font_size=36).next_to(kax.c2p(4, 0), DOWN, buff=0.12)
        av = VGroup(MathTex(r"y = 1 - \exp(-k\,t^n)", font_size=52, color=GOLD), MathTex(r"\text{rate} = \frac{1}{t_{0.5}}", font_size=48)).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.9 + UP * 0.3)
        ph = VGroup(T("nucleation", 20, WHITE, BOLD).next_to(kax.c2p(1.6, 0.05), UP, buff=0.1), T("growth", 20, WHITE, BOLD).next_to(kax.c2p(4.6, 0.5), RIGHT, buff=0.1),
                    T("impingement", 20, WHITE, BOLD).next_to(kax.c2p(8, 0.98), DOWN, buff=0.15))
        with self.say("kin") as t:
            self.clear()
            self.set_chapter(4, "Kinetics: the S-curve")
            self.play(Create(kax), FadeIn(kxl), FadeIn(kyl), FadeIn(kyt), run_time=0.7)
            self.play(Create(sc), run_time=1.6)
            self.at(t, 0.15)
            self.play(FadeIn(ph[0]), run_time=0.4)
            self.at(t, 0.25)
            self.play(FadeIn(ph[1]), run_time=0.4)
            self.at(t, 0.38)
            self.play(FadeIn(ph[2]), run_time=0.4)
            self.at(t, 0.55)
            self.play(Write(av[0]), run_time=1.2)
            self.at(t, 0.85)
            self.play(Create(half), FadeIn(t05), Write(av[1]), run_time=1.0)

        cax = Axes(x_range=[0, 1, 1], y_range=[0, 1, 1], x_length=5.2, y_length=4.0, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 3.0 + DOWN * 0.1)
        cxl = T("transformation rate", 22, GREY_A, BOLD).next_to(cax.x_axis, DOWN, buff=0.15)
        cyl = T("T", 24, GREY_A, BOLD).next_to(cax.y_axis, UP, buff=0.1)
        cc = cax.plot_parametric_curve(lambda s: np.array([0.9 * math.sin(math.pi * s) ** 1.5, 0.95 - 0.85 * s, 0]), t_range=[0, 1], color=GOLD, stroke_width=7)
        tel = DashedLine(cax.c2p(0, 0.95), cax.c2p(1, 0.95), stroke_color=WHITE, stroke_width=2)
        notes = VGroup(T("just below Te: small driving force → slow", 22, "#EC7063", HEAVY).next_to(cax.c2p(0.32, 0.86), RIGHT, buff=0.1),
                       T("nose: fastest", 24, GOLD, HEAVY).next_to(cax.c2p(0.9, 0.52), RIGHT, buff=0.15),
                       T("low T: slow diffusion → slow", 22, LIQ, HEAVY).next_to(cax.c2p(0.3, 0.14), RIGHT, buff=0.1))
        with self.say("kin2") as t:
            self.clear()
            self.play(Create(cax), FadeIn(cxl), FadeIn(cyl), Create(tel), run_time=0.7)
            self.at(t, 0.05)
            self.play(FadeIn(notes[0]), run_time=0.5)
            self.at(t, 0.3)
            self.play(FadeIn(notes[2]), run_time=0.5)
            self.at(t, 0.55)
            self.play(Create(cc), run_time=1.4)
            self.play(FadeIn(notes[1]), run_time=0.5)

        # ---- 5. TTT diagram ------------------------------------------------------------------------------------------------------
        td = TTT(c=LEFT * 1.6 + DOWN * 0.05, w=8.6, h=4.3)
        tdi = VGroup(T("eutectoid steel", 24, GOLD, HEAVY), T("cool instantly, then hold", 20, WHITE, BOLD), T("schematic, after Callister", 18, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 5.0 + UP * 2.0)
        with self.say("ttt") as t:
            self.clear()
            self.set_chapter(5, "The TTT diagram")
            self.play(Create(td.ax), FadeIn(td.xt), FadeIn(td.yt), FadeIn(td.xl), FadeIn(td.yl), FadeIn(td.te), FadeIn(td.tel), FadeIn(tdi), run_time=0.9)
            self.at(t, 0.42)
            self.play(Create(td.start), FadeIn(td.rlab[0]), run_time=1.2)
            self.at(t, 0.62)
            self.play(Create(td.finish), Create(td.half), run_time=1.2)
        with self.say("ttt2") as t:
            self.play(FadeIn(td.rlab[1]), FadeIn(td.rlab[2]), run_time=0.8)
            self.at(t, 0.55)
            self.play(FadeIn(td.rlab[3]), FadeIn(td.rlab[4]), run_time=0.8)
        with self.say("ttt3") as t:
            self.play(Create(td.ms[0]), FadeIn(td.msl[0]), FadeIn(td.rlab[5]), run_time=0.9)
            self.at(t, 0.55)
            self.play(Create(td.ms[1:]), FadeIn(td.msl[1:]), run_time=0.8)

        ts_, th_, tf_ = times(650)
        dot = Dot(td.p(0.1, 727), color=WHITE, radius=0.1)
        trace = TracedPath(dot.get_center, stroke_color=RED_M, stroke_width=6)
        self.add(trace)
        pth = VGroup(T("650 °C path:", 22, RED_M, HEAVY), T(f"start ≈ {ts_:.0f} s", 20, WHITE, BOLD), T(f"50 % ≈ {th_:.0f} s", 20, WHITE, BOLD),
                     T("finish ≈ 1 min", 20, WHITE, BOLD), T("→ fine pearlite", 22, P_COL, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 5.15 + DOWN * 0.4)
        with self.say("path") as t:
            self.play(FadeIn(dot), FadeIn(pth[0]), run_time=0.4)
            self.play(dot.animate.move_to(td.p(0.1, 650)), run_time=0.5)
            self.play(dot.animate.move_to(td.p(ts_, 650)), FadeIn(pth[1]), run_time=1.0)
            self.at(t, 0.3)
            self.play(dot.animate.move_to(td.p(th_, 650)), FadeIn(pth[2]), run_time=1.0)
            self.at(t, 0.5)
            self.play(dot.animate.move_to(td.p(tf_ * 1.2, 650)), FadeIn(pth[3]), run_time=1.0)
            self.at(t, 0.72)
            self.play(dot.animate.move_to(td.p(tf_ * 1.2, 25)), run_time=0.6)
            self.play(FadeIn(pth[4]), run_time=0.5)
        trace.clear_updaters()

        # ---- 6. continuous cooling ----------------------------------------------------------------------------------------------
        td2 = TTT(c=LEFT * 1.6 + DOWN * 0.05, w=8.6, h=4.3, labels=False)
        fl = Line(td2.lc(-1, 727), td2.lc(-0.25, 25), stroke_color=M_COL, stroke_width=7)
        sl = Line(td2.lc(-1, 727), td2.lc(2.0, 25), stroke_color=P_COL, stroke_width=7)
        fll = T("fast → martensite", 20, M_COL, HEAVY).next_to(td2.lc(-0.3, 60), RIGHT, buff=0.15)
        sll = T("slow: crosses the nose → pearlite", 22, P_COL, HEAVY).next_to(td2.lc(1.6, 530), RIGHT, buff=0.3)
        crit = VGroup(T("critical cooling rate", 26, GOLD, HEAVY), T("≈ 140 °C/s for eutectoid steel", 22, WHITE, BOLD), T("(Callister)", 18, GREY_A, BOLD),
                      T("thick part: surface ≠ core", 22, "#EC7063", HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fitw(crit, 3.4).move_to(RIGHT * 5.0 + DOWN * 0.6).to_edge(RIGHT, buff=0.35)
        with self.say("cct") as t:
            self.clear()
            self.set_chapter(6, "Continuous cooling")
            self.add(td2)
            self.play(FadeIn(td2), run_time=0.7)
            self.at(t, 0.3)
            self.play(Create(sl), FadeIn(sll), run_time=1.0)
            self.at(t, 0.45)
            self.play(Create(fl), FadeIn(fll), run_time=1.0)
            self.at(t, 0.62)
            self.play(FadeIn(crit[:3]), run_time=0.7)
            self.at(t, 0.85)
            self.play(FadeIn(crit[3]), run_time=0.5)

        # ---- check yourself -------------------------------------------------------------------------------------------------
        qc = self.check_card("Foundries add a little Ti and B to molten aluminium.\nThe composition barely changes. Why do it?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(7, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(T("the particles are heterogeneous nucleation sites", 30, GOLD, HEAVY),
                     T("lower barrier → many grains start at once", 28, WHITE, BOLD),
                     T("many grains → small grains → stronger (Hall–Petch)", 28, WHITE, BOLD),
                     T("nucleation control = grain-size control", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.7)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(ans[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(ans[2]), run_time=0.6)
            self.at(t, 0.82)
            self.play(FadeIn(ans[3]), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        sm = self.table(["idea", "key result"],
                        [["nucleation barrier", "r* = −2γ/ΔGv,  ΔG* = 16πγ³/(3ΔGv²)"], ["undercooling", "ΔG* ∝ 1/ΔT²"],
                         ["heterogeneous", "ΔG*het = S(θ) ΔG*hom"], ["kinetics", "y = 1 − exp(−k tⁿ),  rate = 1/t0.5"],
                         ["TTT, above the nose", "pearlite (coarse → fine)"], ["TTT, below the nose", "bainite"], ["below Ms", "martensite (athermal)"]],
                        [4.4, 7.4], size=24).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(FadeIn(sm[0]), Create(sm[1]), run_time=0.6)
            for r in sm[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.1, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 10{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

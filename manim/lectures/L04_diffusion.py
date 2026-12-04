"""Metallurgy & Materials Science, Lecture 04: Diffusion (16:9, narrated).

    cd manim/lectures
    manim L04_diffusion.py L04Diffusion
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-04_diffusion_EN_16x9.mp4 \
        --clips media/videos/L04_diffusion/1080p30/L04Diffusion.mp4 --srt media/videos/L04_diffusion/1080p30/L04Diffusion.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Numbers (checked with Python):
  Fick I : D = 3.0e-11 m2/s, C = 1.2 -> 0.8 kg/m3 over 5 mm -> J = 2.4e-9 kg/(m2 s)
  Arrhenius, C in gamma-Fe: D0 = 2.3e-5 m2/s, Qd = 148 kJ/mol; 950 C -> Qd/RT = 14.56 -> D = 1.1e-11 m2/s
  Fick II (carburizing): C0 = 0.25, Cs = 1.20, Cx = 0.80 wt% at x = 0.5 mm -> erf(z) = 0.4211 -> z = 0.392
                         t = (x / 2z)^2 / D = 3.7e4 s = 10.3 h
  500 C: C in alpha-Fe 1.4e-12 vs Fe in alpha-Fe 3.1e-21 m2/s (ratio ~ 4e8)
"""
from met_kit import *
from scipy.special import erfc

FE = "#9AA5B1"
CU = "#E59866"
NI = "#AEB6BF"
HOT = "#F5B041"

N = {
    "intro": "A car gear has to do two jobs at once. Its surface must be hard, so the teeth don't wear away. But its core "
             "must be tough, so the teeth don't snap. How can one piece of steel be both? We bake it in a carbon-rich gas, "
             "and let carbon atoms walk into the surface. That walking of atoms through a solid is called diffusion. "
             "Welcome to lecture four.",
    "roadmap": "Last time we met vacancies. Today we see what they are for: they let atoms move.",
    "objectives": "By the end you'll be able to: explain the two atomic mechanisms of diffusion; use Fick's first law for "
                  "steady-state flow; use Fick's second law and the error function for carburizing; calculate how the "
                  "diffusion coefficient changes with temperature; and say why some paths are faster than others.",
    "couple": "Start with an experiment. Clamp a block of copper against a block of nickel, and heat them for a long time. "
              "Then look at the interface. Copper atoms have moved into the nickel, and nickel atoms into the copper. "
              "Nothing melted. The atoms moved one jump at a time, through the solid.",
    "couple2": "Each atom jumps in a random direction. But there are more copper atoms on the left, so more of them jump "
               "right than left. The result is a net flow of copper from high concentration to low. That's diffusion.",
    "vac": "How does an atom jump in a crystal packed with atoms? Mechanism one: vacancy diffusion. An atom next to a "
           "vacancy jumps into it. Now the vacancy is where the atom was. Atoms move one way, vacancies the other. "
           "This is how copper and nickel swap places, and how iron atoms move in iron.",
    "inter": "Mechanism two: interstitial diffusion. A small atom, like carbon, nitrogen or hydrogen, sits in a gap "
             "between the host atoms, and jumps from gap to gap. It doesn't need to wait for a vacancy, because almost "
             "every neighbouring gap is empty. So interstitial diffusion is much faster.",
    "barrier": "Either way, to jump, the atom must squeeze between its neighbours. That costs energy: the activation "
               "energy for diffusion, Q d. Heat gives atoms the energy to get over this barrier. That's why diffusion "
               "is so sensitive to temperature.",
    "fick1": "Now let's put numbers on it. The flux J is the amount of material crossing one square metre per second. "
             "Fick's first law says the flux is proportional to the concentration gradient: J equals minus D, d C by d x. "
             "D is the diffusion coefficient, in square metres per second. The minus sign means atoms flow downhill, "
             "from high to low concentration.",
    "fick1_ss": "If the concentrations at both sides are held fixed, the profile settles into a straight line, and the "
                "flux stops changing. That's steady-state diffusion. It's how hydrogen is purified through a thin "
                "palladium sheet.",
    "ex1": "Example. Carbon diffuses through an iron plate at seven hundred degrees, where D is three times ten to the "
           "minus eleven. The carbon concentration is one point two kilograms per cubic metre at five millimetres "
           "below the surface, and zero point eight at ten millimetres. Find the flux.",
    "ex1b": "The gradient is zero point eight minus one point two, that's minus zero point four, over five millimetres, "
            "which is minus eighty kilograms per metre to the fourth. So J is minus three times ten to the minus eleven, "
            "times minus eighty: two point four times ten to the minus nine kilograms per square metre per second.",
    "fick2": "In most real processes the profile does change with time. Think of carburizing: the surface is held at a "
             "high carbon content, and carbon creeps deeper and deeper. That's non-steady-state diffusion, described "
             "by Fick's second law: d C by d t equals D times the second derivative of C with x.",
    "erf": "For a thick piece with a fixed surface concentration, the solution is this: C x minus C zero, over C s minus "
           "C zero, equals one minus the error function of x over two root D t. C zero is the starting content, C s "
           "the surface, and C x the content at depth x after time t. The error function comes from a table.",
    "erf2": "Notice the group x over root D t. The depth reached grows with the square root of time. To go twice as "
            "deep, you need four times as long. A handy estimate: the diffusion distance is about root D t.",
    "arr": "So how does D depend on temperature? Exponentially. D equals D zero, times the exponential of minus Q d over "
           "R T. R is the gas constant, eight point three one four joules per mole kelvin, and T is in kelvin. Same "
           "shape as the vacancy equation from last lecture, and for the same reason.",
    "arr_plot": "Take the log, and the log of D against one over T is a straight line with slope minus Q d over R. Here are "
                "real data. Carbon in iron sits far above iron in iron. At five hundred degrees, carbon diffuses in BCC "
                "iron about four hundred million times faster than iron itself. Interstitial beats vacancy, by a mile.",
    "ex2": "Example. Carbon in FCC iron has D zero equal to two point three times ten to the minus five, and Q d of one "
           "hundred and forty-eight kilojoules per mole. What is D at nine hundred and fifty degrees?",
    "ex2b": "T is twelve twenty-three kelvin. Q d over R T is one hundred forty-eight thousand, over eight point three one "
            "four times twelve twenty-three: fourteen point five six. The exponential of minus fourteen point five six "
            "is four point eight times ten to the minus seven. Times D zero: D is one point one times ten to the minus "
            "eleven square metres per second.",
    "ex3": "Now use it. A steel with zero point two five percent carbon is carburized at nine fifty, with the surface held "
           "at one point two percent. How long until the carbon content is zero point eight percent, half a millimetre "
           "below the surface?",
    "ex3b": "Step one: the left side. Zero point eight minus zero point two five, over one point two minus zero point two "
            "five: zero point five seven nine. So one minus erf z is zero point five seven nine, and erf z is zero point "
            "four two one. From the table, z is zero point three nine two.",
    "ex3c": "Step two: z equals x over two root D t. So t equals x over two z, squared, divided by D. That's five times "
            "ten to the minus four, over zero point seven eight four, squared, divided by one point one times ten to the "
            "minus eleven. About thirty-seven thousand seconds: roughly ten hours in the furnace.",
    "paths": "Last point: the path matters. Atoms move fastest along free surfaces, then along grain boundaries, where the "
             "packing is looser, and slowest through the perfect lattice. That's why fine-grained metals can diffuse "
             "faster at low temperature, and why corrosion and creep often attack along grain boundaries.",
    "apps": "Diffusion is everywhere in materials. Carburizing and nitriding make hard surfaces on gears and shafts. Doping "
            "silicon with boron or phosphorus makes transistors. Heat treatment of steel, sintering of powders, and "
            "even the slow failure of a turbine blade by creep, all are controlled by diffusion.",
    "check_q": "Check yourself. Why is carburizing done at around nine hundred degrees, in FCC iron, rather than at five "
               "hundred degrees, in BCC iron, even though carbon diffuses faster in BCC iron at the same temperature? "
               "Pause and think.",
    "check_a": "Two reasons. First, speed: even in FCC, carbon at nine fifty has D of about one times ten to the minus "
               "eleven, roughly eight times more than in BCC iron at five hundred, because D grows exponentially with "
               "temperature. Second, and most important, room: FCC iron can dissolve up to two point one four percent "
               "carbon, BCC iron only zero point zero two two. You need both speed and room for the carbon.",
    "summary": "Let's summarise. Atoms diffuse by vacancy or interstitial jumps; interstitial is faster. Fick's first law "
               "gives the steady flux. Fick's second law, with the error function, gives changing profiles, and depth "
               "grows with root D t. D follows an Arrhenius law. And surfaces and grain boundaries are fast paths.",
    "next": "Next, two step-by-step workshops with worked exam problems: Fick's first law and the Arrhenius law, then "
            "Fick's second law and the error function table. After that, lecture five: mechanical properties. "
            "This is The Science Lantern.",
}
CAPS = {
    "fick1": "Fick's first law: J = −D dC/dx. J in kg/(m²·s) or atoms/(m²·s); D in m²/s.",
    "ex1b": "dC/dx = (0.8 − 1.2) / (5×10⁻³ m) = −80 kg/m⁴.  J = −(3×10⁻¹¹)(−80) = 2.4×10⁻⁹ kg/(m²·s).",
    "erf": "Fick II, semi-infinite solid, fixed surface: (Cx − C0)/(Cs − C0) = 1 − erf(x / 2√(Dt)).",
    "arr": "D = D0 exp(−Qd / RT). R = 8.314 J/(mol·K). T in kelvin.",
    "ex2b": "T = 1223 K. Qd/RT = 148 000 / (8.314 × 1223) = 14.56. D = 2.3×10⁻⁵ × e⁻¹⁴·⁵⁶ = 1.1×10⁻¹¹ m²/s.",
    "ex3b": "(0.80 − 0.25)/(1.20 − 0.25) = 0.579 = 1 − erf z → erf z = 0.421 → z = 0.392.",
    "ex3c": "t = (x / 2z)² / D = (5×10⁻⁴ / 0.784)² / 1.1×10⁻¹¹ ≈ 3.7×10⁴ s ≈ 10 h.",
    "check_a": "D(C, γ-Fe, 950 °C) ≈ 1.1×10⁻¹¹ vs D(C, α-Fe, 500 °C) ≈ 1.4×10⁻¹² m²/s; solubility 2.14 wt% (FCC) vs 0.022 wt% (BCC).",
}


class L04Diffusion(MetLecture):
    NUM, TITLE, SUBTITLE = 4, "Diffusion", "how atoms move through solids"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 5",
               "P. Shewmon, Diffusion in Solids, 2nd ed., TMS (1989)",
               "D.A. Porter, K.E. Easterling & M.Y. Sherif, Phase Transformations in Metals and Alloys, 3rd ed., CRC (2009), ch. 2",
               "Diffusion data (D0, Qd): Callister Table 5.2; Smithells Metals Reference Book, 8th ed. (2004)"]

    # ---- helpers --------------------------------------------------------------------------------------------------
    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def pause(self, dt):
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def lines(self, texs, x0, top, size=44, buff=0.32, color=WHITE):
        g = VGroup()
        y = top
        for tx in texs:
            m = MathTex(tx, font_size=size, color=color)
            fitw(m, 6.6 - x0)
            m.move_to([x0 + m.width / 2, y - m.height / 2, 0])
            y -= m.height + buff
            g.add(m)
        return g

    def given(self, rows, x0=-6.7, top=2.4, size=24, w=4.4):
        head = T("GIVEN", 24, GOLD, HEAVY)
        body = VGroup(*[fitw(T(r, size, WHITE, BOLD), w - 0.5) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        g = VGroup(head, body).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        bg = card(w, g.height + 0.5, GOLD)
        bg.move_to([x0 + w / 2, top - bg.height / 2, 0])
        g.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.25)
        return VGroup(bg, g)

    def construct(self):
        self.setup_lecture()

        # ---- intro: gear, hard case + tough core -----------------------------------------------------------------------
        teeth = 16
        pts = []
        for k in range(teeth * 4):
            a = 2 * PI * k / (teeth * 4)
            r = 2.0 if (k % 4) in (1, 2) else 1.6
            pts.append([r * np.cos(a), r * np.sin(a), 0])
        gear = Polygon(*pts, fill_color="#5D6D7E", fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 2.6 + DOWN * 0.2)
        case = gear.copy().set_fill(opacity=0).set_stroke(HOT, 14)
        core = Circle(0.45, fill_color=BLACK, fill_opacity=1, stroke_color=GREY_B, stroke_width=2).move_to(gear)
        lab_case = VGroup(T("surface: hard", 32, HOT, HEAVY), T("high carbon, resists wear", 24, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        lab_core = VGroup(T("core: tough", 32, BLUE_M, HEAVY), T("low carbon, resists snapping", 24, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        labs = VGroup(lab_case, lab_core).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(RIGHT * 3.2 + UP * 0.2)
        cdots = VGroup(*[Dot(radius=0.06, color=GREY_D).move_to(gear.get_center() + 2.6 * np.array([np.cos(a), np.sin(a), 0]))
                         for a in np.linspace(0, 2 * PI, 40, endpoint=False)])
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(DrawBorderThenFill(gear), FadeIn(core), run_time=1.2)
            self.at(t, 0.15)
            self.play(Create(case), FadeIn(lab_case), run_time=1.0)
            self.play(FadeIn(lab_core), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(cdots), run_time=0.5)
            self.play(*[d.animate.move_to(gear.get_center() + 1.85 * (d.get_center() - gear.get_center()) / np.linalg.norm(d.get_center() - gear.get_center()))
                        for d in cdots], run_time=1.6)
            self.at(t, 0.8)
            self.play(FadeOut(Group(gear, case, core, labs, cdots)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][3], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["explain vacancy and interstitial diffusion",
                              "use Fick's first law (steady state)",
                              "use Fick's second law and the error function",
                              "calculate D at any temperature (Arrhenius)",
                              "explain why surfaces and grain boundaries are fast paths"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. diffusion couple ----------------------------------------------------------------------------------------
        rng = np.random.default_rng(7)
        nx, ny, d = 16, 9, 0.42
        xs = (np.arange(nx) - (nx - 1) / 2) * d
        ys = (np.arange(ny) - (ny - 1) / 2) * d + 0.1
        sites = [np.array([x, y, 0]) for y in ys for x in xs]
        kind0 = [0 if s[0] < 0 else 1 for s in sites]
        # final arrangement: probability of Cu falls smoothly across the interface
        kind1 = []
        for s in sites:
            p_cu = 0.5 * erfc(s[0] / 1.3)
            kind1.append(0 if rng.random() < p_cu else 1)
        # pair swaps to keep atom counts: build the target as a permutation of kind0
        n_cu = kind0.count(0)
        order = np.argsort([s[0] + rng.normal(0, 0.9) for s in sites])
        kind1 = [1] * len(sites)
        for k in order[:n_cu]:
            kind1[k] = 0
        couple0 = VGroup(*[Circle(0.17, fill_color=CU if k == 0 else NI, fill_opacity=1, stroke_color=WHITE, stroke_width=1).move_to(s) for s, k in zip(sites, kind0)])
        tl = VGroup(T("copper", 30, CU, HEAVY).move_to(LEFT * 1.7 + UP * 2.4), T("nickel", 30, NI, HEAVY).move_to(RIGHT * 1.7 + UP * 2.4))
        iface = DashedLine(UP * 2.05, DOWN * 1.85, stroke_color=GOLD, stroke_width=3)
        heat = T("heat for a long time", 26, HOT, BOLD).move_to(DOWN * 2.35)
        with self.say("couple") as t:
            self.clear()
            self.set_chapter(1, "What is diffusion?")
            self.play(FadeIn(couple0), FadeIn(tl), Create(iface), run_time=1.0)
            self.at(t, 0.3)
            self.play(FadeIn(heat), run_time=0.5)
            self.play(*[c.animate.set_fill(CU if k == 0 else NI) for c, k in zip(couple0, kind1)], run_time=rt(t.duration * 0.3, 2.0))
            self.at(t, 0.75)
            self.play(Indicate(iface, color=GOLD), run_time=0.8)

        # concentration profiles before / after
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 1.05, 0.5], x_length=6.0, y_length=2.4, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(RIGHT * 3.3 + DOWN * 0.2)
        step = ax.plot(lambda x: 1.0 if x < 0 else 0.0, x_range=[-3, 3, 0.01], color=GREY_B, stroke_width=4, use_smoothing=False, discontinuities=[0])
        after_c = ax.plot(lambda x: 0.5 * erfc(x / 1.3), x_range=[-3, 3], color=CU, stroke_width=6)
        axl = VGroup(T("% copper", 22, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.1), T("position", 22, GREY_A, BOLD).next_to(ax.x_axis, DOWN, buff=0.15))
        leg = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=GREY_B, stroke_width=4), T("before", 22, GREY_B, BOLD)).arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=CU, stroke_width=6), T("after heating", 22, CU, BOLD)).arrange(RIGHT, buff=0.15)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(ax, UP, buff=0.35).align_to(ax, RIGHT)
        netf = VGroup(Arrow(LEFT * 1.0, RIGHT * 1.0, buff=0, color=CU, stroke_width=8), T("net flow of Cu: high → low", 24, CU, BOLD)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.3 + DOWN * 2.35)
        with self.say("couple2") as t:
            self.play(FadeOut(heat), Group(couple0, tl, iface).animate.scale(0.62).move_to(LEFT * 3.7 + DOWN * 0.1), run_time=0.8)
            self.play(Create(ax), FadeIn(axl), Create(step), FadeIn(leg[0]), run_time=0.9)
            self.at(t, 0.35)
            self.play(TransformFromCopy(step, after_c), FadeIn(leg[1]), run_time=1.2)
            self.at(t, 0.65)
            self.play(GrowFromCenter(netf), run_time=0.8)

        # ---- 2. mechanisms -----------------------------------------------------------------------------------------------
        a = 0.62
        cx, cy = -3.0, -0.1
        grid = {}
        vac_ij = (3, 2)
        mover_ij = (2, 2)
        g = VGroup()
        for j in range(5):
            for i in range(6):
                p = np.array([cx + (i - 2.5) * a, cy + (j - 2) * a, 0])
                grid[(i, j)] = p
                if (i, j) == vac_ij:
                    continue
                c = Circle(0.25, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(p)
                if (i, j) == mover_ij:
                    c.set_fill(HOT)
                    mover = c
                g.add(c)
        vmark = DashedVMobject(Circle(0.25, stroke_color=RED_M, stroke_width=3), num_dashes=12).move_to(grid[vac_ij])
        vlab = T("vacancy", 22, RED_M, BOLD).next_to(grid[(3, 4)], UP, buff=0.35).set_x(grid[vac_ij][0])
        vline = Line(vlab.get_bottom(), vmark.get_top(), stroke_color=RED_M, stroke_width=2)
        vt = VGroup(T("1  vacancy diffusion", 30, WHITE, HEAVY), T("atom and vacancy swap places", 22, GREY_A, BOLD)).arrange(DOWN, buff=0.1).next_to(g, DOWN, buff=0.35)
        with self.say("vac") as t:
            self.clear()
            self.set_chapter(2, "Mechanisms")
            self.play(FadeIn(g), Create(vmark), FadeIn(vlab), Create(vline), run_time=0.9)
            self.play(FadeIn(vt), run_time=0.5)
            self.at(t, 0.3)
            self.play(mover.animate.move_to(grid[vac_ij]), vmark.animate.move_to(grid[mover_ij]),
                      vline.animate.put_start_and_end_on(vlab.get_bottom(), grid[mover_ij] + UP * 0.25), run_time=1.2)
            self.at(t, 0.6)
            for (src, dst) in (((2, 1), (2, 2)), ((1, 1), (2, 1))):
                atom = min(g, key=lambda m: np.linalg.norm(m.get_center() - grid[src]))
                self.play(atom.animate.move_to(grid[dst]), vmark.animate.move_to(grid[src]),
                          vline.animate.put_start_and_end_on(vlab.get_bottom(), grid[src] + UP * 0.25), run_time=0.9)

        cx2 = 3.0
        g2 = VGroup()
        for j in range(5):
            for i in range(6):
                p = np.array([cx2 + (i - 2.5) * a, cy + (j - 2) * a, 0])
                g2.add(Circle(0.25, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(p))
        hole = lambda i, j: np.array([cx2 + (i - 2.0) * a, cy + (j - 1.5) * a, 0])
        cat = Circle(0.11, fill_color=GREY_E, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(hole(1, 1))
        cl = VGroup(Circle(0.11, fill_color=GREY_E, fill_opacity=1, stroke_color=WHITE, stroke_width=2), T("C, N, H", 22, WHITE, BOLD)).arrange(RIGHT, buff=0.15)
        it = VGroup(T("2  interstitial diffusion", 30, WHITE, HEAVY), T("small atom hops from gap to gap: faster", 22, GREY_A, BOLD)).arrange(DOWN, buff=0.1).next_to(g2, DOWN, buff=0.35)
        cl.next_to(g2, UP, buff=0.3)
        with self.say("inter") as t:
            self.play(FadeIn(g2), FadeIn(cat), FadeIn(cl), FadeIn(it), run_time=0.9)
            self.at(t, 0.3)
            for (i, j) in ((2, 1), (2, 2), (3, 2), (3, 3), (4, 3)):
                self.play(cat.animate.move_to(hole(i, j)), run_time=0.45)
                self.wait(0.15)
            self.at(t, 0.8)
            self.play(Indicate(it[1], color=GOLD), run_time=0.8)

        # energy barrier
        ax2 = Axes(x_range=[0, 4, 1], y_range=[0, 1.3, 0.5], x_length=8.0, y_length=3.0, tips=False,
                   axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(DOWN * 0.2)
        curve = ax2.plot(lambda x: 0.2 + 0.85 * np.sin(PI * x / 2) ** 2 * np.exp(-((x - 2) ** 2) / 0.4) if 1 < x < 3 else 0.2, x_range=[0, 4, 0.01],
                         color=WHITE, stroke_width=5)
        ball = Circle(0.18, fill_color=HOT, fill_opacity=1, stroke_width=0).move_to(ax2.c2p(0.6, 0.2) + UP * 0.18)
        ql = DoubleArrow(ax2.c2p(2, 0.2), ax2.c2p(2, 1.05), buff=0, color=GOLD, stroke_width=5, tip_length=0.2)
        qt = MathTex(r"Q_d", font_size=56, color=GOLD).next_to(ql, RIGHT, buff=0.2)
        base = DashedLine(ax2.c2p(0, 0.2), ax2.c2p(4, 0.2), stroke_color=GREY_C, stroke_width=2)
        el = VGroup(T("energy", 22, GREY_A, BOLD).next_to(ax2.y_axis, UP, buff=0.1), T("atom position", 22, GREY_A, BOLD).next_to(ax2.x_axis, DOWN, buff=0.15))
        sq = T("squeezing between neighbours", 22, GREY_A, BOLD).next_to(ax2.c2p(2, 1.05), UP, buff=0.15)
        with self.say("barrier") as t:
            self.clear()
            self.play(Create(ax2), FadeIn(el), Create(curve), FadeIn(ball), run_time=1.0)
            self.play(Create(base), GrowFromCenter(ql), Write(qt), FadeIn(sq), run_time=0.9)
            self.at(t, 0.55)
            path = ax2.plot(lambda x: 0.2 + 0.85 * np.sin(PI * x / 2) ** 2 * np.exp(-((x - 2) ** 2) / 0.4) if 1 < x < 3 else 0.2,
                            x_range=[0.6, 3.4, 0.01]).shift(UP * 0.18)
            self.play(MoveAlongPath(ball, path), run_time=1.8, rate_func=smooth)

        # ---- 3. Fick's first law ---------------------------------------------------------------------------------------------
        plate = Rectangle(width=2.6, height=3.2, fill_color="#34495E", fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 4.2 + DOWN * 0.2)
        dots = VGroup()
        for k in range(70):
            x = rng.uniform(-1.25, 1.25)
            if rng.random() < 0.5 * (1 - x / 1.3):
                dots.add(Dot(plate.get_center() + np.array([x, rng.uniform(-1.5, 1.5), 0]), radius=0.05, color=HOT))
        hi = T("high C", 22, HOT, BOLD).next_to(plate, UP, buff=0.15).align_to(plate, LEFT)
        lo = T("low C", 22, GREY_A, BOLD).next_to(plate, UP, buff=0.15).align_to(plate, RIGHT)
        jarr = Arrow(plate.get_left() + RIGHT * 0.3, plate.get_right() + LEFT * 0.3, buff=0, color=GOLD, stroke_width=10).shift(DOWN * 1.95)
        jl = MathTex(r"J", font_size=48, color=GOLD).next_to(jarr, DOWN, buff=0.1)
        f1 = MathTex(r"J", r"=", r"-D", r"\,\frac{dC}{dx}", font_size=84).move_to(RIGHT * 1.6 + UP * 1.4)
        f1[0].set_color(GOLD)
        f1[2].set_color(BLUE_M)
        leg1 = VGroup(
            VGroup(MathTex(r"J", font_size=40, color=GOLD), T("flux: kg/(m²·s) or atoms/(m²·s)", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"D", font_size=40, color=BLUE_M), T("diffusion coefficient: m²/s", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"\tfrac{dC}{dx}", font_size=40), T("concentration gradient: kg/m⁴", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"-", font_size=40, color=RED_M), T("flow goes downhill: high → low", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(f1, DOWN, buff=0.5)
        with self.say("fick1") as t:
            self.clear()
            self.set_chapter(3, "Fick's first law")
            self.play(FadeIn(plate), FadeIn(dots), FadeIn(hi), FadeIn(lo), run_time=0.8)
            self.play(GrowArrow(jarr), FadeIn(jl), run_time=0.7)
            self.at(t, 0.3)
            self.play(Write(f1), run_time=1.2)
            for k, f in enumerate((0.45, 0.58, 0.72, 0.86)):
                self.at(t, f)
                self.play(FadeIn(leg1[k], shift=RIGHT * 0.2), run_time=0.5)

        ax3 = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.1, 0.5], x_length=5.0, y_length=3.0, tips=False,
                   axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(RIGHT * 2.2 + DOWN * 0.3)
        lin = ax3.plot(lambda x: 0.9 - 0.7 * x, x_range=[0, 1], color=HOT, stroke_width=6)
        a3l = VGroup(T("C", 24, GREY_A, BOLD).next_to(ax3.y_axis, UP, buff=0.1), T("x (through the plate)", 22, GREY_A, BOLD).next_to(ax3.x_axis, DOWN, buff=0.15))
        cA = VGroup(Dot(ax3.c2p(0, 0.9), color=HOT), MathTex(r"C_A", font_size=40, color=HOT).next_to(ax3.c2p(0, 0.9), LEFT, buff=0.15))
        cB = VGroup(Dot(ax3.c2p(1, 0.2), color=HOT), MathTex(r"C_B", font_size=40, color=HOT).next_to(ax3.c2p(1, 0.2), RIGHT, buff=0.15))
        ssl = VGroup(T("steady state:", 28, GOLD, HEAVY), T("straight-line profile, constant J", 26, WHITE, BOLD)).arrange(DOWN, buff=0.12).next_to(ax3, UP, buff=0.35)
        with self.say("fick1_ss") as t:
            self.play(FadeOut(f1), FadeOut(leg1), run_time=0.5)
            self.play(Create(ax3), FadeIn(a3l), FadeIn(cA), FadeIn(cB), run_time=0.8)
            self.play(Create(lin), run_time=1.0)
            self.play(FadeIn(ssl), run_time=0.6)

        gv1 = self.given(["carbon through an iron plate, 700 °C", "D = 3.0×10⁻¹¹ m²/s", "C = 1.2 kg/m³ at x = 5 mm",
                          "C = 0.8 kg/m³ at x = 10 mm", "find: J"])
        l1 = self.lines([r"\frac{dC}{dx} = \frac{0.8 - 1.2}{(10 - 5)\times 10^{-3}} = \frac{-0.4}{5\times10^{-3}} = -80\ \text{kg/m}^4",
                         r"J = -D\,\frac{dC}{dx} = -(3.0\times10^{-11})(-80)",
                         r"J = 2.4\times10^{-9}\ \text{kg/(m}^2\text{s)}"], x0=-1.9, top=2.2, size=42, buff=0.45)
        l1[2].set_color(GOLD)
        bx1 = SurroundingRectangle(l1[2], color=GOLD, buff=0.15)
        with self.say("ex1") as t:
            self.clear()
            self.play(FadeIn(gv1, shift=RIGHT * 0.2), run_time=0.8)
        with self.say("ex1b") as t:
            self.play(Write(l1[0]), run_time=1.4)
            self.at(t, 0.5)
            self.play(Write(l1[1]), run_time=1.0)
            self.at(t, 0.75)
            self.play(Write(l1[2]), Create(bx1), run_time=1.0)

        # ---- 4. Fick's second law ------------------------------------------------------------------------------------------------
        ax4 = Axes(x_range=[0, 3, 1], y_range=[0, 1.1, 0.5], x_length=6.4, y_length=3.2, tips=False,
                   axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(LEFT * 2.6 + DOWN * 0.45)
        tt = ValueTracker(0.02)
        prof = always_redraw(lambda: ax4.plot(lambda x: 0.15 + 0.8 * erfc(x / (2 * np.sqrt(tt.get_value()))), x_range=[0, 3, 0.02], color=HOT, stroke_width=6))
        a4l = VGroup(T("carbon content", 22, GREY_A, BOLD).next_to(ax4.y_axis, UP, buff=0.1), T("depth below the surface, x", 22, GREY_A, BOLD).next_to(ax4.x_axis, DOWN, buff=0.15))
        cs = MathTex(r"C_s", font_size=38, color=HOT).next_to(ax4.c2p(0, 0.95), LEFT, buff=0.15)
        c0 = MathTex(r"C_0", font_size=38, color=GREY_A).next_to(ax4.c2p(0, 0.15), LEFT, buff=0.15)
        c0l = DashedLine(ax4.c2p(0, 0.15), ax4.c2p(3, 0.15), stroke_color=GREY_C, stroke_width=2)
        tlab = always_redraw(lambda: T(f"time: {['short', 'longer', 'long'][min(2, int(tt.get_value() / 0.4))]}", 24, HOT, BOLD).move_to(ax4.c2p(2.3, 0.85)))
        f2 = MathTex(r"\frac{\partial C}{\partial t} = D\,\frac{\partial^2 C}{\partial x^2}", font_size=64).move_to(RIGHT * 4.0 + UP * 1.2)
        f2l = T("Fick's second law", 26, GOLD, HEAVY).next_to(f2, UP, buff=0.3)
        f2n = VGroup(T("non-steady state:", 24, WHITE, BOLD), T("the profile changes with time", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.1).next_to(f2, DOWN, buff=0.4)
        with self.say("fick2") as t:
            self.clear()
            self.set_chapter(4, "Fick's second law")
            self.play(Create(ax4), FadeIn(a4l), FadeIn(cs), FadeIn(c0), Create(c0l), run_time=0.9)
            self.add(prof, tlab)
            self.play(tt.animate.set_value(1.1), run_time=rt(t.duration * 0.45, 3.0), rate_func=linear)
            self.at(t, 0.6)
            self.play(FadeIn(f2l), Write(f2), run_time=1.0)
            self.play(FadeIn(f2n), run_time=0.6)

        er = MathTex(r"\frac{C_x - C_0}{C_s - C_0}", r"=", r"1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)", font_size=60).move_to(UP * 1.7)
        erl = VGroup(
            VGroup(MathTex(r"C_0", font_size=38), T("initial content (before)", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"C_s", font_size=38, color=HOT), T("surface content (held fixed)", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"C_x", font_size=38, color=GOLD), T("content at depth x, after time t", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(LEFT * 3.0 + DOWN * 1.0)
        etab = self.table(["z", "erf z"], [["0.30", "0.3286"], ["0.35", "0.3794"], ["0.40", "0.4284"], ["0.45", "0.4755"], ["0.50", "0.5205"]],
                          [1.4, 1.8], size=24).move_to(RIGHT * 3.6 + DOWN * 1.0)
        etl = T("error-function table (extract)", 20, GREY_A, BOLD).next_to(etab, UP, buff=0.2)
        with self.say("erf") as t:
            self.play(FadeOut(Group(ax4, a4l, cs, c0, c0l, prof, tlab, f2, f2l, f2n)), run_time=0.5)
            self.play(Write(er), run_time=1.6)
            for k, f in enumerate((0.42, 0.5, 0.58)):
                self.at(t, f)
                self.play(FadeIn(erl[k], shift=RIGHT * 0.2), run_time=0.5)
            self.at(t, 0.78)
            self.play(FadeIn(etl), FadeIn(etab), run_time=0.8)

        grp = MathTex(r"\frac{x}{\sqrt{Dt}}", font_size=64, color=GOLD)
        rule = VGroup(MathTex(r"x \sim \sqrt{Dt}", font_size=72, color=GOLD), T("2× deeper  →  4× longer", 34, WHITE, HEAVY)).arrange(DOWN, buff=0.5).move_to(DOWN * 0.4)
        with self.say("erf2") as t:
            self.play(FadeOut(erl), FadeOut(etab), FadeOut(etl), run_time=0.5)
            self.play(Circumscribe(er[2], color=GOLD), run_time=1.0)
            self.at(t, 0.35)
            self.play(FadeIn(rule[1]), run_time=0.6)
            self.at(t, 0.7)
            self.play(Write(rule[0]), run_time=0.8)

        # ---- 5. temperature: Arrhenius ---------------------------------------------------------------------------------------------
        arr = MathTex(r"D", r"=", r"D_0", r"\exp\!\left(-\frac{Q_d}{RT}\right)", font_size=80).move_to(UP * 1.3)
        arr[0].set_color(BLUE_M)
        arl = VGroup(
            VGroup(MathTex(r"D_0", font_size=40), T("pre-exponential factor, m²/s", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"Q_d", font_size=40, color=GOLD), T("activation energy, J/mol", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"R", font_size=40), T("8.314 J/(mol·K)", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"T", font_size=40, color=RED_M), T("absolute temperature, K", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(arr, DOWN, buff=0.55)
        with self.say("arr") as t:
            self.clear()
            self.set_chapter(5, "Temperature")
            self.play(Write(arr), run_time=1.4)
            for k, f in enumerate((0.3, 0.42, 0.52, 0.62)):
                self.at(t, f)
                self.play(FadeIn(arl[k], shift=RIGHT * 0.2), run_time=0.5)

        data = [("C in γ-Fe", 2.3e-5, 148e3, HOT), ("C in α-Fe", 1.1e-6, 87.4e3, "#F7DC6F"),
                ("Cu in Cu", 7.8e-5, 211e3, CU), ("Fe in α-Fe", 2.8e-4, 251e3, NI)]
        ax5 = Axes(x_range=[0, 0.8, 0.2], y_range=[0, 14, 2], x_length=6.6, y_length=4.0, tips=False,
                   axis_config={"stroke_color": GREY_B}).move_to(LEFT * 2.0 + DOWN * 0.35)
        c5 = lambda u, y: ax5.c2p(u - 0.6, y + 22)
        ynums = VGroup(*[T(str(v), 20, GREY_A, BOLD).next_to(ax5.c2p(0, v + 22), LEFT, buff=0.12) for v in (-20, -16, -12, -8)])
        xnums = VGroup(*[T(f"{v:.1f}", 20, GREY_A, BOLD).next_to(ax5.c2p(v - 0.6, 0), DOWN, buff=0.12) for v in (0.6, 0.8, 1.0, 1.2, 1.4)])
        a5l = VGroup(MathTex(r"\log_{10} D\ (\text{m}^2/\text{s})", font_size=30, color=GREY_A).next_to(ax5.y_axis, UP, buff=0.15),
                     MathTex(r"1000/T\ (\text{K}^{-1})", font_size=30, color=GREY_A).next_to(ax5.x_axis, DOWN, buff=0.5), ynums, xnums)
        lines5 = VGroup()
        labs5 = VGroup()
        for name, D0, Q, col in data:
            ln = ax5.plot(lambda v, D0=D0, Q=Q: 22 + np.log10(D0) - Q / (8.314 * 1000 / (v + 0.6)) / np.log(10), x_range=[0.05, 0.75], color=col, stroke_width=5)
            lines5.add(ln)
            labs5.add(T(name, 22, col, BOLD))
        labs5.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(RIGHT * 4.6 + UP * 0.6)
        for lb, ln in zip(labs5, lines5):
            sw = Line(ORIGIN, RIGHT * 0.4, stroke_color=ln.get_color(), stroke_width=5).next_to(lb, LEFT, buff=0.15)
            lb.add(sw)
        slope = T("slope = −Qd / (2.3 R)", 24, GOLD, BOLD).move_to(RIGHT * 4.6 + DOWN * 1.0)
        v500 = DashedLine(c5(1000 / 773, -22), c5(1000 / 773, -8), stroke_color=GREY_C, stroke_width=2)
        v500l = T("500 °C", 20, GREY_A, BOLD).next_to(c5(1000 / 773, -8), UP, buff=0.08)
        gap = DoubleArrow(c5(1000 / 773, np.log10(3.06e-21)), c5(1000 / 773, np.log10(1.37e-12)), buff=0, color=WHITE, stroke_width=4, tip_length=0.18)
        gapl = T("≈ 4×10⁸ ×", 26, WHITE, HEAVY).move_to(RIGHT * 4.6 + DOWN * 1.8)
        with self.say("arr_plot") as t:
            self.play(FadeOut(arr), FadeOut(arl), run_time=0.5)
            self.play(Create(ax5), FadeIn(a5l), run_time=0.8)
            self.play(LaggedStart(*[Create(l) for l in lines5], lag_ratio=0.3), LaggedStart(*[FadeIn(l) for l in labs5], lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(slope), run_time=0.5)
            self.at(t, 0.55)
            self.play(Create(v500), FadeIn(v500l), run_time=0.6)
            self.play(GrowFromCenter(gap), FadeIn(gapl), run_time=0.8)

        gv2 = self.given(["carbon in FCC (γ) iron", "D0 = 2.3×10⁻⁵ m²/s", "Qd = 148 kJ/mol", "T = 950 °C", "find: D"])
        l2 = self.lines([r"T = 950 + 273 = 1223\ \text{K}",
                         r"\frac{Q_d}{RT} = \frac{148\,000}{8.314 \times 1223} = 14.56",
                         r"e^{-14.56} = 4.8\times10^{-7}",
                         r"D = 2.3\times10^{-5} \times 4.8\times10^{-7} = 1.1\times10^{-11}\ \text{m}^2/\text{s}"], x0=-1.9, top=2.2, size=42, buff=0.4)
        l2[3].set_color(GOLD)
        fitw(l2[3], 8.4)
        bx2 = SurroundingRectangle(l2[3], color=GOLD, buff=0.15)
        with self.say("ex2") as t:
            self.clear()
            self.play(FadeIn(gv2, shift=RIGHT * 0.2), run_time=0.8)
        with self.say("ex2b") as t:
            self.play(Write(l2[0]), run_time=0.8)
            self.at(t, 0.15)
            self.play(Write(l2[1]), run_time=1.2)
            self.at(t, 0.5)
            self.play(Write(l2[2]), run_time=0.9)
            self.at(t, 0.72)
            self.play(Write(l2[3]), Create(bx2), run_time=1.2)

        # ---- 6. carburizing example ---------------------------------------------------------------------------------------------
        gv3 = self.given(["steel, C0 = 0.25 wt% C", "surface held at Cs = 1.20 wt%", "950 °C: D = 1.1×10⁻¹¹ m²/s",
                          "target: Cx = 0.80 wt% at x = 0.5 mm", "find: time t"], w=4.4)
        l3 = self.lines([r"\frac{0.80 - 0.25}{1.20 - 0.25} = 0.579 = 1 - \operatorname{erf} z",
                         r"\operatorname{erf} z = 0.421 \;\Rightarrow\; z = 0.392",
                         r"z = \frac{x}{2\sqrt{Dt}} \;\Rightarrow\; t = \frac{1}{D}\left(\frac{x}{2z}\right)^2",
                         r"t = \frac{1}{1.1\times10^{-11}}\left(\frac{5\times10^{-4}}{0.784}\right)^2",
                         r"t \approx 3.7\times10^{4}\ \text{s} \approx 10\ \text{h}"], x0=-1.9, top=2.4, size=36, buff=0.22)
        l3[4].set_color(GOLD)
        bx3 = SurroundingRectangle(l3[4], color=GOLD, buff=0.12)
        interp = VGroup(T("erf table:", 22, GOLD, BOLD), T("erf 0.35 = 0.3794", 22, WHITE, BOLD), T("erf 0.40 = 0.4284", 22, WHITE, BOLD),
                        T("→ interpolate: z = 0.392", 22, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(gv3, DOWN, buff=0.35).align_to(gv3, LEFT)
        with self.say("ex3") as t:
            self.clear()
            self.set_chapter(6, "Worked example: carburizing")
            self.play(FadeIn(gv3, shift=RIGHT * 0.2), run_time=0.8)
        with self.say("ex3b") as t:
            self.play(Write(l3[0]), run_time=1.4)
            self.at(t, 0.55)
            self.play(Write(l3[1]), run_time=1.0)
            self.play(FadeIn(interp), run_time=0.5)
        with self.say("ex3c") as t:
            self.play(Write(l3[2]), run_time=1.3)
            self.at(t, 0.35)
            self.play(Write(l3[3]), run_time=1.2)
            self.at(t, 0.72)
            self.play(Write(l3[4]), Create(bx3), run_time=1.0)

        # ---- 7. fast paths ------------------------------------------------------------------------------------------------------
        from materials_draw import micrograph
        mg = micrograph(width=4.6, height=3.4, n=10, seed=5, center=LEFT * 3.2 + DOWN * 0.3)
        pth = VGroup(
            VGroup(T("surface", 30, HOT, HEAVY), T("fastest", 22, GREY_A, BOLD)).arrange(DOWN, buff=0.08),
            VGroup(T("grain boundary", 30, GOLD, HEAVY), T("fast: looser packing", 22, GREY_A, BOLD)).arrange(DOWN, buff=0.08),
            VGroup(T("lattice (volume)", 30, WHITE, HEAVY), T("slowest", 22, GREY_A, BOLD)).arrange(DOWN, buff=0.08),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 2.9 + DOWN * 0.3)
        big = MathTex(r"D_{\text{surface}} > D_{\text{boundary}} > D_{\text{lattice}}", font_size=44, color=GOLD).move_to(UP * 2.35)
        edge = Line(mg.get_corner(UL), mg.get_corner(UR), stroke_color=HOT, stroke_width=10)
        with self.say("paths") as t:
            self.clear()
            self.set_chapter(7, "Fast paths")
            self.play(FadeIn(mg), run_time=0.8)
            self.play(Create(edge), FadeIn(pth[0]), run_time=0.8)
            self.at(t, 0.25)
            self.play(FadeIn(pth[1]), run_time=0.6)
            self.play(FadeIn(pth[2]), run_time=0.6)
            self.at(t, 0.5)
            self.play(Write(big), run_time=1.0)

        at_ = self.table(["process", "what diffuses", "where"],
                         [["carburizing, nitriding", "C or N into steel", "gears, shafts"], ["doping", "B or P into silicon", "transistors, chips"],
                          ["heat treatment", "C in steel", "lectures 08–10"], ["sintering", "atoms between particles", "powder parts"],
                          ["creep", "vacancies, at high T", "turbine blades"]], [4.2, 4.4, 3.6], size=28).move_to(DOWN * 0.1)
        with self.say("apps") as t:
            self.clear()
            self.set_chapter(8, "Where it matters")
            self.play(FadeIn(at_[0]), Create(at_[1]), run_time=0.6)
            for r in at_[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.15, 0.5))

        # ---- check yourself -------------------------------------------------------------------------------------------------------
        qc = self.check_card("Why carburize at ~900 °C in FCC iron, and not at 500 °C in BCC iron,\n"
                             "even though C diffuses faster in BCC at the same temperature?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(9, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(
            VGroup(chip("1  speed", GOLD, 24), T("D grows exponentially with T: ~8× faster at 950 °C, even in FCC", 28, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
            VGroup(chip("2  room", GOLD, 24), T("FCC holds up to 2.14 wt% C, BCC only 0.022 wt%  (the key reason)", 28, WHITE, BOLD)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(DOWN * 0.6)
        for r in ans:
            fitw(r, 12.5)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.at(t, 0.05)
            self.play(FadeIn(ans[0], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(ans[1], shift=RIGHT * 0.2), run_time=0.6)

        # ---- summary --------------------------------------------------------------------------------------------------------------
        st = self.table(["idea", "equation / rule"],
                        [["mechanisms", "vacancy (slow), interstitial (fast)"], ["Fick I, steady state", "J = −D dC/dx"],
                         ["Fick II, fixed surface", "(Cx − C0)/(Cs − C0) = 1 − erf(x / 2√(Dt))"], ["depth vs time", "x ~ √(Dt)"],
                         ["temperature", "D = D0 exp(−Qd / RT)"], ["fast paths", "surface > grain boundary > lattice"]], [4.6, 7.6], size=26).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(10, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.13, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 4{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

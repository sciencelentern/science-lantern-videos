"""Metallurgy & Materials Science, Lecture 03: Defects in Crystals (16:9, narrated).

    cd manim/lectures
    manim L03_defects.py L03Defects
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-03_defects-in-crystals_EN_16x9.mp4 \
        --clips media/videos/L03_defects/1080p30/L03Defects.mp4 --srt media/videos/L03_defects/1080p30/L03Defects.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
from met_kit import *
from materials_draw import micrograph, dislocation_lattice, dislocation_symbol, solid_solution

FE = "#9AA5B1"
HOT = "#F5B041"

N = {
    "intro": "Here's a puzzle. If you calculate the force needed to slide one perfect plane of copper atoms over another, "
             "you get more than a gigapascal. But a real, pure copper crystal starts to slide at around one megapascal: "
             "more than a thousand times weaker. Why? Because no real crystal is perfect. Welcome to lecture three: "
             "defects in crystals.",
    "roadmap": "We now know how atoms stack into perfect crystals. Today we break the perfection, and you'll see that the "
               "flaws are what control most of a metal's properties.",
    "objectives": "By the end of this lecture, you should be able to classify defects by their dimension. Calculate the "
                  "number of vacancies at a given temperature. Explain the two types of solid solution, and the rules "
                  "that decide when one metal dissolves in another. Describe edge and screw dislocations and the Burgers "
                  "vector. And describe grain boundaries and grain size.",
    "classes": "Crystal defects are sorted by their dimension. Point defects are zero-dimensional: one missing or extra "
               "atom. Line defects are one-dimensional: the dislocations. Interfacial defects are two-dimensional: "
               "surfaces and grain boundaries. And volume defects are three-dimensional: pores, cracks and inclusions.",
    "vac": "Let's start with the simplest point defect: the vacancy. A lattice site where an atom should be, but isn't. "
           "The neighbours relax slightly into the gap. Vacancies are not a manufacturing mistake. Every crystal above "
           "absolute zero must contain them, because they increase the disorder, the entropy, of the crystal.",
    "vac_eq": "The number of vacancies, N V, grows exponentially with temperature. N V equals N, times the exponential of "
              "minus Q V over k T. N is the number of atomic sites per cubic metre. Q V is the energy needed to form one "
              "vacancy. k is Boltzmann's constant, and T is the absolute temperature, in kelvin.",
    "vac_ex": "Let's try copper at one thousand degrees Celsius. Q V is zero point nine electron volts. First, the number of "
              "sites: N equals Avogadro's number times the density, over the molar mass. That's about eight times ten to "
              "the twenty-eight atoms per cubic metre.",
    "vac_ex2": "Next, k T. Boltzmann's constant is eight point six two times ten to the minus five electron volts per kelvin. "
               "Times one thousand two hundred and seventy-three kelvin: zero point one one zero electron volts. So Q V "
               "over k T is about eight point two. The exponential of minus eight point two is two point seven times ten "
               "to the minus four.",
    "vac_ex3": "So N V is about two times ten to the twenty-five vacancies per cubic metre. That's one empty site for every "
               "three thousand six hundred or so. At room temperature, the same formula gives about one in three "
               "thousand million million. That's why heating speeds up everything that needs atoms to move.",
    "vac_plot": "Here is that fraction against temperature, on a logarithmic scale. It climbs by twelve orders of magnitude "
                "between room temperature and the melting point. This is the key to diffusion, in the next lecture.",
    "self_int": "The opposite defect is the self-interstitial: an extra atom of the same metal, squeezed into a gap between "
                "lattice sites. Because metal atoms are large and the gaps are small, it badly distorts its neighbours. "
                "So self-interstitials are very rare compared with vacancies.",
    "impur": "Real metals also contain atoms of other elements, called impurities, or, when we add them on purpose, alloying "
             "elements. The result is a solid solution: the crystal structure stays the same, but some atoms are "
             "different.",
    "subst": "There are two kinds. In a substitutional solid solution, the solute atom replaces a host atom on a lattice "
             "site. Copper and nickel are the classic example: they dissolve in each other in any proportion.",
    "inter": "In an interstitial solid solution, small solute atoms, like carbon, nitrogen or hydrogen, fit into the gaps "
             "between the host atoms. Carbon in iron is the most important example in all of metallurgy: it's what turns "
             "iron into steel.",
    "hume": "When does one metal dissolve well in another, substitutionally? The Hume-Rothery rules. One: the atomic radii "
            "should differ by less than about fifteen percent. Two: the same crystal structure. Three: similar "
            "electronegativities, otherwise they tend to form compounds instead. Four: similar valence.",
    "cuni": "Copper and nickel pass all four. Their radii are zero point one two eight and zero point one two five "
            "nanometres: less than three percent apart. Both are FCC, with similar electronegativity. So they mix "
            "completely, at any composition.",
    "carbon": "Now a surprise. Carbon dissolves up to two point one four percent by weight in FCC iron, but only zero point "
              "zero two two percent in BCC iron. That's a hundred times less, even though BCC is less tightly packed! The "
              "reason: BCC has more holes, but they're smaller. The biggest hole in FCC fits a sphere of zero point four "
              "one four R. The biggest in BCC, only zero point two nine one R. Carbon is too big for BCC's holes.",
    "disl": "Now the line defects: dislocations. This is an edge dislocation. Look at the top half of the crystal: there's "
            "an extra half-plane of atoms, squeezed in, ending in the middle. The line where it ends is the dislocation "
            "line, which runs into the screen. We mark it with this upside-down T symbol.",
    "burg_intro": "To describe a dislocation, we use the Burgers vector, b. Here's the recipe. Draw a closed loop, atom to "
                  "atom, in a perfect crystal: for example, four steps right, four up, four left, and four down. You end "
                  "exactly where you started.",
    "burg": "Now draw the same loop, with the same numbers of steps, around the dislocation. This time, the loop does not "
            "close. The vector needed to close it is the Burgers vector, b. For an edge dislocation, b is perpendicular to "
            "the dislocation line. Its length is one atomic spacing.",
    "glide": "Now the answer to our puzzle. Apply a shear stress, and the dislocation glides. Watch: it moves by breaking "
             "and remaking just one row of bonds at a time, not all the bonds at once. That needs far less force.",
    "glide2": "When it reaches the surface, the top of the crystal has shifted by one Burgers vector: a small step. It's "
              "like moving a heavy rug by pushing a ruck along it, instead of dragging the whole rug. This is plastic "
              "deformation, and it's why real metals are ductile, and so much weaker than perfect crystals.",
    "screw": "There's a second type: the screw dislocation. Here, the atomic planes form a spiral ramp around the "
             "dislocation line, like a multi-storey car park. The Burgers vector is parallel to the line. Most real "
             "dislocations are mixed: part edge, part screw.",
    "density": "And there are lots of them. We measure dislocation density as the total length of dislocation line per "
               "volume. In a carefully annealed metal, it's around ten to the eleven metres per cubic metre. In a heavily "
               "deformed metal, up to ten to the sixteen. That's about ten thousand kilometres of dislocation line in "
               "one cubic millimetre.",
    "gb": "Next, interfacial defects. Most metals are polycrystalline: made of many small crystals, called grains, each "
          "with its own orientation. Where two grains meet, the atoms can't fit both patterns. That mismatch zone, a few "
          "atoms wide, is a grain boundary.",
    "gb2": "Under the microscope, after polishing and etching, the boundaries appear as dark lines, because they're more "
           "reactive. When the misorientation is small, a few degrees, we call it a low-angle boundary: it's really a wall "
           "of dislocations. Large misorientations give high-angle boundaries.",
    "astm": "Grain size matters, so it's standardised. The ASTM grain size number n is defined by: N equals two to the "
            "power n minus one, where N is the number of grains per square inch, seen at one hundred times "
            "magnification. For example, n equals six gives two to the five: thirty-two grains per square inch. A "
            "bigger n means smaller grains.",
    "astm2": "Why care? Grain boundaries block dislocations. More boundaries, from smaller grains, means a stronger and "
             "tougher metal. We'll see this in the lecture on strengthening. Other interfaces include twin boundaries, "
             "phase boundaries, and the free surface itself.",
    "volume": "Finally, volume defects: pores from gas or shrinkage, cracks, and inclusions, which are particles of "
              "foreign material, like oxides or sulphides from steelmaking. They are usually bad news: they concentrate "
              "stress, and that's where fracture begins.",
    "why": "So here's the big picture. Vacancies let atoms move: that's diffusion. Solute atoms make alloys stronger. "
           "Dislocations make metals ductile, and blocking them makes metals strong. And grain boundaries control "
           "strength, toughness and corrosion. Almost every property we'll study is controlled by a defect.",
    "check_q": "Check yourself. The same piece of iron can hold a hundred times more carbon at one thousand degrees Celsius "
               "than at room temperature. Using today's lecture, explain why. Pause and think.",
    "check_a": "At one thousand degrees, iron is FCC. Its largest interstitial hole fits a sphere of zero point four one four "
               "R, big enough for carbon with a little squeezing. At room temperature, iron is BCC, whose holes are much "
               "smaller: zero point two nine one R. Carbon barely fits. This one fact is the basis of the heat treatment "
               "of steel.",
    "summary": "Let's summarise. Point defects: vacancies, whose number grows exponentially with temperature, and "
               "self-interstitials. Solid solutions: substitutional and interstitial, with the Hume-Rothery rules. Line "
               "defects: edge and screw dislocations, described by the Burgers vector, which glide to make metals "
               "deform. Interfacial defects: grain boundaries, measured by the ASTM grain size number. And volume "
               "defects: pores, cracks and inclusions.",
    "next": "Next come the workshops for this lecture, with step-by-step calculations. And then lecture four: diffusion, how "
            "atoms move through a solid, using exactly these vacancies. This is The Science Lantern.",
}
CAPS = {
    "intro": "Perfect copper crystal: > 1 GPa to slide planes. Real pure copper crystal: ~1 MPa. More than 1000× weaker.",
    "vac_eq": "N_v = N · exp(−Q_v / kT). N: sites per m³; Q_v: vacancy formation energy; k: Boltzmann; T in kelvin.",
    "vac_ex": "Cu at 1000 °C: Q_v = 0.9 eV. N = N_A ρ / A = (6.022×10²³ × 8.4 g/cm³) / 63.5 g/mol ≈ 8.0×10²⁸ m⁻³.",
    "vac_ex2": "kT = 8.62×10⁻⁵ eV/K × 1273 K = 0.110 eV. Q_v/kT ≈ 8.2. exp(−8.2) ≈ 2.7×10⁻⁴.",
    "vac_ex3": "N_v ≈ 2.2×10²⁵ m⁻³: about 1 site in 3600. At 20 °C: about 1 in 3×10¹⁵.",
    "cuni": "Cu R = 0.128 nm, Ni R = 0.125 nm (< 3 % apart), both FCC → complete solid solubility.",
    "carbon": "Max C: 2.14 wt% in FCC γ-Fe (1147 °C) vs 0.022 wt% in BCC α-Fe (727 °C). Largest hole: 0.414R (FCC) vs 0.291R (BCC).",
    "density": "Dislocation density: ~10¹¹ m⁻² annealed, up to ~10¹⁶ m⁻² heavily deformed (≈ 10 000 km per mm³).",
    "astm": "ASTM grain size: N = 2ⁿ⁻¹ grains per square inch at 100×. n = 6 → 2⁵ = 32 grains/in².",
}


def inside(p, poly):
    x, y = p[0], p[1]
    ins = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i][0], poly[i][1]
        x2, y2 = poly[(i + 1) % n][0], poly[(i + 1) % n][1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            ins = not ins
    return ins


class L03Defects(MetLecture):
    NUM, TITLE, SUBTITLE = 3, "Defects in Crystals", "the imperfections that make metals useful"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 4",
               "D. Hull & D.J. Bacon, Introduction to Dislocations, 5th ed., Butterworth-Heinemann (2011)",
               "R.E. Reed-Hill & R. Abbaschian, Physical Metallurgy Principles, 3rd ed., PWS (1994)",
               "ASTM E112-13, Standard Test Methods for Determining Average Grain Size (2013)",
               "Fe-C solubility limits: ASM Handbook Vol. 3, Alloy Phase Diagrams (2016)"]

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

    def sq_lattice(self, nx, ny, d, c, r, color=FE, skip=(), push=None):
        g = VGroup()
        pts = {}
        for j in range(ny):
            for i in range(nx):
                if (i, j) in skip:
                    continue
                p = np.array(c, float) + d * np.array([i - (nx - 1) / 2, j - (ny - 1) / 2, 0])
                if push is not None:
                    p = p + push(p)
                pts[(i, j)] = p
                g.add(Circle(r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.5).move_to(p))
        g.pts = pts
        return g

    def radial(self, centre, amp, reach):
        def f(p):
            v = p - centre
            r = np.linalg.norm(v)
            if r < 1e-6 or r > reach:
                return np.zeros(3)
            return v / r * amp * (reach - r) / reach
        return f

    def pn_positions(self, xs, ys, xc, b, w):
        out = []
        for y in ys:
            for x in xs:
                s = b * (0.5 - np.arctan((x - xc) / w) / PI)
                out.append(np.array([x + (s / 2 if y > 0 else -s / 2), y, 0]))
        return out

    def construct(self):
        self.setup_lecture()

        # ---- intro: perfect vs real strength ---------------------------------------------------------------------------
        bars = VGroup()
        ax = Line(LEFT * 4.5 + DOWN * 1.6, RIGHT * 4.5 + DOWN * 1.6, stroke_color=GREY_B, stroke_width=3)
        b1 = Rectangle(width=2.2, height=3.6, fill_color=GOLD, fill_opacity=1, stroke_width=0).next_to(ax, UP, buff=0).shift(LEFT * 2.2)
        b2 = Rectangle(width=2.2, height=0.04, fill_color=RED_M, fill_opacity=1, stroke_width=0).next_to(ax, UP, buff=0).shift(RIGHT * 2.2)
        l1 = VGroup(T("perfect copper crystal", 26, WHITE, BOLD), T("> 1 GPa", 32, GOLD, HEAVY)).arrange(DOWN, buff=0.12).next_to(ax, DOWN, buff=0.2).set_x(b1.get_x())
        l2 = VGroup(T("real pure copper crystal", 26, WHITE, BOLD), T("≈ 1 MPa", 32, RED_M, HEAVY)).arrange(DOWN, buff=0.12).next_to(ax, DOWN, buff=0.2).set_x(b2.get_x())
        q = T("> 1000× weaker. Why?", 40, WHITE, HEAVY).move_to(RIGHT * 2.2 + UP * 1.0)
        bars.add(ax, b1, b2, l1, l2, q)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(Create(ax), run_time=0.5)
            self.play(GrowFromEdge(b1, DOWN), FadeIn(l1), run_time=1.2)
            self.pause(t.duration * 0.25 - 1.7)
            self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), run_time=0.8)
            self.play(FadeIn(q, scale=1.2), run_time=0.7)
            self.pause(t.duration * 0.72 - t.duration * 0.25 - 1.5)
            self.play(FadeOut(bars), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.5))
            self.play(Indicate(rm[1][2], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["classify defects by their dimension (0D, 1D, 2D, 3D)",
                              "calculate the number of vacancies at a temperature",
                              "explain substitutional and interstitial solid solutions",
                              "describe edge and screw dislocations and the Burgers vector",
                              "describe grain boundaries and the ASTM grain size"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. classification ----------------------------------------------------------------------------------------------
        cards = VGroup()
        icons = [
            self.sq_lattice(4, 3, 0.36, ORIGIN, 0.12, skip=((2, 1),)),
            VGroup(dislocation_lattice(0.0, a=0.3, cols=7, rows=5, radius=0.09), dislocation_symbol(GOLD, 0.24).move_to(DOWN * 0.08)),
            VGroup(self.sq_lattice(3, 4, 0.3, LEFT * 0.5, 0.1), self.sq_lattice(3, 4, 0.3, RIGHT * 0.55, 0.1, color=HOT).rotate(0.45)),
            VGroup(Circle(0.55, fill_color="#5D6D7E", fill_opacity=0.6, stroke_color=GREY_B), Circle(0.18, fill_color=BLACK, fill_opacity=1, stroke_color=RED_M, stroke_width=3).shift(LEFT * 0.15 + UP * 0.1),
                   Line(RIGHT * 0.05 + DOWN * 0.3, RIGHT * 0.45 + DOWN * 0.05, stroke_color=RED_M, stroke_width=4)),
        ]
        names = [("0D  point", "vacancies, interstitials,\nimpurity atoms"), ("1D  line", "dislocations"),
                 ("2D  interfacial", "grain boundaries,\nsurfaces"), ("3D  volume", "pores, cracks,\ninclusions")]
        for ic, (h, d) in zip(icons, names):
            bg = card(3.0, 3.6, GOLD)
            ic.scale_to_fit_width(min(2.2, ic.width)).move_to(bg.get_center() + UP * 0.7)
            hh = T(h, 26, GOLD, HEAVY).move_to(bg.get_center() + DOWN * 0.55)
            dd = T(d, 20, GREY_A, BOLD).next_to(hh, DOWN, buff=0.2)
            cards.add(VGroup(bg, ic, hh, dd))
        cards.arrange(RIGHT, buff=0.3).move_to(DOWN * 0.2)
        with self.say("classes") as t:
            self.play(FadeOut(ob), run_time=0.5)
            self.set_chapter(1, "Types of defects")
            for k, f in enumerate((0.08, 0.38, 0.58, 0.78)):
                self.at(t, f)
                self.play(FadeIn(cards[k], shift=UP * 0.2), run_time=0.7)

        # ---- 2. vacancies --------------------------------------------------------------------------------------------------
        d = 0.62
        vc = LEFT * 3.3 + DOWN * 0.2
        vpos = vc + np.array([0, 0, 0])
        perfect = self.sq_lattice(7, 7, d, vc, 0.25)
        relaxed = self.sq_lattice(7, 7, d, vc, 0.25, skip=((3, 3),), push=lambda p: -self.radial(vpos, 0.07, 1.3 * d)(p))
        ghost = DashedVMobject(Circle(0.25, stroke_color=GOLD, stroke_width=3), num_dashes=12).move_to(vpos)
        vtxt = VGroup(T("vacancy", 40, GOLD, HEAVY), T("an empty lattice site", 28, WHITE, BOLD),
                      T("neighbours relax inward", 26, GREY_A, BOLD), T("always present above 0 K (entropy)", 26, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        vtxt.move_to(RIGHT * 2.9 + UP * 0.2)
        with self.say("vac") as t:
            self.play(FadeOut(cards), run_time=0.5)
            self.set_chapter(2, "Point defects: vacancies")
            self.play(FadeIn(perfect), run_time=0.7)
            self.pause(t.duration * 0.12)
            self.play(FadeOut(perfect[24], scale=0.3), FadeIn(ghost), FadeIn(vtxt[0]), FadeIn(vtxt[1]), run_time=0.9)
            self.remove(perfect)
            self.add(relaxed, ghost)
            self.pause(t.duration * 0.3 - 1.6)
            self.play(FadeIn(vtxt[2]), run_time=0.6)
            self.pause(t.duration * 0.25)
            self.play(FadeIn(vtxt[3]), run_time=0.6)

        eq = MathTex(r"N_v", r"=", r"N", r"\exp\!\left(-\frac{Q_v}{k\,T}\right)", font_size=78, color=GOLD).move_to(UP * 1.5)
        leg = self.table(["symbol", "meaning", "unit"],
                         [["Nv", "number of vacancies", "per m³"], ["N", "number of atomic sites", "per m³"],
                          ["Qv", "energy to form one vacancy", "eV (or J/mol)"], ["k", "Boltzmann: 8.62 × 10⁻⁵ eV/K", "eV/K"], ["T", "absolute temperature", "K"]],
                         [2.0, 6.0, 2.8], size=26).move_to(DOWN * 1.3)
        with self.say("vac_eq") as t:
            self.clear()
            self.set_chapter(2, "Point defects: vacancies")
            self.play(Write(eq), run_time=1.6)
            self.play(FadeIn(leg[0]), Create(leg[1]), run_time=0.5)
            for k, f in enumerate((0.3, 0.45, 0.6, 0.75, 0.88)):
                self.at(t, f)
                self.play(FadeIn(leg[2 + k], shift=RIGHT * 0.2), run_time=0.5)

        exh = VGroup(chip("EXAMPLE", GOLD, 22), T("copper at 1000 °C (1273 K),  Qv = 0.9 eV", 30, WHITE, HEAVY)).arrange(RIGHT, buff=0.25).move_to(UP * 2.55)
        s1 = MathTex(r"N = \frac{N_A\,\rho}{A} = \frac{6.022\times10^{23} \times 8.4\ \text{g/cm}^3}{63.5\ \text{g/mol}} \approx 8.0\times10^{22}\ \text{cm}^{-3} = 8.0\times10^{28}\ \text{m}^{-3}", font_size=40)
        s2 = MathTex(r"kT = 8.62\times10^{-5} \times 1273 = 0.110\ \text{eV} \qquad \frac{Q_v}{kT} = \frac{0.9}{0.110} \approx 8.2", font_size=40)
        s3 = MathTex(r"\exp(-8.2) \approx 2.7\times10^{-4}", font_size=44)
        s4 = MathTex(r"N_v = 8.0\times10^{28} \times 2.7\times10^{-4} \approx 2.2\times10^{25}\ \text{m}^{-3}", font_size=46, color=GOLD)
        steps = VGroup(s1, s2, s3, s4).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(DOWN * 0.15)
        for m in steps:
            fitw(m, 12.6)
        steps.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(DOWN * 0.15)
        r1 = T("≈ 1 empty site in 3600", 30, GOLD, BOLD)
        r2 = T("at 20 °C: ≈ 1 in 3 × 10¹⁵", 30, GREY_A, BOLD)
        rr = VGroup(r1, r2).arrange(RIGHT, buff=1.0).next_to(steps, DOWN, buff=0.4)
        with self.say("vac_ex") as t:
            self.clear()
            self.play(FadeIn(exh), run_time=0.7)
            self.pause(t.duration * 0.4 - 0.7)
            self.play(Write(s1), run_time=1.8)
        with self.say("vac_ex2") as t:
            self.play(Write(s2), run_time=1.6)
            self.pause(t.duration * 0.7 - 1.6)
            self.play(Write(s3), run_time=1.0)
        with self.say("vac_ex3") as t:
            self.play(Write(s4), run_time=1.4)
            self.play(Circumscribe(s4, color=GOLD), run_time=0.8)
            self.pause(t.duration * 0.35 - 2.2)
            self.play(FadeIn(r1), run_time=0.6)
            self.pause(t.duration * 0.25)
            self.play(FadeIn(r2), run_time=0.6)

        axv = Axes(x_range=[200, 1400, 200], y_range=[-16, -2, 2], x_length=8.6, y_length=4.4, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_numbers": False}).move_to(DOWN * 0.15 + RIGHT * 0.4)
        xt = VGroup(*[T(str(v), 20, GREY_A).next_to(axv.c2p(v, -16), DOWN, buff=0.15) for v in (200, 400, 600, 800, 1000, 1200, 1400)])
        yt = VGroup(*[MathTex(rf"10^{{{v}}}", font_size=28, color=GREY_A).next_to(axv.c2p(200, v), LEFT, buff=0.15) for v in (-16, -12, -8, -4)])
        xl = T("temperature (K)", 24, GREY_A).next_to(xt, DOWN, buff=0.15)
        yl = T("Nv / N", 24, GREY_A).rotate(PI / 2).next_to(yt, LEFT, buff=0.2)
        cur = axv.plot(lambda T_: -0.9 / (8.617e-5 * T_) / np.log(10), x_range=[270, 1356], color=GOLD, stroke_width=6)
        rt_dot = VGroup(Dot(axv.c2p(293, -0.9 / (8.617e-5 * 293) / np.log(10)), color=WHITE), T("20 °C", 22, WHITE, BOLD))
        rt_dot[1].next_to(rt_dot[0], RIGHT, buff=0.15)
        mp = VGroup(Dot(axv.c2p(1356, -0.9 / (8.617e-5 * 1356) / np.log(10)), color=RED_M), T("melting point of Cu", 22, RED_M, BOLD))
        mp[1].next_to(mp[0], LEFT, buff=0.2).shift(UP * 0.25)
        with self.say("vac_plot") as t:
            self.clear()
            self.play(Create(axv), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), run_time=1.0)
            self.play(Create(cur), run_time=rt(t.duration * 0.35, 1.5), rate_func=linear)
            self.play(FadeIn(rt_dot), FadeIn(mp), run_time=0.7)

        # self-interstitial
        icen = vc + np.array([d / 2, d / 2, 0])
        si = self.sq_lattice(7, 7, d, vc, 0.25, push=self.radial(icen, 0.12, 1.4 * d))
        extra = Circle(0.25, fill_color=HOT, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(icen)
        sit = VGroup(T("self-interstitial", 40, HOT, HEAVY), T("an extra host atom in a gap", 28, WHITE, BOLD),
                     T("big distortion → very rare", 26, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 2.9 + UP * 0.2)
        with self.say("self_int") as t:
            self.clear()
            self.play(FadeIn(si), run_time=0.6)
            self.play(FadeIn(extra, scale=0.4), FadeIn(sit[0]), FadeIn(sit[1]), run_time=0.9)
            self.pause(t.duration * 0.55)
            self.play(FadeIn(sit[2]), run_time=0.6)

        # ---- 3. solid solutions -------------------------------------------------------------------------------------------------
        imp = VGroup(T("impurities  →  alloying elements", 40, WHITE, HEAVY), T("same crystal structure, some atoms different", 30, GOLD, BOLD),
                     T("= a solid solution", 34, GOLD, HEAVY)).arrange(DOWN, buff=0.4)
        with self.say("impur") as t:
            self.clear()
            self.set_chapter(3, "Solid solutions")
            self.play(FadeIn(imp[0]), run_time=0.8)
            self.pause(t.duration * 0.5 - 0.8)
            self.play(FadeIn(imp[1]), run_time=0.6)
            self.play(FadeIn(imp[2]), run_time=0.6)

        sub = solid_solution("substitutional", a=0.55, cols=8, rows=6, center=LEFT * 3.4 + DOWN * 0.2)
        itl = solid_solution("interstitial", a=0.55, cols=8, rows=6, center=RIGHT * 3.4 + DOWN * 0.2)
        ls = VGroup(T("substitutional", 32, "#E59866", HEAVY), T("solute replaces a host atom", 24, WHITE, BOLD), T("e.g. Ni in Cu", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.12).next_to(sub, UP, buff=0.3)
        li = VGroup(T("interstitial", 32, GOLD, HEAVY), T("small solute in the gaps", 24, WHITE, BOLD), T("e.g. C, N, H in Fe", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.12).next_to(itl, UP, buff=0.3)
        with self.say("subst") as t:
            self.clear()
            self.play(FadeIn(sub[0]), FadeIn(ls), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in sub[1]], lag_ratio=0.2), run_time=1.2)
        with self.say("inter") as t:
            self.play(FadeIn(itl[0]), FadeIn(li), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in itl[1]], lag_ratio=0.2), run_time=1.2)

        hr = VGroup(T("Hume-Rothery rules (substitutional)", 34, GOLD, HEAVY),
                    T("1.  atomic radii differ by less than ~15 %", 30, WHITE, BOLD),
                    T("2.  same crystal structure", 30, WHITE, BOLD),
                    T("3.  similar electronegativity (else compounds form)", 30, WHITE, BOLD),
                    T("4.  similar valence", 30, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to(UP * 0.2)
        with self.say("hume") as t:
            self.clear()
            self.play(FadeIn(hr[0]), run_time=0.6)
            for k, f in enumerate((0.15, 0.45, 0.6, 0.85)):
                self.at(t, f)
                self.play(FadeIn(hr[1 + k], shift=RIGHT * 0.2), run_time=0.5)
        cn = self.table(["property", "Cu", "Ni", "rule"], [["radius (nm)", "0.128", "0.125", "< 3 % ✓"], ["structure", "FCC", "FCC", "✓"],
                                                 ["electronegativity", "1.9", "1.8", "✓"]], [3.6, 2.0, 2.0, 2.4], size=30).move_to(DOWN * 0.1)
        cnr = T("→ Cu and Ni mix completely, at any composition", 30, GOLD, BOLD).next_to(cn, DOWN, buff=0.5)
        with self.say("cuni") as t:
            self.clear()
            self.play(FadeIn(cn[0]), Create(cn[1]), run_time=0.6)
            for k, f in enumerate((0.05, 0.4, 0.55)):
                self.at(t, f)
                self.play(FadeIn(cn[2 + k], shift=RIGHT * 0.2), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeIn(cnr), run_time=0.6)

        # carbon in FCC vs BCC holes
        Rf = 0.62
        k_ = Rf / 0.85
        fcc_face = VGroup(*[Circle(Rf, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(LEFT * 3.4 + UP * 0.7 + np.array(p) * Rf * np.sqrt(2))
                            for p in ((-1, 0, 0), (1, 0, 0), (0, 1, 0), (0, -1, 0))])
        oct_h = Circle(0.414 * Rf, fill_color=GOLD, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 3.4 + UP * 0.7)
        bcc_c = RIGHT * 3.4 + UP * 0.7
        bcc_face = VGroup(*[Circle(Rf, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(bcc_c + k_ * np.array(p)) for p in
                            ((-1.0, -0.75, 0), (1.0, -0.75, 0), (0, 0.85, 0))])
        tet_h = Circle(0.291 * Rf, fill_color=GOLD, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(bcc_c + k_ * np.array([0, -0.2, 0]))
        lf = VGroup(T("FCC iron (γ)", 30, WHITE, HEAVY), T("largest hole: 0.414 R", 26, GOLD, BOLD), T("C up to 2.14 wt%", 28, GREEN_M, HEAVY)).arrange(DOWN, buff=0.15).next_to(fcc_face, DOWN, buff=0.3)
        lb = VGroup(T("BCC iron (α)", 30, WHITE, HEAVY), T("largest hole: 0.291 R", 26, GOLD, BOLD), T("C only 0.022 wt%", 28, RED_M, HEAVY)).arrange(DOWN, buff=0.15).next_to(bcc_face, DOWN, buff=0.3).set_y(lf.get_y())
        sch = T("schematic, not to scale", 20, GREY_B).move_to(UP * 2.55 + RIGHT * 0.0)
        with self.say("carbon") as t:
            self.clear()
            self.play(FadeIn(fcc_face), FadeIn(bcc_face), FadeIn(lf[0]), FadeIn(lb[0]), FadeIn(sch), run_time=0.8)
            self.play(FadeIn(lf[2]), FadeIn(lb[2]), run_time=0.8)
            self.at(t, 0.55)
            self.play(GrowFromCenter(oct_h), GrowFromCenter(tet_h), FadeIn(lf[1]), FadeIn(lb[1]), run_time=1.0)

        # ---- 4. dislocations -----------------------------------------------------------------------------------------------------
        a = 0.42
        dl0 = dislocation_lattice(0.0, a=a, cols=25, rows=12, radius=0.13, center=DOWN * 0.3, highlight=HOT)
        dl = VGroup(*[m for m in dl0 if abs(m.get_center()[0]) < 11 * a / 2 * 1.0 + 0.05])
        sym = dislocation_symbol(GOLD, 0.4).move_to(DOWN * 0.3 + DOWN * 0.12)
        hp = T("extra half-plane", 28, HOT, HEAVY).move_to(UP * 2.55 + RIGHT * 0.0)
        with self.say("disl") as t:
            self.clear()
            self.set_chapter(4, "Line defects: dislocations")
            self.play(FadeIn(dl), run_time=1.0)
            self.at(t, 0.25)
            self.play(Indicate(VGroup(*[m for m in dl if m.get_color() == ManimColor(HOT)]), color=HOT, scale_factor=1.3), FadeIn(hp), run_time=1.2)
            self.at(t, 0.7)
            self.play(FadeIn(sym, scale=1.5), run_time=0.6)

        # Burgers circuit: perfect crystal
        cols, rows = 13, 8
        def lattice_pts(disloc):
            xs = (np.arange(cols) - (cols - 1) / 2) * 0.5
            ys = (np.arange(rows) - (rows - 1) / 2) * 0.5
            P = []
            for y in ys:
                for x in xs:
                    if disloc:
                        dx, dy = x - 0.25, y - 0.0
                        r2 = dx * dx + dy * dy
                        nu = 0.3
                        ux = 0.5 / (2 * PI) * (np.arctan2(dy, dx) + dx * dy / (2 * (1 - nu) * r2))
                        uy = -0.5 / (2 * PI) * ((1 - 2 * nu) / (4 * (1 - nu)) * np.log(r2 / 0.25) + (dx * dx - dy * dy) / (4 * (1 - nu) * r2))
                        P.append(np.array([x + ux, y + uy, 0]))
                    else:
                        P.append(np.array([x, y, 0]))
            return np.array(P)

        def circuit(P, start_xy):
            k0 = int(np.argmin(((P[:, :2] - np.array(start_xy)) ** 2).sum(1)))
            path = [P[k0]]
            for dvec in ((0.5, 0), (0, 0.5), (-0.5, 0), (0, -0.5)):
                for _ in range(4):
                    tgt = path[-1][:2] + np.array(dvec)
                    k = int(np.argmin(((P[:, :2] - tgt) ** 2).sum(1)))
                    path.append(P[k])
            return path

        def draw(P, shift):
            return VGroup(*[Circle(0.12, fill_color=FE, fill_opacity=1, stroke_width=0).move_to(p + shift) for p in P if abs(p[0]) < 2.85])

        L = LEFT * 3.5 + DOWN * 0.2
        Rr = RIGHT * 3.2 + DOWN * 0.2
        P0 = lattice_pts(False)
        p0 = circuit(P0, (-1.0, -1.25))
        g0 = draw(P0, L)
        c0 = VMobject(stroke_color=GOLD, stroke_width=5).set_points_as_corners([p + L for p in p0])
        st0 = Dot(p0[0] + L, radius=0.1, color=GREEN_M)
        ok0 = T("closes ✓", 28, GREEN_M, HEAVY).next_to(g0, DOWN, buff=0.25)
        lab0 = T("perfect crystal", 28, WHITE, HEAVY).next_to(g0, UP, buff=0.25)
        with self.say("burg_intro") as t:
            self.clear()
            self.play(FadeIn(g0), FadeIn(lab0), run_time=0.8)
            self.at(t, 0.35)
            self.play(FadeIn(st0, scale=1.5), run_time=0.4)
            self.play(Create(c0), run_time=rt(t.duration * 0.4, 2.0), rate_func=linear)
            self.play(FadeIn(ok0), run_time=0.5)

        P1 = lattice_pts(True)
        p1 = circuit(P1, (-1.0, -1.25))
        g1 = draw(P1, Rr)
        c1 = VMobject(stroke_color=GOLD, stroke_width=5).set_points_as_corners([p + Rr for p in p1])
        st1 = Dot(p1[0] + Rr, radius=0.1, color=GREEN_M)
        bvec = Arrow(p1[-1] + Rr, p1[0] + Rr, buff=0, stroke_width=8, color=RED_M, max_tip_length_to_length_ratio=0.45)
        bl = MathTex(r"\vec b", font_size=48, color=RED_M).next_to(bvec, DOWN, buff=0.12)
        sym1 = dislocation_symbol(HOT, 0.3).move_to(Rr + np.array([0.25, -0.12, 0]))
        lab1 = T("around a dislocation", 28, WHITE, HEAVY).next_to(g1, UP, buff=0.25)
        no1 = T("does not close: the gap is b", 28, RED_M, HEAVY).next_to(g1, DOWN, buff=0.25)
        with self.say("burg") as t:
            self.play(FadeIn(g1), FadeIn(lab1), FadeIn(sym1), run_time=0.8)
            self.play(FadeIn(st1, scale=1.5), run_time=0.3)
            self.play(Create(c1), run_time=rt(t.duration * 0.3, 2.0), rate_func=linear)
            self.at(t, 0.4)
            self.play(GrowArrow(bvec), FadeIn(bl), FadeIn(no1), run_time=0.9)

        # glide (Peierls-Nabarro-like slip step)
        xs = (np.arange(19) - 9) * 0.5
        ys = (np.arange(8) - 3.5) * 0.5
        core = ValueTracker(-9.0)
        atoms = VGroup(*[Circle(0.15, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.5) for _ in range(len(xs) * len(ys))])
        base = DOWN * 0.4

        def upd(g):
            P = self.pn_positions(xs, ys, core.get_value(), 0.5, 0.45)
            for m, p in zip(g, P):
                m.move_to(p + base)
        upd(atoms)
        atoms.add_updater(upd)
        gsym = dislocation_symbol(GOLD, 0.35)
        gsym.add_updater(lambda m: m.move_to(base + np.array([np.clip(core.get_value(), -5.2, 5.2), -0.12, 0])).set_opacity(1 if abs(core.get_value()) < 5.0 else 0))
        tau_t = VGroup(Arrow(LEFT * 3 + UP * 2.0, RIGHT * 0.2 + UP * 2.0, color=RED_M, stroke_width=6), MathTex(r"\tau", font_size=50, color=RED_M)).arrange(RIGHT, buff=0.15).move_to(LEFT * 1.6 + UP * 2.25)
        tau_b = VGroup(MathTex(r"\tau", font_size=50, color=RED_M), Arrow(RIGHT * 3 + DOWN * 3.0, LEFT * 0.2 + DOWN * 3.0, color=RED_M, stroke_width=6)).arrange(RIGHT, buff=0.15).move_to(RIGHT * 1.6 + DOWN * 2.6)
        with self.say("glide") as t:
            self.clear()
            self.set_chapter(4, "Line defects: dislocations")
            self.add(atoms, gsym)
            self.play(FadeIn(atoms), FadeIn(tau_t), FadeIn(tau_b), run_time=0.8)
            self.play(core.animate.set_value(-3.0), run_time=1.2, rate_func=linear)
            self.play(core.animate.set_value(3.0), run_time=rt(t.duration - 3.0, 3.0), rate_func=linear)
        step = T("step = b", 28, GOLD, HEAVY).move_to(RIGHT * 5.4 + DOWN * 0.1)
        rug = T("like moving a rug by pushing a ruck along it", 28, WHITE, BOLD).move_to(UP * 2.3 + RIGHT * 0.6)
        with self.say("glide2") as t:
            self.play(core.animate.set_value(12.0), run_time=2.5, rate_func=linear)
            self.play(FadeIn(step), FadeOut(tau_t), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(rug), run_time=0.8)
        atoms.clear_updaters()
        gsym.clear_updaters()

        # screw + mixed
        def mini(kind, c):
            line = Arrow(c + LEFT * 1.3, c + RIGHT * 1.3, buff=0, color=WHITE, stroke_width=5)
            if kind == "edge":
                bv = Arrow(c + DOWN * 0.1, c + UP * 1.1, buff=0, color=RED_M, stroke_width=7)
            else:
                bv = Arrow(c + LEFT * 0.6 + UP * 0.45, c + RIGHT * 0.6 + UP * 0.45, buff=0, color=RED_M, stroke_width=7)
            return VGroup(line, bv, T("dislocation line", 20, GREY_A).next_to(line, DOWN, buff=0.15),
                          MathTex(r"\vec b", font_size=40, color=RED_M).next_to(bv, UP if kind == "edge" else UP, buff=0.1))
        ramp = VGroup()
        cR = RIGHT * 3.4 + DOWN * 0.2
        for k in range(14):
            ang = k * 0.45
            r_ = 1.6
            p1_ = cR + np.array([r_ * np.cos(ang) * 0.9, r_ * np.sin(ang) * 0.38 + k * 0.1 - 0.7, 0])
            ramp.add(Dot(p1_, radius=0.15, color=FE if np.sin(ang) < 0 else HOT))
        ramp.add(DashedLine(cR + DOWN * 1.4, cR + UP * 1.4, color=WHITE, stroke_width=3))
        e_m = mini("edge", LEFT * 3.4 + DOWN * 0.6).scale(1.5)
        s_m = mini("screw", LEFT * 3.4 + DOWN * 0.6).scale(1.5)
        te = VGroup(T("edge: b ⊥ line", 30, WHITE, HEAVY)).next_to(e_m, UP, buff=0.5)
        ts = VGroup(T("screw: b ∥ line", 30, WHITE, HEAVY)).next_to(e_m, UP, buff=0.5)
        rl = T("a spiral ramp of atomic planes", 24, GREY_A, BOLD).next_to(ramp, DOWN, buff=0.3)
        mx = T("real dislocations: mixed (part edge, part screw)", 28, GOLD, BOLD).move_to(DOWN * 2.45)
        with self.say("screw") as t:
            self.clear()
            self.play(FadeIn(e_m), FadeIn(te), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m) for m in ramp], lag_ratio=0.08), FadeIn(rl), run_time=1.6)
            self.at(t, 0.45)
            self.play(Transform(e_m, s_m), Transform(te, ts), run_time=1.0)
            self.at(t, 0.75)
            self.play(FadeIn(mx), run_time=0.6)

        dens = VGroup(MathTex(r"\rho_\perp = \frac{\text{total dislocation length}}{\text{volume}}\quad [\text{m}/\text{m}^3 = \text{m}^{-2}]", font_size=44),
                      self.table(["state", "dislocation density"], [["carefully annealed", "≈ 10¹¹ m⁻²"], ["heavily deformed", "up to ≈ 10¹⁶ m⁻²"]], [5.0, 4.8], size=30),
                      T("≈ 10 000 km of dislocation line in 1 mm³", 34, GOLD, HEAVY)).arrange(DOWN, buff=0.55).move_to(DOWN * 0.1)
        with self.say("density") as t:
            self.clear()
            self.play(Write(dens[0]), run_time=1.4)
            self.at(t, 0.35)
            self.play(FadeIn(dens[1]), run_time=0.8)
            self.at(t, 0.75)
            self.play(FadeIn(dens[2], scale=1.15), run_time=0.8)

        # ---- 5. grain boundaries -------------------------------------------------------------------------------------------------
        regs = [[(-3.2, -2.3), (0.3, -2.3), (0.9, 0.2), (-0.6, 1.1), (-3.2, 0.6)],
                [(0.3, -2.3), (3.4, -2.3), (3.4, 0.9), (0.9, 0.2)],
                [(-3.2, 0.6), (-0.6, 1.1), (0.9, 0.2), (3.4, 0.9), (3.4, 2.4), (-3.2, 2.4)]]
        angs = [0.0, 0.55, -0.35]
        cols_ = [FE, HOT, "#5DADE2"]
        grains = VGroup()
        for poly, ang, col in zip(regs, angs, cols_):
            g = VGroup()
            R = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])
            for i in range(-12, 13):
                for j in range(-12, 13):
                    p = R @ np.array([i * 0.42, j * 0.42]) + np.array([0.13 * ang, 0.07])
                    if inside(p, poly):
                        g.add(Circle(0.14, fill_color=col, fill_opacity=1, stroke_width=0).move_to([p[0], p[1] - 0.15, 0]))
            grains.add(g)
        gbl = VGroup(*[Line([a_[0], a_[1] - 0.15, 0], [b_[0], b_[1] - 0.15, 0], stroke_color=WHITE, stroke_width=3, stroke_opacity=0.6)
                       for a_, b_ in (((0.3, -2.3), (0.9, 0.2)), ((-3.2, 0.6), (-0.6, 1.1)), ((-0.6, 1.1), (0.9, 0.2)), ((0.9, 0.2), (3.4, 0.9)))])
        gbt = T("grain boundaries", 30, WHITE, HEAVY).move_to(RIGHT * 5.3 + DOWN * 1.2)
        fitw(gbt, 2.8)
        with self.say("gb") as t:
            self.clear()
            self.set_chapter(5, "Grain boundaries")
            for k in range(3):
                self.play(FadeIn(grains[k]), run_time=0.7)
            self.at(t, 0.6)
            self.play(Create(gbl), FadeIn(gbt), run_time=1.0)

        mg = micrograph(width=7.6, height=4.6, n=36, seed=4, center=LEFT * 2.4 + DOWN * 0.3)
        mgl = T("optical micrograph (schematic): etched grain boundaries", 22, GREY_A).next_to(mg, DOWN, buff=0.2)
        lo = VGroup(T("low-angle boundary", 28, GOLD, HEAVY), T("misorientation of a few degrees", 22, WHITE, BOLD), T("= a wall of dislocations", 22, GREY_A, BOLD),
                    T("high-angle boundary", 28, GOLD, HEAVY), T("large misorientation", 22, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        lo[3].shift(DOWN * 0.3)
        lo[4].shift(DOWN * 0.3)
        lo.move_to(RIGHT * 4.3 + DOWN * 0.3)
        with self.say("gb2") as t:
            self.clear()
            self.play(FadeIn(mg), FadeIn(mgl), run_time=1.0)
            self.at(t, 0.4)
            self.play(FadeIn(lo[:3]), run_time=0.8)
            self.at(t, 0.8)
            self.play(FadeIn(lo[3:]), run_time=0.6)

        aeq = MathTex(r"N = 2^{\,n-1}", font_size=84, color=GOLD).move_to(UP * 1.6)
        al = VGroup(T("N = grains per square inch, at 100× magnification", 28, WHITE, BOLD), T("n = ASTM grain size number", 28, WHITE, BOLD)).arrange(DOWN, buff=0.25).next_to(aeq, DOWN, buff=0.4)
        aex = MathTex(r"n = 6:\quad N = 2^{5} = 32\ \text{grains/in}^2", font_size=48).next_to(al, DOWN, buff=0.5)
        ab = T("larger n  →  smaller grains", 30, GOLD, BOLD).next_to(aex, DOWN, buff=0.4)
        with self.say("astm") as t:
            self.clear()
            self.play(Write(aeq), run_time=1.0)
            self.play(FadeIn(al), run_time=0.8)
            self.at(t, 0.55)
            self.play(Write(aex), run_time=1.2)
            self.at(t, 0.85)
            self.play(FadeIn(ab), run_time=0.6)
        fine = micrograph(width=4.6, height=3.4, n=60, seed=9, center=RIGHT * 3.0 + DOWN * 0.3)
        coarse = micrograph(width=4.6, height=3.4, n=10, seed=2, center=LEFT * 3.0 + DOWN * 0.3)
        fl = VGroup(T("coarse grains", 26, WHITE, BOLD).next_to(coarse, UP, buff=0.2), T("fine grains: stronger & tougher", 26, GOLD, BOLD).next_to(fine, UP, buff=0.2))
        oth = T("other interfaces: twin boundaries · phase boundaries · free surfaces", 24, GREY_A, BOLD).next_to(VGroup(coarse, fine), DOWN, buff=0.35)
        with self.say("astm2") as t:
            self.clear()
            self.play(FadeIn(coarse), FadeIn(fine), FadeIn(fl), run_time=1.0)
            self.at(t, 0.65)
            self.play(FadeIn(oth), run_time=0.6)

        # ---- 6. volume defects ----------------------------------------------------------------------------------------------------
        blk = RoundedRectangle(width=8.0, height=4.0, corner_radius=0.2, fill_color="#4A5560", fill_opacity=1, stroke_color=GREY_B).move_to(DOWN * 0.2)
        pore = VGroup(Ellipse(width=0.9, height=0.7, fill_color=BLACK, fill_opacity=1, stroke_color=GREY_D).move_to(LEFT * 2.5 + UP * 0.4),
                      T("pore", 24, WHITE, BOLD).move_to(LEFT * 2.5 + DOWN * 0.4))
        crack = VGroup(VMobject(stroke_color=RED_M, stroke_width=5).set_points_as_corners([UP * 1.4 + RIGHT * 0.2, UP * 0.9 + RIGHT * 0.4, UP * 0.5 + RIGHT * 0.1, UP * 0.0 + RIGHT * 0.35]),
                       T("crack", 24, RED_M, BOLD).move_to(RIGHT * 0.25 + DOWN * 0.45))
        incl = VGroup(Polygon([2.2, 0.6, 0], [2.9, 0.8, 0], [3.1, 0.2, 0], [2.4, 0.0, 0], fill_color="#B9770E", fill_opacity=1, stroke_color=WHITE, stroke_width=1),
                      T("inclusion\n(e.g. oxide)", 24, HOT, BOLD).move_to(RIGHT * 2.65 + DOWN * 0.6))
        vb = T("they concentrate stress: fracture often starts here", 28, GOLD, BOLD).move_to(DOWN * 1.65)
        with self.say("volume") as t:
            self.clear()
            self.set_chapter(6, "Volume defects")
            self.play(FadeIn(blk), run_time=0.6)
            self.play(LaggedStart(FadeIn(pore), Create(crack), FadeIn(incl), lag_ratio=0.4), run_time=rt(t.duration * 0.4, 1.5))
            self.at(t, 0.72)
            self.play(FadeIn(vb), run_time=0.6)

        # ---- why it matters ------------------------------------------------------------------------------------------------------
        wt = self.table(["defect", "controls", "lecture"],
                        [["vacancies", "diffusion", "04"], ["solute atoms", "alloy strength", "06, 07"], ["dislocations", "ductility & strength", "05, 06"],
                         ["grain boundaries", "strength, toughness, corrosion", "06, 12"]], [3.8, 5.4, 2.0], size=30).move_to(DOWN * 0.1)
        with self.say("why") as t:
            self.clear()
            self.set_chapter(7, "Why defects matter")
            self.play(FadeIn(wt[0]), Create(wt[1]), run_time=0.6)
            for k, f in enumerate((0.05, 0.22, 0.38, 0.6)):
                self.at(t, f)
                self.play(FadeIn(wt[2 + k], shift=RIGHT * 0.2), run_time=0.5)

        # ---- check yourself ------------------------------------------------------------------------------------------------------
        qc = self.check_card("Iron at 1000 °C can hold about 100× more carbon than iron at room temperature.\nUsing today's lecture, explain why.").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(8, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = self.table(["iron at", "structure", "largest hole", "carbon"], [["1000 °C", "FCC (γ)", "0.414 R", "fits (up to 2.14 wt%)"],
                                                                         ["20 °C", "BCC (α)", "0.291 R", "barely (≤ 0.022 wt%)"]], [2.2, 2.4, 2.6, 4.6], size=30).move_to(DOWN * 0.7)
        base_t = T("→ the basis of the heat treatment of steel", 28, GOLD, BOLD).next_to(ans, DOWN, buff=0.4)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), Create(ans[1]), run_time=0.5)
            self.play(FadeIn(ans[2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.45)
            self.play(FadeIn(ans[3], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(base_t), run_time=0.6)

        # ---- summary --------------------------------------------------------------------------------------------------------------
        st = self.table(["dimension", "defect", "key idea"],
                        [["0D", "vacancy, self-interstitial", "Nv = N exp(−Qv / kT)"], ["0D", "solute atoms", "substitutional / interstitial; Hume-Rothery"],
                         ["1D", "edge & screw dislocations", "Burgers vector b; glide → plasticity"], ["2D", "grain boundaries", "ASTM: N = 2ⁿ⁻¹"],
                         ["3D", "pores, cracks, inclusions", "stress concentrators"]], [2.2, 4.6, 6.0], size=26).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(9, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.15, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 3{L}", "#5DADE2", 22) for L in "ABC"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

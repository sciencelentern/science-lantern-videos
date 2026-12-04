"""Metallurgy & Materials Science, Lecture 06: Strengthening Mechanisms (16:9, narrated).

    cd manim/lectures
    manim L06_strengthening.py L06Strengthening
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-06_strengthening-mechanisms_EN_16x9.mp4 \
        --clips media/videos/L06_strengthening/1080p30/L06Strengthening.mp4 --srt media/videos/L06_strengthening/1080p30/L06Strengthening.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Numbers (checked with Python):
  Schmid, BCC crystal, tension along [010], slip (110)[-111]: phi = 45.0 deg, lambda = 54.7 deg, m = 0.408
      sigma = 52 MPa -> tau_R = 21.2 MPa;  tau_crss = 30 MPa -> sigma_y = 73.5 MPa   (Callister Example 7.1)
  Hall-Petch, illustrative low-carbon steel sigma0 = 70 MPa, ky = 0.74 MPa m^1/2:
      d = 100 um -> 144 MPa;  50 um -> 175 MPa;  10 um -> 304 MPa;  2 um -> 593 MPa
  Cold work, Cu rod 15.2 -> 12.2 mm: %CW = (15.2^2 - 12.2^2)/15.2^2 = 35.6 %      (Callister Example 7.2)
  Recrystallization temperatures (Callister Table 7.2): Pb -4 C (Tm 327), Cu 120 (1085), Fe 450 (1538), W 1200 (3410)
  Pb at 20 C: 293/600 K = 0.49 Tm
"""
from met_kit import *
from materials_draw import micrograph, dislocation_symbol, solid_solution

HOT = "#F5B041"
FE = "#9AA5B1"
STEEL = "#AEB6BF"

N = {
    "intro": "Take a piece of soft copper wire and bend it. Easy. Now try to bend it back at the same spot: it's "
             "noticeably harder. The metal got stronger, just by being deformed. Today we learn why, and all the other "
             "tricks engineers use to make metals stronger. Welcome to lecture six: strengthening mechanisms.",
    "roadmap": "Last lecture we measured strength. Now we learn to control it.",
    "objectives": "By the end, you'll be able to: explain why dislocations control strength; use Schmid's law to find "
                  "the resolved shear stress; apply the Hall-Petch equation for grain size; explain solid-solution "
                  "strengthening and strain hardening; and describe recovery, recrystallization and grain growth.",
    "theory": "First, a puzzle. If you calculate the stress needed to slide one perfect plane of atoms over another, all "
              "bonds at once, you get roughly the shear modulus divided by ten. For copper, that's thousands of "
              "megapascals. But a pure copper crystal starts to slip at around one megapascal. Thousands of times weaker.",
    "glide": "The answer is dislocations. A dislocation lets the crystal slip one row of bonds at a time, like moving a "
             "rug by pushing a ruck along it. That's why metals are ductile, and it gives us the golden rule of this "
             "lecture.",
    "rule": "To make a metal stronger, make dislocations harder to move. Every strengthening mechanism is a different "
            "kind of obstacle.",
    "slip": "Dislocations don't move on just any plane. They prefer a slip system: the most densely packed plane, and "
            "the most densely packed direction in it. In FCC metals, that's the one one one planes and the one one zero "
            "directions: four planes times three directions, twelve slip systems. Plenty of choice, which is why FCC "
            "metals like copper and aluminium are so ductile. HCP metals, like zinc, have only three at room "
            "temperature, and are much less ductile.",
    "schmid": "Now, even in a simple tension test, what moves a dislocation is the shear stress on its slip plane, in "
              "its slip direction. Phi is the angle between the force axis and the normal to the slip plane. Lambda is "
              "the angle between the force axis and the slip direction.",
    "schmid2": "The resolved shear stress is sigma times cos phi times cos lambda. That's Schmid's law. Slip starts when "
               "it reaches a material constant: the critical resolved shear stress. The best possible orientation, "
               "with both angles at forty-five degrees, gives a Schmid factor of one half.",
    "ex1": "Example. A BCC iron crystal is pulled along the zero one zero direction with fifty-two megapascals. Slip "
           "system: plane one one zero, direction minus one one one. The angles are forty-five and fifty-four point "
           "seven degrees. So tau R is fifty-two times cos forty-five times cos fifty-four point seven: about twenty-one "
           "megapascals. If the critical value is thirty, the crystal yields at thirty divided by zero point four zero "
           "eight: seventy-three and a half megapascals.",
    "grain": "Mechanism one: grain size. Each grain has a different orientation, so a dislocation reaching a grain "
             "boundary can't simply continue. The slip planes don't line up. Dislocations pile up against the boundary, "
             "and the stress must rise before slip passes into the next grain.",
    "hp": "Smaller grains mean more boundaries, and shorter paths. This gives the Hall-Petch equation: the yield "
          "strength equals sigma zero plus k y over the square root of the grain diameter. Plot yield strength against "
          "one over root d, and you get a straight line.",
    "hp2": "With typical values for a low-carbon steel, a grain size of one hundred micrometres gives about one hundred "
           "and forty-four megapascals. Refine it to ten micrometres: about three hundred. Two micrometres: almost six "
           "hundred. And unlike most strengthening, grain refinement also improves toughness.",
    "ss": "Mechanism two: solid-solution strengthening. Add solute atoms. A larger atom pushes its neighbours apart; a "
          "smaller one pulls them in. Either way it creates a strain field. A dislocation has its own strain field, and "
          "it can lower its energy by sitting near solutes. To move away, it needs extra stress. The dislocation is "
          "pinned.",
    "ss2": "Adding nickel to copper shows it clearly: as the nickel content rises, the yield and tensile strengths go up, "
           "and the ductility goes down. Pure metals are almost always softer than their alloys.",
    "sh": "Mechanism three: strain hardening, also called work hardening or cold working. Plastic deformation doesn't "
          "just move dislocations, it multiplies them. An annealed metal has around ten to the five, ten to the six "
          "dislocations per square millimetre. Heavily cold worked: up to ten to the ten.",
    "sh2": "With so many dislocations, they get tangled and block one another. That's exactly what happened to the "
           "copper wire. We measure the amount of deformation as the percent cold work: the change in cross-section "
           "area, divided by the original area.",
    "ex2": "Example. A copper rod is cold drawn from fifteen point two to twelve point two millimetres in diameter. The "
           "areas scale with diameter squared, so the percent cold work is fifteen point two squared minus twelve point "
           "two squared, over fifteen point two squared: thirty-five point six percent.",
    "sh3": "The price: as cold work increases, yield and tensile strength go up, but ductility drops sharply. Cold work "
           "too much, and the metal cracks.",
    "anneal": "Can we undo it? Yes, by heating: annealing. In recovery, dislocations rearrange and some stored energy is "
              "released. In recrystallization, brand-new, strain-free grains nucleate and grow, and the metal becomes "
              "soft and ductile again. Keep heating, and grain growth sets in: the big grains eat the small ones.",
    "recr": "The recrystallization temperature is typically between one third and one half of the melting point, in "
            "kelvin. Lead: about minus four degrees Celsius. Copper: one hundred and twenty. Iron: four hundred and "
            "fifty. Tungsten: twelve hundred. Deforming above it is hot working: the metal recrystallizes as you work "
            "it, so it doesn't harden.",
    "check_q": "Check yourself. You bend a strip of pure lead back and forth at room temperature, many times. It never "
               "gets harder. Why not? Pause and think.",
    "check_a": "Because for lead, room temperature is already hot. Its recrystallization temperature is about minus four "
               "degrees Celsius, and room temperature is about half its melting point in kelvin. So every bend is hot "
               "working: new grains form as fast as you deform it, and no work hardening builds up.",
    "summary": "Let's summarise. Strength is controlled by dislocation motion. Schmid's law gives the resolved shear stress. "
               "Three obstacles: grain boundaries, with Hall-Petch; solute atoms; and other dislocations, from cold "
               "work. Annealing reverses cold work by recovery, recrystallization and grain growth. A fourth mechanism, "
               "precipitation hardening, comes with heat treatment, in lecture nine.",
    "next": "Next, two step-by-step workshops: Schmid's law, then Hall-Petch and cold work. After that, lecture seven: "
            "phase diagrams. This is The Science Lantern.",
}
CAPS = {
    "theory": "Perfect crystal: τ ≈ G/10 ≈ 4600 MPa (Cu). Real Cu single crystal: slip at τ ≈ 1 MPa.",
    "slip": "FCC: (111)-type planes, [110]-type directions: 4 × 3 = 12 slip systems.  BCC: 12.  HCP (Zn): basal, 3.",
    "schmid2": "Schmid's law: τR = σ cos φ cos λ.  Slip when τR = τcrss.  Max Schmid factor = 0.5.",
    "ex1": "τR = 52 × cos 45° × cos 54.7° ≈ 21.2 MPa.  σy = 30 / 0.408 ≈ 73.5 MPa (Callister Ex. 7.1).",
    "hp": "Hall-Petch: σy = σ0 + ky d^(−1/2).",
    "hp2": "σ0 = 70 MPa, ky = 0.74 MPa·m^½ (illustrative low-carbon steel): d = 100 µm → 144 MPa, 10 µm → 304 MPa.",
    "sh": "Dislocation density: annealed ~10⁵–10⁶ mm⁻²; heavily cold worked up to 10⁹–10¹⁰ mm⁻².",
    "sh2": "%CW = (A0 − Ad) / A0 × 100.",
    "ex2": "%CW = (15.2² − 12.2²) / 15.2² × 100 = 35.6 %  (Callister Ex. 7.2).",
    "recr": "T_recryst ≈ 0.3–0.5 Tm (K). Pb −4 °C, Cu 120 °C, Fe 450 °C, W 1200 °C (Callister Table 7.2).",
    "check_a": "Pb: T_recryst ≈ −4 °C; 20 °C = 293 K ≈ 0.49 Tm → hot working, no strain hardening.",
}


class L06Strengthening(MetLecture):
    NUM, TITLE, SUBTITLE = 6, "Strengthening Mechanisms", "how to make metals stronger"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 7",
               "D. Hull & D.J. Bacon, Introduction to Dislocations, 5th ed., Butterworth-Heinemann (2011)",
               "N.J. Petch, J. Iron Steel Inst. 174 (1953) 25; E.O. Hall, Proc. Phys. Soc. B 64 (1951) 747",
               "Hall-Petch constants: illustrative values typical of low-carbon steel"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    @staticmethod
    def pn_positions(xs, ys, xc, b, w):
        out = []
        for y in ys:
            for x in xs:
                s = b * (0.5 - np.arctan((x - xc) / w) / PI)
                out.append(np.array([x + (s / 2 if y > 0 else -s / 2), y, 0]))
        return out

    def construct(self):
        self.setup_lecture()

        # ---- intro: bending a wire ------------------------------------------------------------------------------------
        def wire(bend):
            pts = []
            for k in range(60):
                s = k / 59
                ang = bend * max(0.0, s - 0.5) * 2
                x = -1.8 + 3.6 * min(s, 0.5)
                if s > 0.5:
                    L = 1.8 * (s - 0.5) / 0.5
                    x = 0 + L * np.cos(ang)
                    y = L * np.sin(ang)
                else:
                    y = 0
                pts.append([x, y, 0])
            return VMobject(stroke_color="#D68A5A", stroke_width=12).set_points_smoothly([np.array(p) for p in pts])
        bt = ValueTracker(0.0)
        w = always_redraw(lambda: wire(bt.get_value()).move_to(LEFT * 3.0 + DOWN * 0.2))
        lab = VGroup(T("1st bend: easy", 30, GREEN_M, HEAVY), T("bend back: harder!", 30, HOT, HEAVY),
                     T("deforming made it stronger", 28, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.3 + DOWN * 0.1)
        tc = self.title_card()
        with self.say("intro") as t:
            self.add(w)
            self.play(bt.animate.set_value(1.3), run_time=1.0)
            self.play(FadeIn(lab[0]), run_time=0.5)
            self.at(t, 0.2)
            self.play(bt.animate.set_value(0.9), run_time=1.6, rate_func=there_and_back_with_pause)
            self.play(FadeIn(lab[1]), run_time=0.5)
            self.at(t, 0.4)
            self.play(FadeIn(lab[2]), run_time=0.5)
            self.at(t, 0.68)
            self.remove(w)
            self.play(FadeOut(lab), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][5], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["explain why dislocations control strength",
                              "use Schmid's law: the resolved shear stress",
                              "apply the Hall-Petch equation for grain size",
                              "explain solid-solution strengthening and strain hardening",
                              "describe recovery, recrystallization and grain growth"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. why dislocations ---------------------------------------------------------------------------------------
        def block(c, shifted):
            g = VGroup()
            for j in range(4):
                for i in range(7):
                    dx = 0.5 if (shifted and j >= 2) else 0
                    g.add(Circle(0.18, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.5)
                          .move_to(c + np.array([(i - 3) * 0.5 + dx, (j - 1.5) * 0.5, 0])))
            return g
        pc = block(LEFT * 3.5 + UP * 0.3, False)
        pc_t = T("perfect crystal: all bonds at once", 26, WHITE, BOLD).next_to(pc, UP, buff=0.4)
        bars = VGroup(
            VGroup(T("theory  ≈ G/10", 28, RED_M, HEAVY), T("≈ 4600 MPa", 34, RED_M, HEAVY)).arrange(DOWN, buff=0.15),
            VGroup(T("real Cu crystal", 28, GREEN_M, HEAVY), T("≈ 1 MPa", 34, GREEN_M, HEAVY)).arrange(DOWN, buff=0.15),
        ).arrange(DOWN, buff=0.7).move_to(RIGHT * 3.2 + UP * 0.4)
        x1000 = T("thousands of times weaker!", 30, GOLD, HEAVY).next_to(bars, DOWN, buff=0.5)
        with self.say("theory") as t:
            self.clear()
            self.set_chapter(1, "Why dislocations matter")
            self.play(FadeIn(pc), FadeIn(pc_t), run_time=0.7)
            self.at(t, 0.2)
            self.play(Transform(pc, block(LEFT * 3.5 + UP * 0.3, True)), run_time=1.2)
            self.play(FadeIn(bars[0], shift=LEFT * 0.2), run_time=0.6)
            self.at(t, 0.62)
            self.play(FadeIn(bars[1], shift=LEFT * 0.2), run_time=0.6)
            self.at(t, 0.85)
            self.play(FadeIn(x1000, scale=0.9), run_time=0.6)

        xs = (np.arange(19) - 9) * 0.5
        ys = (np.arange(8) - 3.5) * 0.5
        core = ValueTracker(-9.0)
        atoms = VGroup(*[Circle(0.15, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=1, stroke_opacity=0.5) for _ in range(len(xs) * len(ys))])
        base = DOWN * 0.2

        def upd(g):
            P = self.pn_positions(xs, ys, core.get_value(), 0.5, 0.45)
            for m, p in zip(g, P):
                m.move_to(p + base)
        upd(atoms)
        atoms.add_updater(upd)
        gsym = dislocation_symbol(GOLD, 0.35)
        gsym.add_updater(lambda m: m.move_to(base + np.array([np.clip(core.get_value(), -5.2, 5.2), -0.12, 0])).set_opacity(1 if abs(core.get_value()) < 5.0 else 0))
        rug = T("one row of bonds at a time", 28, GOLD, HEAVY).move_to(UP * 2.45)
        with self.say("glide") as t:
            self.clear()
            self.add(atoms, gsym)
            self.play(FadeIn(atoms), FadeIn(rug), run_time=0.8)
            self.play(core.animate.set_value(12.0), run_time=rt(t.duration - 2.0, 3.0), rate_func=linear)
        atoms.clear_updaters()
        gsym.clear_updaters()

        gr = VGroup(T("THE GOLDEN RULE", 30, GOLD, HEAVY),
                    T("stronger metal  =  dislocations harder to move", 40, WHITE, HEAVY)).arrange(DOWN, buff=0.4).move_to(UP * 1.3)
        obst = VGroup(*[VGroup(T(a, 26, c, HEAVY), T(b, 22, GREY_A, BOLD)).arrange(DOWN, buff=0.12)
                        for a, b, c in (("grain boundaries", "Hall-Petch", "#5DADE2"), ("solute atoms", "solid solution", "#E59866"),
                                        ("other dislocations", "cold work", HOT), ("precipitates", "lecture 9", GREEN_M))]).arrange(RIGHT, buff=0.7).move_to(DOWN * 1.0)
        with self.say("rule") as t:
            self.clear()
            self.play(FadeIn(gr[0]), Write(gr[1]), run_time=1.2)
            self.at(t, 0.45)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in obst], lag_ratio=0.25), run_time=1.6)

        # ---- 2. slip systems & Schmid's law --------------------------------------------------------------------------
        sl = self.table(["structure", "slip plane", "direction", "systems", "ductility"],
                        [["FCC (Cu, Al, Ni)", "{111}", "<110>", "4 × 3 = 12", "high"],
                         ["BCC (α-Fe, W)", "{110}", "<111>", "12", "good"],
                         ["HCP (Zn, Mg)", "basal (0001)", "<11-20>", "3", "low"]], [3.6, 2.6, 2.0, 2.4, 1.8], size=28).move_to(DOWN * 0.1)
        sl_h = T("slip system = densest plane + densest direction", 30, GOLD, HEAVY).move_to(UP * 2.3)
        with self.say("slip") as t:
            self.clear()
            self.set_chapter(2, "Slip systems and Schmid's law")
            self.play(FadeIn(sl_h), run_time=0.7)
            self.at(t, 0.25)
            self.play(FadeIn(sl[0]), Create(sl[1]), run_time=0.5)
            self.play(FadeIn(sl[2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(sl[3], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.78)
            self.play(FadeIn(sl[4], shift=RIGHT * 0.2), run_time=0.6)

        cx = LEFT * 3.6 + DOWN * 0.3
        rod = Rectangle(width=1.8, height=4.0, fill_color=STEEL, fill_opacity=0.35, stroke_color=WHITE, stroke_width=2).move_to(cx)
        plane = Line(cx + LEFT * 0.9 + DOWN * 0.9, cx + RIGHT * 0.9 + UP * 0.9, stroke_color=GOLD, stroke_width=6)
        fa = Arrow(cx + UP * 2.0, cx + UP * 2.9, buff=0, color=WHITE, stroke_width=7)
        fb = Arrow(cx + DOWN * 2.0, cx + DOWN * 2.9, buff=0, color=WHITE, stroke_width=7)
        fl = MathTex("F", font_size=44).next_to(fa, RIGHT, buff=0.15)
        axis_l = DashedLine(cx + DOWN * 1.8, cx + UP * 1.8, stroke_color=GREY_B, stroke_width=2)
        nrm = Arrow(cx, cx + 1.6 * np.array([-np.sin(PI / 4), np.cos(PI / 4), 0]), buff=0, color="#5DADE2", stroke_width=6)
        lam_d = Arrow(cx, cx + 1.6 * np.array([np.sin(0.955), np.cos(0.955), 0]), buff=0, color=GREEN_M, stroke_width=6)
        a_phi = Arc(radius=0.6, start_angle=PI / 2, angle=PI / 4, arc_center=cx, color="#5DADE2", stroke_width=4)
        a_lam = Arc(radius=0.8, start_angle=PI / 2 - 0.955, angle=0.955, arc_center=cx, color=GREEN_M, stroke_width=4)
        phi_l = MathTex(r"\phi", font_size=40, color="#5DADE2").move_to(cx + 0.85 * np.array([-np.sin(PI / 8), np.cos(PI / 8), 0]))
        lam_l = MathTex(r"\lambda", font_size=40, color=GREEN_M).move_to(cx + 1.05 * np.array([np.sin(0.48), np.cos(0.48), 0]))
        leg = VGroup(T("slip plane", 24, GOLD, BOLD), T("φ: force ↔ plane normal", 24, "#5DADE2", BOLD),
                     T("λ: force ↔ slip direction", 24, GREEN_M, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 2.8 + UP * 1.6)
        with self.say("schmid") as t:
            self.clear()
            self.play(FadeIn(rod), Create(axis_l), GrowArrow(fa), GrowArrow(fb), FadeIn(fl), run_time=0.8)
            self.play(Create(plane), FadeIn(leg[0]), run_time=0.6)
            self.at(t, 0.45)
            self.play(GrowArrow(nrm), Create(a_phi), FadeIn(phi_l), FadeIn(leg[1]), run_time=0.8)
            self.at(t, 0.72)
            self.play(GrowArrow(lam_d), Create(a_lam), FadeIn(lam_l), FadeIn(leg[2]), run_time=0.8)
        sm = MathTex(r"\tau_R", r"=", r"\sigma\,\cos\phi\,\cos\lambda", font_size=64).move_to(RIGHT * 2.8 + DOWN * 0.2)
        sm[0].set_color(GOLD)
        sm2 = VGroup(T("slip starts when  τR = τcrss", 28, WHITE, BOLD),
                     T("best case: φ = λ = 45° → cos φ cos λ = 0.5", 24, GREY_A, BOLD)).arrange(DOWN, buff=0.25).next_to(sm, DOWN, buff=0.4)
        with self.say("schmid2") as t:
            self.play(Write(sm), run_time=1.2)
            self.at(t, 0.35)
            self.play(FadeIn(sm2[0]), run_time=0.6)
            self.at(t, 0.68)
            self.play(FadeIn(sm2[1]), run_time=0.6)

        hd1 = VGroup(chip("EXAMPLE", GOLD, 22), T("BCC Fe crystal, σ = 52 MPa along [010], slip (110)[-111]", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.25).move_to(UP * 2.4)
        fitw(hd1, 12.5)
        l1 = VGroup(*[MathTex(s, font_size=46) for s in (r"\phi = 45^\circ, \quad \lambda = 54.7^\circ",
                                                         r"\tau_R = 52 \times \cos 45^\circ \times \cos 54.7^\circ = 52 \times 0.408",
                                                         r"\tau_R \approx 21.2\ \text{MPa}",
                                                         r"\tau_{crss} = 30\ \text{MPa} \ \Rightarrow\ \sigma_y = \frac{30}{0.408} \approx 73.5\ \text{MPa}")]).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to(DOWN * 0.25)
        l1[2].set_color(GOLD)
        l1[3].set_color(GOLD)
        with self.say("ex1") as t:
            self.clear()
            self.play(FadeIn(hd1), run_time=0.6)
            for k, f in zip(range(4), (0.25, 0.4, 0.58, 0.75)):
                self.at(t, f)
                self.play(Write(l1[k]), run_time=1.0)

        # ---- 3. grain size -------------------------------------------------------------------------------------------------
        gb_x = 0.6
        gA = Rectangle(width=5.0, height=3.6, fill_color="#2E4053", fill_opacity=1, stroke_width=0).move_to(LEFT * 1.9 + DOWN * 0.2)
        gB = Rectangle(width=3.6, height=3.6, fill_color="#34495E", fill_opacity=1, stroke_width=0).move_to(RIGHT * 2.4 + DOWN * 0.2)
        slA = VGroup(*[Line([-4.4, y, 0], [gb_x, y, 0], stroke_color=GREY_C, stroke_width=1.5) for y in np.arange(-1.8, 1.4, 0.4)])
        slB = VGroup(*[Line([gb_x, y, 0], [4.2, y + 1.9, 0], stroke_color=GREY_C, stroke_width=1.5) for y in np.arange(-3.8, 1.4, 0.4)])
        clipB = slB.copy()
        for ln in clipB:
            s, e = ln.get_start(), ln.get_end()
            ts = []
            for tt in np.linspace(0, 1, 200):
                p = s + (e - s) * tt
                if -2.0 <= p[1] <= 1.6:
                    ts.append(p)
            if len(ts) >= 2:
                ln.put_start_and_end_on(ts[0], ts[-1])
            else:
                ln.set_opacity(0)
        gbl = Line([gb_x, -2.0, 0], [gb_x, 1.6, 0], stroke_color=GOLD, stroke_width=6)
        gbt = T("grain boundary", 24, GOLD, BOLD).next_to(gbl, UP, buff=0.15)
        ga_t = T("grain A", 24, GREY_A, BOLD).move_to(LEFT * 3.8 + UP * 1.3)
        gb_t = T("grain B", 24, GREY_A, BOLD).move_to(RIGHT * 3.4 + UP * 1.3)
        ys_ = -0.2
        syms = VGroup(*[dislocation_symbol(HOT, 0.3).move_to([-4.0, ys_ + 0.1, 0]) for _ in range(4)])
        targets = [gb_x - 0.3 - k * (0.32 + 0.12 * k) for k in range(4)]
        pile = T("pile-up", 26, HOT, HEAVY).move_to([-1.0, ys_ - 0.75, 0])
        with self.say("grain") as t:
            self.clear()
            self.set_chapter(3, "Mechanism 1: grain size")
            self.play(FadeIn(gA), FadeIn(gB), FadeIn(ga_t), FadeIn(gb_t), run_time=0.6)
            self.play(Create(slA), Create(clipB), run_time=0.8)
            self.play(Create(gbl), FadeIn(gbt), run_time=0.6)
            self.at(t, 0.45)
            for k in range(4):
                self.add(syms[k])
                self.play(syms[k].animate.move_to([targets[k], ys_ + 0.1, 0]), run_time=0.7, rate_func=rush_into)
            self.play(FadeIn(pile), run_time=0.5)

        hp = MathTex(r"\sigma_y", r"=", r"\sigma_0", r"+", r"k_y\, d^{-1/2}", font_size=80).move_to(UP * 1.2)
        hp[0].set_color(GOLD)
        hpn = VGroup(T("d = average grain diameter", 26, WHITE, BOLD), T("σ0, ky: material constants", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.22).next_to(hp, DOWN, buff=0.5)
        hpt = T("Hall-Petch equation", 30, GOLD, HEAVY).next_to(hp, UP, buff=0.5)
        with self.say("hp") as t:
            self.clear()
            self.play(FadeIn(hpt), run_time=0.5)
            self.at(t, 0.25)
            self.play(Write(hp), run_time=1.4)
            self.play(FadeIn(hpn), run_time=0.6)

        axh = Axes(x_range=[0, 800, 200], y_range=[0, 700, 200], x_length=6.2, y_length=4.2, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_numbers": True, "font_size": 22}).move_to(LEFT * 2.6 + DOWN * 0.15)
        xl = T("d^(-1/2)  (m^(-1/2))", 22, GREY_A, BOLD).next_to(axh.x_axis, DOWN, buff=0.45)
        yl = T("σy (MPa)", 22, GREY_A, BOLD).next_to(axh.y_axis, UP, buff=0.15)
        lin = axh.plot(lambda x: 70 + 0.74 * x, x_range=[0, 760], color=GOLD, stroke_width=5)
        pts = VGroup()
        for dmu in (100, 10, 2):
            x = 1 / np.sqrt(dmu * 1e-6)
            pts.add(Dot(axh.c2p(x, 70 + 0.74 * x), color=WHITE, radius=0.09))
        tb = self.table(["grain size d", "σy"], [["100 µm", "144 MPa"], ["50 µm", "175 MPa"], ["10 µm", "304 MPa"], ["2 µm", "593 MPa"]], [2.6, 2.2], size=28).move_to(RIGHT * 3.7 + UP * 0.5)
        tbn = T("σ0 = 70 MPa,  ky = 0.74 MPa·m^½\n(illustrative low-carbon steel)", 20, GREY_A, BOLD).next_to(tb, DOWN, buff=0.35)
        tgh = T("+ smaller grains: tougher too", 24, GREEN_M, HEAVY).next_to(tbn, DOWN, buff=0.3)
        with self.say("hp2") as t:
            self.clear()
            self.play(Create(axh), FadeIn(xl), FadeIn(yl), run_time=0.8)
            self.play(Create(lin), run_time=1.0)
            self.play(FadeIn(tb[0]), Create(tb[1]), FadeIn(tbn), run_time=0.6)
            for k, f in zip(range(3), (0.12, 0.35, 0.55)):
                self.at(t, f)
                row = tb[2 + [0, 2, 3][k]]
                self.play(FadeIn(pts[k], scale=1.5), FadeIn(row, shift=RIGHT * 0.2), run_time=0.6)
            self.play(FadeIn(tb[3]), run_time=0.4)
            self.at(t, 0.8)
            self.play(FadeIn(tgh), run_time=0.6)

        # ---- 4. solid solution ----------------------------------------------------------------------------------------------
        sub = solid_solution("substitutional", a=0.55, cols=9, rows=7, center=LEFT * 3.3 + DOWN * 0.3)
        sst = VGroup(T("big solute: pushes neighbours out", 24, "#E59866", BOLD), T("small solute: pulls them in", 24, "#5DADE2", BOLD),
                     T("→ strain field", 26, WHITE, HEAVY), T("dislocation sits near solutes\n→ pinned, needs more stress", 26, GOLD, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to(RIGHT * 3.0 + UP * 0.1)
        ds = dislocation_symbol(GOLD, 0.4).move_to(LEFT * 3.3 + DOWN * 0.3 + RIGHT * 0.27 + UP * 0.05)
        with self.say("ss") as t:
            self.clear()
            self.set_chapter(4, "Mechanism 2: solid solution")
            self.play(FadeIn(sub), run_time=0.8)
            self.play(FadeIn(sst[0]), run_time=0.5)
            self.at(t, 0.15)
            self.play(FadeIn(sst[1]), run_time=0.5)
            self.at(t, 0.3)
            self.play(FadeIn(sst[2]), run_time=0.5)
            self.at(t, 0.55)
            self.play(FadeIn(ds, scale=0.5), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(sst[3]), Indicate(ds, color=GOLD), run_time=0.8)

        axs = Axes(x_range=[0, 60, 10], y_range=[0, 1.1, 0.5], x_length=6.0, y_length=3.8, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 1.6 + DOWN * 0.3)
        xls = T("wt% Ni added to Cu", 24, GREY_A, BOLD).next_to(axs.x_axis, DOWN, buff=0.25)
        sch = T("schematic, after Callister Fig. 7.16", 20, GREY_B).next_to(xls, DOWN, buff=0.1)
        ts_c = axs.plot(lambda x: 0.48 + 0.42 * (1 - np.exp(-x / 22)), x_range=[0, 60], color=GOLD, stroke_width=5)
        ys_c = axs.plot(lambda x: 0.15 + 0.3 * (1 - np.exp(-x / 20)), x_range=[0, 60], color=GREEN_M, stroke_width=5)
        el_c = axs.plot(lambda x: 0.95 - 0.35 * (1 - np.exp(-x / 18)), x_range=[0, 60], color="#5DADE2", stroke_width=5, stroke_opacity=0.8)
        el_c.set_stroke(opacity=0.8)
        cl = VGroup(T("tensile strength ↑", 24, GOLD, HEAVY), T("yield strength ↑", 24, GREEN_M, HEAVY),
                    T("ductility ↓", 24, "#5DADE2", HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 4.6 + UP * 0.3)
        with self.say("ss2") as t:
            self.clear()
            self.play(Create(axs), FadeIn(xls), FadeIn(sch), run_time=0.8)
            self.at(t, 0.25)
            self.play(Create(ts_c), Create(ys_c), FadeIn(cl[:2]), run_time=1.2)
            self.at(t, 0.55)
            self.play(Create(el_c), FadeIn(cl[2]), run_time=1.0)

        # ---- 5. strain hardening ----------------------------------------------------------------------------------------------
        box = Rectangle(width=5.4, height=3.8, stroke_color=GREY_B, stroke_width=2).move_to(LEFT * 3.1 + DOWN * 0.3)
        rng = np.random.default_rng(6)
        few = VGroup(*[dislocation_symbol(HOT, 0.28).rotate(rng.choice([0, PI / 2, PI, -PI / 2])).move_to(box.get_center() + [rng.uniform(-2.4, 2.4), rng.uniform(-1.6, 1.6), 0]) for _ in range(5)])
        many = VGroup(*[dislocation_symbol(HOT, 0.22).rotate(rng.choice([0, PI / 2, PI, -PI / 2])).move_to(box.get_center() + [rng.uniform(-2.5, 2.5), rng.uniform(-1.7, 1.7), 0]) for _ in range(70)])
        bl = VGroup(T("annealed: 10⁵–10⁶ mm⁻²", 26, WHITE, BOLD), T("heavily cold worked: up to 10⁹–10¹⁰ mm⁻²", 26, HOT, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.4 + UP * 0.6)
        fitw(bl, 6.0)
        with self.say("sh") as t:
            self.clear()
            self.set_chapter(5, "Mechanism 3: strain hardening")
            self.play(Create(box), FadeIn(few), run_time=0.8)
            self.at(t, 0.5)
            self.play(FadeIn(bl[0]), run_time=0.5)
            self.at(t, 0.68)
            self.play(LaggedStart(*[FadeIn(m, scale=0.3) for m in many], lag_ratio=0.03), FadeIn(bl[1]), run_time=2.0)
        cw = MathTex(r"\%CW", r"=", r"\frac{A_0 - A_d}{A_0}", r"\times 100", font_size=64).move_to(RIGHT * 3.3 + DOWN * 1.2)
        cw[0].set_color(GOLD)
        tang = T("tangled → block each other", 26, GOLD, HEAVY).next_to(bl, DOWN, buff=0.35).align_to(bl, LEFT)
        with self.say("sh2") as t:
            self.play(FadeIn(tang), run_time=0.6)
            self.at(t, 0.45)
            self.play(Write(cw), run_time=1.2)

        hd2 = VGroup(chip("EXAMPLE", GOLD, 22), T("Cu rod cold drawn from d = 15.2 mm to 12.2 mm: %CW?", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.25).move_to(UP * 2.4)
        fitw(hd2, 12.5)
        c0 = Circle(15.2 / 10, stroke_color=WHITE, stroke_width=3, fill_color=STEEL, fill_opacity=0.25).move_to(LEFT * 4.3 + DOWN * 0.4)
        c1 = Circle(12.2 / 10, stroke_color=GOLD, stroke_width=3, fill_color="#D68A5A", fill_opacity=0.6).move_to(c0)
        cl0 = T("15.2 mm", 22, WHITE, BOLD).next_to(c0, DOWN, buff=0.15)
        cl1 = T("12.2 mm", 22, GOLD, BOLD).move_to(c0)
        l2 = VGroup(*[MathTex(s, font_size=46) for s in (r"A \propto d^2",
                                                         r"\%CW = \frac{15.2^2 - 12.2^2}{15.2^2} \times 100",
                                                         r"= \frac{231.0 - 148.8}{231.0} \times 100",
                                                         r"\%CW \approx 35.6\,\%")]).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to(RIGHT * 1.4 + DOWN * 0.4)
        l2[3].set_color(GOLD)
        with self.say("ex2") as t:
            self.clear()
            self.play(FadeIn(hd2), FadeIn(c0), FadeIn(cl0), run_time=0.7)
            self.play(FadeIn(c1), FadeIn(cl1), run_time=0.6)
            self.at(t, 0.3)
            self.play(Write(l2[0]), run_time=0.7)
            self.at(t, 0.45)
            self.play(Write(l2[1]), run_time=1.0)
            self.play(Write(l2[2]), run_time=1.0)
            self.at(t, 0.82)
            self.play(Write(l2[3]), Circumscribe(l2[3], color=GOLD), run_time=1.0)

        axc = Axes(x_range=[0, 70, 10], y_range=[0, 1.1, 0.5], x_length=6.0, y_length=3.8, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 1.6 + DOWN * 0.3)
        xlc = T("percent cold work", 24, GREY_A, BOLD).next_to(axc.x_axis, DOWN, buff=0.25)
        sch2 = T("schematic", 20, GREY_B).next_to(xlc, DOWN, buff=0.1)
        sy_c = axc.plot(lambda x: 0.2 + 0.7 * (1 - np.exp(-x / 18)), x_range=[0, 70], color=GOLD, stroke_width=5)
        du_c = axc.plot(lambda x: 0.1 + 0.85 * np.exp(-x / 12), x_range=[0, 70], color="#5DADE2", stroke_width=5)
        cl2 = VGroup(T("strength ↑", 26, GOLD, HEAVY), T("ductility ↓↓", 26, "#5DADE2", HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 4.6 + UP * 0.3)
        with self.say("sh3") as t:
            self.clear()
            self.play(Create(axc), FadeIn(xlc), FadeIn(sch2), run_time=0.7)
            self.play(Create(sy_c), FadeIn(cl2[0]), run_time=1.0)
            self.at(t, 0.4)
            self.play(Create(du_c), FadeIn(cl2[1]), run_time=1.0)

        # ---- 6. annealing --------------------------------------------------------------------------------------------------
        def panel(mg, c, title, color):
            fr = mg.move_to(c)
            return VGroup(fr, T(title, 24, color, HEAVY).next_to(fr, UP, buff=0.2))
        cwk = micrograph(width=2.1, height=5.0, n=14, seed=3).stretch(1.6, 0).stretch(0.6, 1)
        rex = micrograph(width=3.4, height=3.0, n=40, seed=4)
        grw = micrograph(width=3.4, height=3.0, n=10, seed=5)
        p1 = panel(cwk, LEFT * 4.4 + DOWN * 0.3, "cold worked", HOT)
        p2 = panel(rex, DOWN * 0.3, "recrystallized", GREEN_M)
        p3 = panel(grw, RIGHT * 4.4 + DOWN * 0.3, "grain growth", "#5DADE2")
        ar1 = Arrow(LEFT * 2.6 + DOWN * 0.3, LEFT * 1.85 + DOWN * 0.3, buff=0, color=WHITE, stroke_width=5)
        ar2 = Arrow(RIGHT * 1.85 + DOWN * 0.3, RIGHT * 2.6 + DOWN * 0.3, buff=0, color=WHITE, stroke_width=5)
        heat = T("heat →", 24, RED_M, HEAVY).move_to(UP * 2.5)
        rec_t = T("recovery:\ndislocations rearrange", 22, GREY_A, BOLD).next_to(p1, DOWN, buff=0.2)
        new_t = T("new strain-free grains:\nsoft again", 22, GREY_A, BOLD).next_to(p2, DOWN, buff=0.2)
        big_t = T("big grains eat\nsmall ones", 22, GREY_A, BOLD).next_to(p3, DOWN, buff=0.2)
        with self.say("anneal") as t:
            self.clear()
            self.set_chapter(6, "Annealing: undoing cold work")
            self.play(FadeIn(p1), FadeIn(heat), run_time=0.8)
            self.at(t, 0.12)
            self.play(FadeIn(rec_t), run_time=0.5)
            self.at(t, 0.35)
            self.play(GrowArrow(ar1), FadeIn(p2), FadeIn(new_t), run_time=0.9)
            self.at(t, 0.72)
            self.play(GrowArrow(ar2), FadeIn(p3), FadeIn(big_t), run_time=0.9)

        rr = MathTex(r"T_{recryst} \approx 0.3\text{--}0.5\ T_m", r"\ \ (\text{kelvin})", font_size=56).move_to(UP * 2.0)
        rr[0].set_color(GOLD)
        rt_ = self.table(["metal", "melting point", "recrystallization"], [["lead", "327 °C", "−4 °C"], ["copper", "1085 °C", "120 °C"],
                                                                           ["iron", "1538 °C", "450 °C"], ["tungsten", "3410 °C", "1200 °C"]], [2.6, 3.0, 3.4], size=28).move_to(DOWN * 0.5)
        src = T("Callister Table 7.2", 20, GREY_B).next_to(rt_, DOWN, buff=0.2).align_to(rt_, RIGHT)
        hw = T("work above T_recryst = hot working: no hardening", 26, GREEN_M, HEAVY).move_to(DOWN * 2.6)
        with self.say("recr") as t:
            self.clear()
            self.play(Write(rr), run_time=1.0)
            self.at(t, 0.2)
            self.play(FadeIn(rt_[0]), Create(rt_[1]), FadeIn(src), run_time=0.5)
            for k, f in zip(range(4), (0.3, 0.4, 0.5, 0.6)):
                self.at(t, f)
                self.play(FadeIn(rt_[2 + k], shift=RIGHT * 0.2), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeOut(src), FadeIn(hw), run_time=0.6)

        # ---- check yourself -------------------------------------------------------------------------------------------------
        qc = self.check_card("You bend a strip of pure lead back and forth at room temperature.\nIt never gets harder. Why not?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(7, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(MathTex(r"T_{recryst}(\text{Pb}) \approx -4\,^\circ\text{C}", font_size=48),
                     MathTex(r"\frac{T_{room}}{T_m} = \frac{293\ \text{K}}{600\ \text{K}} \approx 0.49", font_size=48),
                     T("every bend = hot working → new grains, no hardening", 28, GOLD, HEAVY)).arrange(DOWN, buff=0.4).move_to(DOWN * 0.7)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(Write(ans[0]), run_time=0.9)
            self.at(t, 0.35)
            self.play(Write(ans[1]), run_time=1.0)
            self.at(t, 0.65)
            self.play(FadeIn(ans[2]), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        st = self.table(["idea", "key relation"],
                        [["strength = dislocation motion", "make them harder to move"], ["Schmid's law", "τR = σ cos φ cos λ"],
                         ["grain size", "σy = σ0 + ky d^(−1/2)"], ["solid solution", "solute strain fields pin dislocations"],
                         ["strain hardening", "%CW = (A0 − Ad)/A0 × 100"], ["annealing", "recovery → recrystallization → growth"],
                         ["precipitation hardening", "lecture 9"]], [5.0, 6.4], size=26).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.11, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 6{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

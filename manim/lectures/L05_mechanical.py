"""Metallurgy & Materials Science, Lecture 05: Mechanical Properties (16:9, narrated).

    cd manim/lectures
    manim L05_mechanical.py L05Mechanical
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-05_mechanical-properties_EN_16x9.mp4 \
        --clips media/videos/L05_mechanical/1080p30/L05Mechanical.mp4 --srt media/videos/L05_mechanical/1080p30/L05Mechanical.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Numbers (checked with Python):
  steel rod d = 10 mm, F = 20 kN: A0 = 78.5 mm2, sigma = 255 MPa; E = 207 GPa -> eps = 1.23e-3
  Cu, l0 = 305 mm, sigma = 276 MPa, E = 110 GPa -> dl = 0.77 mm
  steel HB 250 -> TS ~ 3.45 x 250 = 860 MPa
  G = E / 2(1 + nu): steel 207 / 2.6 = 80 GPa
"""
from met_kit import *

HOT = "#F5B041"
STEEL = "#AEB6BF"

N = {
    "intro": "Bend a paper clip a little, and it springs back. Bend it more, and it stays bent. Keep bending it back and "
             "forth, and it snaps. In thirty seconds you've just seen elasticity, plasticity, and fracture. Today we "
             "learn to measure them, with numbers engineers can design with. Welcome to lecture five: mechanical "
             "properties.",
    "roadmap": "So far we've built metals from the atom up. Now we ask what they can do: how stiff, how strong, how ductile.",
    "objectives": "By the end, you'll be able to: calculate engineering stress and strain; use Hooke's law and Poisson's "
                  "ratio; read a stress-strain curve for yield strength, tensile strength and ductility; explain "
                  "resilience and toughness; and relate hardness to strength.",
    "test": "The basic experiment is the tensile test. A standard specimen, with a thin gauge section, is gripped at both "
            "ends and pulled slowly, while a load cell measures the force, and an extensometer measures how much the "
            "gauge length stretches.",
    "stress": "Force alone doesn't tell us much: a thick bar carries more than a thin one. So we divide by the original "
              "cross-section area, A zero. That's the engineering stress, sigma: force over area, in megapascals, "
              "which is newtons per square millimetre.",
    "strain": "Likewise, a long bar stretches more than a short one. So we divide the change in length by the original "
              "length, l zero. That's the engineering strain, epsilon. It has no units; often it's given in percent.",
    "ex1": "Quick example. A steel rod ten millimetres in diameter carries twenty kilonewtons. The area is pi times five "
           "squared: seventy-eight point five square millimetres. So the stress is twenty thousand newtons over "
           "seventy-eight point five: about two hundred and fifty-five megapascals.",
    "elastic": "At small strains, stress and strain are proportional. That's Hooke's law: sigma equals E times epsilon. "
               "E is the modulus of elasticity, or Young's modulus, in gigapascals. And it's elastic: unload, and the "
               "specimen returns exactly to its original length.",
    "bonds": "Where does E come from? From the atomic bonds. Each bond acts like a stiff spring. The slope of the force "
             "versus separation curve, at the equilibrium spacing, sets E. Strong, stiff bonds, like in tungsten, give a "
             "high modulus. That's why E barely changes with heat treatment: you can't change the bonds.",
    "etable": "Some values. Steel: two hundred and seven gigapascals. Copper: one hundred and ten. Titanium: one hundred "
              "and seven. Aluminium: only sixty-nine, about one third of steel. And tungsten: four hundred and seven.",
    "ex2": "Example. A copper bar, three hundred and five millimetres long, is pulled with a stress of two hundred and "
           "seventy-six megapascals, still elastic. How much does it stretch? Strain is stress over E: two seventy-six "
           "over one hundred and ten thousand. Times the length: zero point seven seven millimetres.",
    "poisson": "When you stretch a bar, it also gets thinner. The ratio of the sideways strain to the axial strain, with a "
               "minus sign, is Poisson's ratio, nu. For most metals it's about zero point three. And the shear modulus "
               "G is linked to E by G equals E over two times one plus nu.",
    "plastic": "Keep pulling. Beyond a certain stress, the curve bends over. Now, if you unload, the specimen doesn't come "
               "back: it keeps a permanent strain. This is plastic deformation. At the atomic scale, it's dislocations "
               "gliding, exactly what we saw in lecture three.",
    "yield": "Where exactly does yielding start? For most metals the transition is gradual, so we use a convention: the "
             "zero point two percent offset. Draw a line parallel to the elastic part, starting at a strain of zero point "
             "zero zero two. Where it crosses the curve is the yield strength, sigma y.",
    "uts": "After yielding, the metal gets stronger as it deforms: strain hardening. The stress rises to a maximum: the "
           "tensile strength. Then, a neck forms. All further deformation concentrates there, the engineering stress "
           "falls, and the specimen fractures.",
    "ductility": "Ductility is how much plastic deformation a metal can take before it breaks. We measure it as the percent "
                 "elongation, the plastic strain at fracture, or as the percent reduction in area at the neck. A "
                 "ductile metal stretches and warns you. A brittle one snaps with no warning.",
    "true": "One subtlety. Engineering stress uses the original area, but the real area shrinks. The true stress uses the "
            "actual area, so it keeps rising, even after necking. Before necking, true stress is sigma times one plus "
            "epsilon, and true strain is the natural log of one plus epsilon.",
    "tough": "Two energies. Resilience is the area under the elastic part: the energy a material can store and give back, "
             "like a spring. Toughness is the area under the whole curve: the energy it absorbs before breaking. A "
             "tough metal needs both strength and ductility.",
    "hard": "Finally, hardness: resistance to a local dent. We press a hard indenter into the surface and measure the "
            "size or depth of the dent. Brinell uses a steel ball, Vickers a diamond pyramid, Rockwell measures depth. "
            "It's quick, cheap and almost non-destructive.",
    "hard2": "And here's a useful link: for steels, the tensile strength in megapascals is about three point four five "
             "times the Brinell hardness. A steel with a hardness of two hundred and fifty has a tensile strength of "
             "around eight hundred and sixty megapascals. You can estimate strength without breaking anything.",
    "safety": "In design, we never load a part up to its yield strength. Materials vary, loads are uncertain. So we divide "
              "by a safety factor N, typically between one point two and four. The working stress is sigma y over N.",
    "check_q": "Check yourself. You heat treat a steel, and its yield strength doubles. What happens to its Young's "
               "modulus? Pause and think.",
    "check_a": "Almost nothing. The modulus comes from the bonds between iron atoms, and heat treatment doesn't change "
               "them. What heat treatment changes is the microstructure, which controls how easily dislocations glide: "
               "that's yield strength. Stiffness and strength are different properties.",
    "summary": "Let's summarise. Stress is force over original area, strain is change in length over original length. "
               "Elastic: sigma equals E epsilon, and Poisson's ratio. Plastic: yield strength by the zero point two "
               "percent offset, tensile strength at the maximum, ductility as percent elongation. Resilience and "
               "toughness are areas under the curve. And hardness gives a quick estimate of strength.",
    "next": "Next, two step-by-step workshops: stress, strain, Hooke and Poisson calculations, then reading a stress-strain "
            "curve. After that, lecture six: how to make metals stronger. This is The Science Lantern.",
}
CAPS = {
    "stress": "Engineering stress: σ = F / A0.  1 MPa = 1 N/mm².",
    "strain": "Engineering strain: ε = Δl / l0 = (l − l0) / l0 (no units; often in %).",
    "ex1": "A0 = π × (5 mm)² = 78.5 mm². σ = 20 000 N / 78.5 mm² ≈ 255 MPa.",
    "elastic": "Hooke's law: σ = E ε (elastic region). E = Young's modulus, in GPa.",
    "etable": "E (GPa): steel 207, Cu 110, Ti 107, Al 69, W 407 (Callister Table 6.1).",
    "ex2": "Δl = σ l0 / E = 276 MPa × 305 mm / 110 000 MPa ≈ 0.77 mm.",
    "poisson": "ν = −ε_lateral / ε_axial ≈ 0.3 for metals. G = E / 2(1 + ν).",
    "yield": "Yield strength σy: 0.2 % offset method (line parallel to the elastic slope, from ε = 0.002).",
    "ductility": "%EL = (lf − l0)/l0 × 100.   %RA = (A0 − Af)/A0 × 100.",
    "true": "True stress σT = F / Ai.  Before necking: σT = σ(1 + ε), εT = ln(1 + ε).",
    "tough": "Resilience Ur ≈ σy² / 2E (elastic area). Toughness = area under the whole curve.",
    "hard2": "Steels: TS (MPa) ≈ 3.45 × HB. HB 250 → TS ≈ 860 MPa.",
    "safety": "Working stress σw = σy / N, with N ≈ 1.2 to 4.",
}


def curve_pts(e):
    """Schematic engineering stress-strain curve (normalised): elastic to e=0.04, peak at 0.55, fracture at 0.85."""
    if e <= 0.04:
        return 0.62 * e / 0.04
    if e <= 0.55:
        u = (e - 0.04) / 0.51
        return 0.62 + 0.38 * (1 - (1 - u) ** 2.2)
    u = (e - 0.55) / 0.30
    return 1.0 - 0.18 * u ** 1.6


class L05Mechanical(MetLecture):
    NUM, TITLE, SUBTITLE = 5, "Mechanical Properties", "stiffness, strength and ductility"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 6",
               "G.E. Dieter, Mechanical Metallurgy, SI ed., McGraw-Hill (1988)",
               "ASTM E8/E8M-22, Standard Test Methods for Tension Testing of Metallic Materials",
               "ASTM E10 (Brinell), E18 (Rockwell), E384 (Vickers) hardness standards"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def specimen(self, stretch=0.0, neck=0.0, c=ORIGIN, w=0.55, L=2.4):
        """Dog-bone specimen (vertical). stretch: fractional elongation of gauge; neck: 0..1 depth of a central neck."""
        g = L * (1 + stretch)
        gw = w / np.sqrt(1 + stretch)
        pts_r = []
        for k in range(41):
            y = -g / 2 + g * k / 40
            nk = neck * 0.55 * np.exp(-(y / (0.18 * g)) ** 2)
            pts_r.append([gw / 2 * (1 - nk), y, 0])
        grip_w = 1.1
        top = [[grip_w / 2, g / 2 + 0.35, 0], [grip_w / 2, g / 2 + 1.1, 0], [-grip_w / 2, g / 2 + 1.1, 0], [-grip_w / 2, g / 2 + 0.35, 0]]
        bot = [[-grip_w / 2, -g / 2 - 0.35, 0], [-grip_w / 2, -g / 2 - 1.1, 0], [grip_w / 2, -g / 2 - 1.1, 0], [grip_w / 2, -g / 2 - 0.35, 0]]
        right = [[grip_w / 2, -g / 2 - 0.35, 0]] + pts_r + [[grip_w / 2, g / 2 + 0.35, 0]]
        left = [[-p[0], p[1], 0] for p in reversed(pts_r)]
        poly = right[:-1] + [right[-1]] + top[1:3] + [[-grip_w / 2, g / 2 + 0.35, 0]] + left + bot[:3]
        return Polygon(*[np.array(p) + c for p in poly], fill_color=STEEL, fill_opacity=1, stroke_color=WHITE, stroke_width=2)

    def construct(self):
        self.setup_lecture()

        # ---- intro: paper clip --------------------------------------------------------------------------------------
        def clip(bend):
            ax_ = Axes(x_range=[0, 1, 1], y_range=[0, 1, 1], x_length=4, y_length=3, tips=False).set_opacity(0)
            pts = []
            for k in range(60):
                s = k / 59
                ang = bend * s * s
                pts.append([3.2 * s * np.cos(ang) - 1.6, 3.2 * s * np.sin(ang) * 0.6, 0])
            return VMobject(stroke_color=STEEL, stroke_width=12).set_points_smoothly([np.array(p) for p in pts])
        bt = ValueTracker(0.0)
        wire = always_redraw(lambda: clip(bt.get_value()).move_to(LEFT * 2.5 + DOWN * 0.2))
        stg = VGroup(T("1  springs back: elastic", 30, GREEN_M, HEAVY), T("2  stays bent: plastic", 30, HOT, HEAVY),
                     T("3  snaps: fracture", 30, RED_M, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.4 + DOWN * 0.1)
        tc = self.title_card()
        with self.say("intro") as t:
            self.add(wire)
            self.play(bt.animate.set_value(0.35), run_time=0.8)
            self.play(bt.animate.set_value(0.0), FadeIn(stg[0]), run_time=0.8)
            self.at(t, 0.15)
            self.play(bt.animate.set_value(1.2), run_time=1.0)
            self.play(bt.animate.set_value(0.9), FadeIn(stg[1]), run_time=0.6)
            self.at(t, 0.32)
            for _ in range(2):
                self.play(bt.animate.set_value(-0.6), run_time=0.35)
                self.play(bt.animate.set_value(1.0), run_time=0.35)
            self.play(FadeIn(stg[2]), Flash(LEFT * 2.5 + DOWN * 0.2, color=RED_M), run_time=0.6)
            self.at(t, 0.75)
            self.remove(wire)
            self.play(FadeOut(stg), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][4], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["calculate engineering stress and strain",
                              "use Hooke's law and Poisson's ratio",
                              "read a stress-strain curve: yield, tensile strength, ductility",
                              "explain resilience and toughness",
                              "relate hardness to strength"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. tensile test ------------------------------------------------------------------------------------------
        sp = self.specimen(c=LEFT * 3.5 + DOWN * 0.2)
        fu = Arrow(LEFT * 3.5 + UP * 2.0, LEFT * 3.5 + UP * 2.9, buff=0, color=GOLD, stroke_width=8)
        fd = Arrow(LEFT * 3.5 + DOWN * 2.4, LEFT * 3.5 + DOWN * 3.0, buff=0, color=GOLD, stroke_width=8, max_tip_length_to_length_ratio=0.4)
        fl = MathTex("F", font_size=48, color=GOLD).next_to(fu, RIGHT, buff=0.15)
        gl = BraceBetweenPoints(LEFT * 3.2 + UP * 1.0, LEFT * 3.2 + DOWN * 1.4, RIGHT, color=GREY_B)
        gll = MathTex("l_0", font_size=40, color=GREY_A).next_to(gl, RIGHT, buff=0.1)
        tlab = VGroup(T("load cell → force F", 26, WHITE, BOLD), T("extensometer → change in length Δl", 26, WHITE, BOLD),
                      T("pulled slowly, until it breaks", 26, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 2.4 + UP * 0.2)
        with self.say("test") as t:
            self.clear()
            self.set_chapter(1, "The tensile test")
            self.play(FadeIn(sp), run_time=0.8)
            self.at(t, 0.3)
            self.play(GrowArrow(fu), FadeIn(fl), run_time=0.6)
            self.play(FadeIn(tlab[0], shift=RIGHT * 0.2), run_time=0.5)
            self.at(t, 0.6)
            self.play(GrowFromCenter(gl), FadeIn(gll), FadeIn(tlab[1], shift=RIGHT * 0.2), run_time=0.7)
            self.play(FadeIn(tlab[2], shift=RIGHT * 0.2), run_time=0.5)

        sg = MathTex(r"\sigma", r"=", r"\frac{F}{A_0}", font_size=96).move_to(RIGHT * 2.2 + UP * 1.2)
        sg[0].set_color(GOLD)
        sgu = T("unit: MPa = N/mm²", 28, GREY_A, BOLD).next_to(sg, DOWN, buff=0.35)
        cs = Ellipse(width=1.2, height=0.45, fill_color=GOLD, fill_opacity=0.5, stroke_color=GOLD, stroke_width=3).move_to(LEFT * 3.5 + DOWN * 0.2)
        csl = MathTex("A_0", font_size=40, color=GOLD).next_to(cs, LEFT, buff=0.6)
        with self.say("stress") as t:
            self.play(FadeOut(tlab), run_time=0.4)
            self.set_chapter(2, "Stress and strain")
            self.play(FadeIn(cs), FadeIn(csl), run_time=0.7)
            self.at(t, 0.4)
            self.play(Write(sg), run_time=1.0)
            self.play(FadeIn(sgu), run_time=0.5)
        ep = MathTex(r"\varepsilon", r"=", r"\frac{\Delta l}{l_0}", r"= \frac{l - l_0}{l_0}", font_size=70).move_to(RIGHT * 2.2 + DOWN * 0.9)
        ep[0].set_color(BLUE_M)
        epu = T("no units, often in %", 26, GREY_A, BOLD).next_to(ep, DOWN, buff=0.25)
        with self.say("strain") as t:
            self.play(Transform(sp, self.specimen(stretch=0.12, c=LEFT * 3.5 + DOWN * 0.2)), FadeOut(cs), FadeOut(csl), FadeOut(sgu),
                      sg.animate.scale(0.7).move_to(RIGHT * 2.2 + UP * 1.9), run_time=1.0)
            self.at(t, 0.4)
            self.play(Write(ep), run_time=1.2)
            self.play(FadeIn(epu), run_time=0.5)

        rod = Circle(1.0, fill_color=STEEL, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 4.5 + DOWN * 0.1)
        dl_ = DoubleArrow(rod.get_left(), rod.get_right(), buff=0, color=BLACK, stroke_width=4, tip_length=0.18)
        dtx = T("d = 10 mm", 24, WHITE, BOLD).next_to(rod, DOWN, buff=0.25)
        l1 = VGroup(*[MathTex(s, font_size=46) for s in (r"A_0 = \pi r^2 = \pi \times 5^2 = 78.5\ \text{mm}^2",
                                                         r"\sigma = \frac{F}{A_0} = \frac{20\,000\ \text{N}}{78.5\ \text{mm}^2}",
                                                         r"\sigma \approx 255\ \text{MPa}")]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 1.4 + DOWN * 0.1)
        l1[2].set_color(GOLD)
        hd1 = VGroup(chip("EXAMPLE", GOLD, 22), T("steel rod, d = 10 mm, F = 20 kN: stress?", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.25).move_to(UP * 2.4)
        with self.say("ex1") as t:
            self.clear()
            self.play(FadeIn(hd1), FadeIn(rod), GrowFromCenter(dl_), FadeIn(dtx), run_time=0.8)
            self.at(t, 0.2)
            self.play(Write(l1[0]), run_time=1.2)
            self.at(t, 0.55)
            self.play(Write(l1[1]), run_time=1.1)
            self.at(t, 0.8)
            self.play(Write(l1[2]), Circumscribe(l1[2], color=GOLD), run_time=1.0)

        # ---- 2. elastic ---------------------------------------------------------------------------------------------------
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.15, 0.5], x_length=6.8, y_length=4.2, tips=False,
                  axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(LEFT * 2.3 + DOWN * 0.3)
        axl = VGroup(MathTex(r"\sigma", font_size=40, color=GOLD).next_to(ax.y_axis, UP, buff=0.1),
                     MathTex(r"\varepsilon", font_size=40, color=BLUE_M).next_to(ax.x_axis, RIGHT, buff=0.15))
        sch = T("schematic, not to scale", 20, GREY_B).next_to(ax, DOWN, buff=0.1).align_to(ax, RIGHT)
        el = ax.plot(curve_pts, x_range=[0, 0.04, 0.002], color=GREEN_M, stroke_width=6)
        hk = MathTex(r"\sigma = E\,\varepsilon", font_size=84, color=GREEN_M).move_to(RIGHT * 3.9 + UP * 1.0)
        hkn = VGroup(T("E = Young's modulus (GPa)", 26, WHITE, BOLD), T("unload → back to zero", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.2).next_to(hk, DOWN, buff=0.4)
        slope_t = T("slope = E", 24, GREEN_M, BOLD).next_to(ax.c2p(0.04, 0.62), RIGHT, buff=0.2)
        with self.say("elastic") as t:
            self.clear()
            self.set_chapter(3, "Elastic deformation")
            self.play(Create(ax), FadeIn(axl), FadeIn(sch), run_time=0.8)
            self.play(Create(el), FadeIn(slope_t), run_time=1.0)
            self.at(t, 0.3)
            self.play(Write(hk), run_time=1.0)
            self.play(FadeIn(hkn[0]), run_time=0.5)
            self.at(t, 0.7)
            self.play(FadeIn(hkn[1]), run_time=0.5)

        ax2 = Axes(x_range=[0.6, 2.6, 1], y_range=[-1.2, 1.2, 1], x_length=6.0, y_length=3.8, tips=False,
                   axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(LEFT * 2.4 + DOWN * 0.3)
        r0 = 1.0
        fcur = ax2.plot(lambda r: 3.0 * ((r0 / r) ** 7 - (r0 / r) ** 4) if r > 0.85 else 3.0 * ((r0 / 0.85) ** 7 - (r0 / 0.85) ** 4), x_range=[0.85, 2.6, 0.01], color=WHITE, stroke_width=5)
        tan = Line(ax2.c2p(0.85, 1.35), ax2.c2p(1.15, -1.35), stroke_color=GOLD, stroke_width=5)
        r0d = Dot(ax2.c2p(1.0, 0), color=GOLD)
        a2l = VGroup(T("force between two atoms", 22, GREY_A, BOLD).next_to(ax2.y_axis, UP, buff=0.1).align_to(ax2.y_axis, LEFT),
                     T("separation", 22, GREY_A, BOLD).next_to(ax2.x_axis, DOWN, buff=0.2).align_to(ax2, RIGHT),
                     MathTex("r_0", font_size=36, color=GOLD).next_to(r0d, DOWN + LEFT, buff=0.1))
        bt_ = VGroup(T("E ∝ slope at r₀", 32, GOLD, HEAVY), T("stiff bonds → high E", 26, WHITE, BOLD),
                     T("heat treatment can't change E", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.9 + UP * 0.2)
        with self.say("bonds") as t:
            self.clear()
            self.play(Create(ax2), FadeIn(a2l[:2]), run_time=0.7)
            self.play(Create(fcur), run_time=1.2)
            self.at(t, 0.3)
            self.play(FadeIn(r0d), FadeIn(a2l[2]), Create(tan), run_time=0.8)
            self.play(FadeIn(bt_[0]), run_time=0.5)
            self.at(t, 0.55)
            self.play(FadeIn(bt_[1]), run_time=0.5)
            self.at(t, 0.8)
            self.play(FadeIn(bt_[2]), run_time=0.5)

        data = [("tungsten", 407), ("steel", 207), ("copper", 110), ("titanium", 107), ("aluminium", 69)]
        bars = VGroup()
        for k, (nm, v) in enumerate(data):
            b = Rectangle(width=v / 407 * 8.0, height=0.5, fill_color=GOLD if nm == "steel" else STEEL, fill_opacity=1, stroke_width=0)
            b.move_to([-3.6 + b.width / 2, 1.6 - k * 0.85, 0])
            lab = T(nm, 26, WHITE, BOLD).next_to(b, LEFT, buff=0.25)
            val = T(f"{v} GPa", 26, GOLD, HEAVY).next_to(b, RIGHT, buff=0.2)
            bars.add(VGroup(b, lab, val))
        eh = T("Young's modulus E", 30, GOLD, HEAVY).move_to(UP * 2.55)
        with self.say("etable") as t:
            self.clear()
            self.play(FadeIn(eh), run_time=0.5)
            order = [1, 2, 3, 4, 0]
            for k, f in zip(order, (0.02, 0.2, 0.38, 0.52, 0.78)):
                self.at(t, f)
                self.play(GrowFromEdge(bars[k][0], LEFT), FadeIn(bars[k][1]), FadeIn(bars[k][2]), run_time=0.6)

        hd2 = VGroup(chip("EXAMPLE", GOLD, 22), T("copper bar, l0 = 305 mm, σ = 276 MPa (elastic): Δl?", 28, WHITE, HEAVY)).arrange(RIGHT, buff=0.25).move_to(UP * 2.4)
        fitw(hd2, 12.5)
        l2 = VGroup(*[MathTex(s, font_size=50) for s in (r"\varepsilon = \frac{\sigma}{E} = \frac{276\ \text{MPa}}{110\,000\ \text{MPa}} = 2.51\times10^{-3}",
                                                         r"\Delta l = \varepsilon\, l_0 = 2.51\times10^{-3} \times 305\ \text{mm}",
                                                         r"\Delta l \approx 0.77\ \text{mm}")]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(DOWN * 0.2)
        l2[2].set_color(GOLD)
        gpa = T("E = 110 GPa = 110 000 MPa", 24, GREY_A, BOLD).next_to(l2, DOWN, buff=0.4)
        with self.say("ex2") as t:
            self.clear()
            self.play(FadeIn(hd2), run_time=0.7)
            self.at(t, 0.35)
            self.play(Write(l2[0]), FadeIn(gpa), run_time=1.3)
            self.at(t, 0.65)
            self.play(Write(l2[1]), run_time=1.0)
            self.play(Write(l2[2]), run_time=0.8)

        bar0 = Rectangle(width=1.4, height=3.0, stroke_color=GREY_B, stroke_width=3).move_to(LEFT * 3.6 + DOWN * 0.2)
        bar1 = Rectangle(width=1.15, height=3.7, fill_color=STEEL, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(LEFT * 3.6 + DOWN * 0.2)
        dashed0 = DashedVMobject(bar0, num_dashes=40)
        pz = Arrow(LEFT * 3.6 + UP * 1.75, LEFT * 3.6 + UP * 2.6, buff=0, color=GOLD, stroke_width=7)
        pzl = T("axial: stretches", 22, GOLD, BOLD).next_to(pz, RIGHT, buff=0.15)
        px = VGroup(Arrow(LEFT * 2.6 + DOWN * 0.2, LEFT * 2.95 + DOWN * 0.2, buff=0, color=BLUE_M, stroke_width=6, max_tip_length_to_length_ratio=0.5),
                    Arrow(LEFT * 4.6 + DOWN * 0.2, LEFT * 4.25 + DOWN * 0.2, buff=0, color=BLUE_M, stroke_width=6, max_tip_length_to_length_ratio=0.5))
        pxl = T("sideways: shrinks", 22, BLUE_M, BOLD).next_to(bar0, DOWN, buff=0.25)
        nu = MathTex(r"\nu = -\frac{\varepsilon_{\text{lateral}}}{\varepsilon_{\text{axial}}} \approx 0.3", font_size=64).move_to(RIGHT * 2.4 + UP * 0.9)
        gg = MathTex(r"G = \frac{E}{2(1+\nu)}", font_size=60, color=GOLD).move_to(RIGHT * 2.4 + DOWN * 1.1)
        ggl = T("steel: 207 / 2.6 ≈ 80 GPa", 24, GREY_A, BOLD).next_to(gg, DOWN, buff=0.3)
        with self.say("poisson") as t:
            self.clear()
            self.play(Create(dashed0), run_time=0.5)
            self.play(FadeIn(bar1), GrowArrow(pz), FadeIn(pzl), run_time=0.8)
            self.play(FadeIn(px), FadeIn(pxl), run_time=0.6)
            self.at(t, 0.35)
            self.play(Write(nu), run_time=1.2)
            self.at(t, 0.7)
            self.play(Write(gg), FadeIn(ggl), run_time=1.0)

        # ---- 3. plastic: the full curve ---------------------------------------------------------------------------------
        ax3 = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.4, 0.5], x_length=7.2, y_length=4.3, tips=False,
                   axis_config={"stroke_color": GREY_B, "include_ticks": False}).move_to(RIGHT * 1.6 + DOWN * 0.25)
        a3l = VGroup(MathTex(r"\sigma", font_size=40, color=GOLD).next_to(ax3.y_axis, UP, buff=0.1),
                     MathTex(r"\varepsilon", font_size=40, color=BLUE_M).next_to(ax3.x_axis, RIGHT, buff=0.15),
                     T("schematic, not to scale", 20, GREY_B).next_to(ax3, DOWN, buff=0.1).align_to(ax3, RIGHT))
        et = ValueTracker(0.0)
        live = always_redraw(lambda: ax3.plot(curve_pts, x_range=[0, max(et.get_value(), 0.002), 0.002], color=WHITE, stroke_width=6))
        dot = always_redraw(lambda: Dot(ax3.c2p(et.get_value(), curve_pts(et.get_value())), color=GOLD, radius=0.09))
        spl = always_redraw(lambda: self.specimen(stretch=0.35 * et.get_value(), neck=max(0, (et.get_value() - 0.55) / 0.3), c=LEFT * 5.0 + UP * 0.1, w=0.5, L=1.6))
        unl = DashedLine(ax3.c2p(0.3, curve_pts(0.3)), ax3.c2p(0.3 - curve_pts(0.3) / 0.62 * 0.04, 0), stroke_color=HOT, stroke_width=4)
        perm = T("permanent strain", 22, HOT, BOLD).next_to(ax3.c2p(0.3 - curve_pts(0.3) / 0.62 * 0.04, 0), UP + RIGHT, buff=0.1)
        with self.say("plastic") as t:
            self.clear()
            self.set_chapter(4, "Plastic deformation")
            self.play(Create(ax3), FadeIn(a3l), run_time=0.8)
            self.add(live, dot, spl)
            self.play(et.animate.set_value(0.04), run_time=1.0, rate_func=linear)
            self.at(t, 0.2)
            self.play(et.animate.set_value(0.3), run_time=1.6, rate_func=linear)
            self.at(t, 0.45)
            self.play(Create(unl), FadeIn(perm), run_time=1.0)

        off = DashedLine(ax3.c2p(0.012, 0), ax3.c2p(0.012 + 0.75 * 0.04 / 0.62, 0.75), stroke_color=BLUE_M, stroke_width=4)
        yp = Dot(ax3.c2p(0.0525, curve_pts(0.0525)), color=BLUE_M, radius=0.1)
        ypl = MathTex(r"\sigma_y", font_size=44, color=BLUE_M).next_to(yp, LEFT, buff=0.15).shift(UP * 0.2)
        offl = T("0.2 % offset", 22, BLUE_M, BOLD).next_to(ax3.c2p(0.012, 0), DOWN, buff=0.12)
        with self.say("yield") as t:
            self.play(FadeOut(unl), FadeOut(perm), run_time=0.4)
            self.at(t, 0.35)
            self.play(FadeIn(offl), Create(off), run_time=1.2)
            self.at(t, 0.75)
            self.play(FadeIn(yp, scale=1.5), Write(ypl), run_time=0.7)

        uts = Dot(ax3.c2p(0.55, 1.0), color=GOLD, radius=0.1)
        utl = T("tensile strength (TS)", 24, GOLD, BOLD).next_to(uts, DOWN, buff=0.25)
        nk = T("necking", 24, RED_M, BOLD).next_to(ax3.c2p(0.74, curve_pts(0.74)), UP + RIGHT, buff=0.12)
        frac = VGroup(Line(UP * 0.2 + LEFT * 0.2, DOWN * 0.2 + RIGHT * 0.2), Line(UP * 0.2 + RIGHT * 0.2, DOWN * 0.2 + LEFT * 0.2)).set_stroke(RED_M, 5).move_to(ax3.c2p(0.85, curve_pts(0.85)))
        frl = T("fracture", 24, RED_M, BOLD).next_to(frac, RIGHT, buff=0.15)
        with self.say("uts") as t:
            self.play(et.animate.set_value(0.55), run_time=rt(t.duration * 0.3, 1.5), rate_func=linear)
            self.play(FadeIn(uts), FadeIn(utl), run_time=0.6)
            self.at(t, 0.55)
            self.play(et.animate.set_value(0.85), FadeIn(nk), run_time=rt(t.duration * 0.25, 1.5), rate_func=linear)
            self.play(Create(frac), FadeIn(frl), run_time=0.6)

        el_ = DoubleArrow(ax3.c2p(0.02, 0.07), ax3.c2p(0.85 - curve_pts(0.85) / 0.62 * 0.04, 0.07), buff=0, color=GREEN_M, stroke_width=4, tip_length=0.18)
        dform = VGroup(MathTex(r"\%EL = \frac{l_f - l_0}{l_0}\times 100", font_size=40), MathTex(r"\%RA = \frac{A_0 - A_f}{A_0}\times 100", font_size=40)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 4.6 + UP * 1.45)
        with self.say("ductility") as t:
            self.play(FadeOut(nk), run_time=0.3)
            self.play(GrowFromCenter(el_), run_time=0.8)
            self.at(t, 0.3)
            self.play(FadeOut(spl), FadeOut(dot), run_time=0.4)
            self.play(Write(dform[0]), run_time=1.0)
            self.at(t, 0.5)
            self.play(Write(dform[1]), run_time=1.0)

        tru = ax3.plot(lambda e: curve_pts(e) * (1 + 0.3 * e) if e < 0.55 else 1.165 + 0.4 * (e - 0.55), x_range=[0.04, 0.85, 0.01], color=HOT, stroke_width=5)
        trl = T("true stress", 24, HOT, BOLD).next_to(ax3.c2p(0.85, 1.285), UP, buff=0.12)
        trf = VGroup(MathTex(r"\sigma_T = \sigma(1+\varepsilon)", font_size=40, color=HOT), MathTex(r"\varepsilon_T = \ln(1+\varepsilon)", font_size=40, color=HOT)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 4.6 + DOWN * 0.6)
        with self.say("true") as t:
            self.play(FadeOut(dform), FadeOut(el_), run_time=0.4)
            self.at(t, 0.3)
            self.play(Create(tru), FadeIn(trl), run_time=1.4)
            self.at(t, 0.65)
            self.play(Write(trf), run_time=1.2)

        res = ax3.get_area(ax3.plot(curve_pts, x_range=[0, 0.0525, 0.002]), x_range=[0, 0.0525], color=GREEN_M, opacity=0.7)
        tgh = ax3.get_area(ax3.plot(curve_pts, x_range=[0, 0.85, 0.005]), x_range=[0, 0.85], color=GOLD, opacity=0.25)
        rl = VGroup(T("resilience", 26, GREEN_M, HEAVY), T("elastic area: stored, given back", 22, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(LEFT * 4.6 + UP * 1.6).to_edge(LEFT, buff=0.35)
        tl = VGroup(T("toughness", 26, GOLD, HEAVY), T("total area: absorbed before fracture", 22, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(LEFT * 4.6 + DOWN * 0.2).to_edge(LEFT, buff=0.35)
        with self.say("tough") as t:
            self.play(FadeOut(tru), FadeOut(trl), FadeOut(trf), run_time=0.4)
            self.set_chapter(5, "Resilience and toughness")
            self.play(FadeIn(res), FadeIn(rl), run_time=0.9)
            self.at(t, 0.45)
            self.play(FadeIn(tgh), FadeIn(tl), run_time=1.0)

        # ---- 4. hardness --------------------------------------------------------------------------------------------------
        surf = Rectangle(width=9, height=1.6, fill_color="#5D6D7E", fill_opacity=1, stroke_width=0).move_to(DOWN * 1.4)
        ind = VGroup(Polygon(LEFT * 0.5 + UP * 1.0, RIGHT * 0.5 + UP * 1.0, ORIGIN, fill_color="#D6EAF8", fill_opacity=1, stroke_color=WHITE, stroke_width=2),
                     Rectangle(width=0.35, height=1.2, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(UP * 1.6))
        ind.move_to(UP * 1.4)
        dent = Polygon(LEFT * 0.35, RIGHT * 0.35, DOWN * 0.35, fill_color=BLACK, fill_opacity=1, stroke_color=GOLD, stroke_width=2).move_to(surf.get_top() + DOWN * 0.17)
        hl = VGroup(T("Brinell: steel ball", 24, WHITE, BOLD), T("Vickers: diamond pyramid", 24, WHITE, BOLD), T("Rockwell: depth", 24, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.3 + UP * 1.5)
        with self.say("hard") as t:
            self.clear()
            self.set_chapter(6, "Hardness")
            self.play(FadeIn(surf), FadeIn(ind), run_time=0.7)
            self.at(t, 0.2)
            self.play(ind.animate.shift(DOWN * (ind.get_bottom()[1] - surf.get_top()[1] + 0.35)), run_time=0.8)
            self.play(ind.animate.shift(UP * 1.2), FadeIn(dent), run_time=0.7)
            self.at(t, 0.5)
            for r in hl:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.45)
        hs = MathTex(r"\text{TS (MPa)} \approx 3.45 \times \text{HB}", font_size=60, color=GOLD).move_to(UP * 0.9)
        hsn = T("steels (Callister eq. 6.20a)", 22, GREY_A, BOLD).next_to(hs, DOWN, buff=0.25)
        hse = MathTex(r"\text{HB } 250 \;\Rightarrow\; \text{TS} \approx 3.45 \times 250 \approx 860\ \text{MPa}", font_size=48).move_to(DOWN * 1.2)
        with self.say("hard2") as t:
            self.clear()
            self.play(Write(hs), FadeIn(hsn), run_time=1.2)
            self.at(t, 0.45)
            self.play(Write(hse), run_time=1.2)

        sf = MathTex(r"\sigma_w = \frac{\sigma_y}{N}", font_size=96, color=GOLD).move_to(UP * 0.8)
        sfn = T("safety factor N ≈ 1.2 to 4", 30, WHITE, BOLD).next_to(sf, DOWN, buff=0.5)
        with self.say("safety") as t:
            self.clear()
            self.set_chapter(7, "Design")
            self.at(t, 0.4)
            self.play(Write(sf), run_time=1.2)
            self.play(FadeIn(sfn), run_time=0.6)

        # ---- check yourself -------------------------------------------------------------------------------------------------
        qc = self.check_card("Heat treatment doubles the yield strength of a steel.\nWhat happens to its Young's modulus E?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(8, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = self.table(["property", "set by", "heat treatment"], [["E (stiffness)", "atomic bonds", "≈ no change"],
                                                                     ["σy (strength)", "dislocation motion", "can double"]], [3.6, 4.2, 3.6], size=30).move_to(DOWN * 0.6)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), Create(ans[1]), run_time=0.5)
            self.play(FadeIn(ans[2], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(ans[3], shift=RIGHT * 0.2), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        st = self.table(["property", "definition"],
                        [["stress, strain", "σ = F / A0,   ε = Δl / l0"], ["elastic", "σ = E ε;   ν = −εlat / εax"],
                         ["yield strength", "0.2 % offset"], ["tensile strength", "maximum of the curve"], ["ductility", "%EL, %RA"],
                         ["resilience, toughness", "elastic area, total area"], ["hardness", "TS ≈ 3.45 HB (steels)"]], [4.8, 6.4], size=26).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(9, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.11, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 5{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

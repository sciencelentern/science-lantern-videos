"""Metallurgy & Materials Science, Lecture 08: Iron-Carbon & Steels (16:9, narrated).

    cd manim/lectures
    manim L08_iron_carbon.py L08IronCarbon
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-08_iron-carbon-and-steels_EN_16x9.mp4 \
        --clips media/videos/L08_iron_carbon/1080p30/L08IronCarbon.mp4 --srt media/videos/L08_iron_carbon/1080p30/L08IronCarbon.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Numbers (Callister ch. 9, Fig. 9.24; checked with Python):
  pure Fe: alpha (BCC) -> gamma (FCC) at 912 C, gamma -> delta (BCC) at 1394 C, melts 1538 C
  max C: alpha 0.022 wt% (727 C), gamma 2.14 wt% (1147 C); Fe3C = 6.70 wt% C
  eutectic 1147 C, 4.30 wt% C: L -> gamma + Fe3C;  eutectoid 727 C, 0.76 wt% C: gamma -> alpha + Fe3C
  pearlite (0.76): W_alpha = (6.70-0.76)/(6.70-0.022) = 0.89, W_Fe3C = 0.11
  0.40 wt% C just below 727: W_p = (0.40-0.022)/(0.76-0.022) = 0.51, proeutectoid alpha 0.49
  1.0 wt% C just below 727: W_p = (6.70-1.0)/(6.70-0.76) = 0.96, proeutectoid Fe3C 0.040
"""
from met_kit import *
from phase_diag import FeC, G_COL, F_COL, C_COL, L_COL

FER, CEM = "#F8C471", "#7D3C98"     # ferrite (light gold) and cementite (purple) in micrographs


def plates(c, w, h, n, angle, c1, c2):
    g = VGroup()
    sw = w / n
    for i in range(n):
        g.add(Rectangle(width=sw, height=h, fill_color=c1 if i % 2 == 0 else c2, fill_opacity=1, stroke_width=0)
              .move_to(c + RIGHT * (-w / 2 + sw * (i + 0.5))))
    return g.rotate(angle, about_point=c)


GB = ((-1.27, 0.3, 0.2, 0.1), (0.2, 0.1, 0.68, 1.08), (0.2, 0.1, 0.5, -1.17), (-0.3, 0.2, -0.62, -1.1))
BLOBS = ((-0.7, 0.25), (0.45, 0.62), (0.4, -0.55), (-0.45, -0.62), (0.95, 0.05))


def steel_micro(c, r=1.3, kind="pearlite"):
    """Schematic micrographs: austenite, alpha_gb (first ferrite on gamma boundaries), pearlite, hypo, hyper."""
    P = lambda x, y: c + np.array([x, y, 0])
    frame = Circle(r, stroke_color=WHITE, stroke_width=3).move_to(c)
    inner = VGroup()
    net = VGroup(*[Line(P(a, b), P(a2, b2)) for a, b, a2, b2 in GB])
    if kind in ("austenite", "alpha_gb"):
        inner.add(Circle(r, fill_color=G_COL, fill_opacity=0.55, stroke_width=0).move_to(c), net.set_stroke("#6E2C00", 3))
        if kind == "alpha_gb":
            for x, y in ((-0.6, 0.25), (0.42, 0.55), (0.35, -0.48), (-0.45, -0.55), (0.2, 0.1)):
                inner.add(Circle(0.17, fill_color=FER, fill_opacity=1, stroke_width=0).move_to(P(x, y)))
    else:
        inner.add(plates(c, 2.6 * r, 2.6 * r, 21, 0.55, FER, CEM))
        if kind == "hypo":
            for x, y in BLOBS:
                inner.add(Circle(0.42, fill_color=FER, fill_opacity=1, stroke_color=WHITE, stroke_width=1).move_to(P(x, y)))
        if kind == "hyper":
            inner.add(net.copy().set_stroke("#D2B4DE", 9))
    disk = Circle(r).move_to(c)
    out = VGroup()
    for m in inner.family_members_with_points():
        if isinstance(m, Rectangle):
            x = Intersection(m, disk, fill_color=m.get_fill_color(), fill_opacity=1, stroke_width=0)
            if len(x.points):
                out.add(x)
        else:
            out.add(m)
    return VGroup(out, frame)


N = {
    "intro": "A paperclip bends easily. A knife edge stays sharp. A file can scratch both. All three are mostly iron. The "
             "difference? A tiny amount of carbon, often less than one percent, and the way it is arranged inside. "
             "Welcome to lecture eight: iron, carbon, and steels.",
    "roadmap": "We can read phase diagrams now. Time to read the most important one in engineering.",
    "objectives": "By the end, you'll be able to: name the phases of iron and how much carbon each can dissolve; read the "
                  "iron-iron carbide diagram; explain the eutectoid reaction and pearlite; predict the microstructure of "
                  "any plain carbon steel with the lever rule; and classify steels and cast irons by carbon content.",
    "allot": "Start with pure iron. It changes crystal structure as it heats. Up to nine hundred and twelve degrees it is "
             "alpha ferrite, body-centred cubic. From nine-twelve to thirteen ninety-four, it is gamma austenite, "
             "face-centred cubic. Then delta ferrite, BCC again, until it melts at fifteen thirty-eight. One element, "
             "several solids: that's called polymorphism, or allotropy.",
    "sol": "Carbon atoms are small, so they sit in the holes between iron atoms. The holes in FCC austenite are larger, so "
           "austenite can dissolve up to two point one four percent carbon. BCC ferrite takes at most zero point zero "
           "two two percent. Any extra carbon forms an iron carbide, Fe three C, called cementite: six point seven "
           "percent carbon, very hard and brittle.",
    "diag": "Here is the iron-iron carbide diagram, up to six point seven percent carbon, pure cementite. At the top, liquid. "
            "The big orange region is austenite. Below seven twenty-seven degrees, alpha ferrite plus cementite. Up to "
            "two point one four percent carbon we call the alloy a steel. Above that, a cast iron.",
    "points": "Two invariant points matter. The eutectic, at eleven forty-seven degrees and four point three percent carbon, "
              "where liquid becomes austenite plus cementite. And the eutectoid, at seven twenty-seven degrees and zero "
              "point seven six percent carbon, where a solid, austenite, becomes two solids: ferrite plus cementite. "
              "For steels, the eutectoid is the star.",
    "zoom": "Let's zoom into the steel corner. The austenite field has a V-shaped bottom, touching seven twenty-seven "
            "degrees at zero point seven six percent carbon. To the left, ferrite plus austenite. To the right, "
            "austenite plus cementite. Below the line: ferrite plus cementite, for every steel.",
    "eutd": "Cool a zero point seven six percent steel through seven twenty-seven. Austenite transforms all at once into "
            "thin alternating plates of ferrite and cementite. This is pearlite, named for its mother-of-pearl shine "
            "under the microscope.",
    "pearl": "How much of each phase is in pearlite? The lever rule, with the tie line from zero point zero two two to six "
             "point seven. The fraction of ferrite: six point seven minus zero point seven six, over six point seven "
             "minus zero point zero two two: zero point eight nine. So pearlite is about eighty-nine percent soft "
             "ferrite and eleven percent hard cementite.",
    "hypo": "Now a steel with less carbon, zero point four percent: hypoeutectoid. In the austenite field, it's all gamma. "
            "Crossing into alpha plus gamma, ferrite starts growing on the austenite grain boundaries. This is called "
            "proeutectoid ferrite: it forms before the eutectoid. At seven twenty-seven, the remaining austenite, now at "
            "zero point seven six percent carbon, turns into pearlite.",
    "hypo2": "So just below seven twenty-seven, we see light ferrite grains and dark pearlite colonies. How much pearlite? "
             "Lever rule between zero point zero two two and zero point seven six: zero point four minus zero point zero "
             "two two, over zero point seven six minus zero point zero two two: zero point five one. Fifty-one percent "
             "pearlite, forty-nine percent proeutectoid ferrite.",
    "hyper": "Above the eutectoid, say one percent carbon: hypereutectoid. Now the extra carbon comes out first as "
             "proeutectoid cementite, a thin, brittle network on the austenite grain boundaries. Then the rest becomes "
             "pearlite. Lever rule between zero point seven six and six point seven: ninety-six percent pearlite, and "
             "just four percent cementite network.",
    "props": "More carbon means more pearlite, then more cementite. So strength and hardness go up, while ductility and "
             "toughness go down. That's why we sort steels by carbon content.",
    "classes": "Low-carbon steels, below zero point two five percent: soft, ductile, easy to weld: car bodies, beams, "
               "paperclips. Medium-carbon, up to zero point six: gears, shafts, rails. High-carbon, above zero point six: "
               "hard and wear-resistant: knives, springs, files. Above two point one four percent: cast irons. In the "
               "AISI naming, ten-forty means a plain carbon steel with zero point four zero percent carbon: the last two "
               "digits are hundredths of a percent.",
    "neq": "One warning. This diagram describes slow cooling, at equilibrium. Quench austenite in water, and the carbon has "
           "no time to escape. We get new, non-equilibrium structures, like very hard martensite. That's heat treatment: "
           "lecture nine.",
    "check_q": "Check yourself. Engine blocks and old cooking pots are made of cast iron, around three to four percent "
               "carbon, and they are cast in moulds. Why is cast iron easier to cast than steel? Pause and think.",
    "check_a": "Look at the diagram. Cast irons sit near the eutectic at four point three percent carbon, where the "
               "liquid survives down to eleven forty-seven degrees. A low-carbon steel needs about fifteen hundred "
               "degrees to melt. Cast iron melts some three hundred and fifty degrees cooler, and it flows well into "
               "moulds. The eutectic idea again, just like solder.",
    "summary": "Let's summarise. Iron is ferrite, BCC, below nine-twelve, and austenite, FCC, above. Austenite dissolves "
               "much more carbon. Extra carbon forms hard cementite. At the eutectoid, seven twenty-seven degrees and "
               "zero point seven six percent carbon, austenite becomes pearlite. Below that composition: proeutectoid "
               "ferrite plus pearlite. Above it: proeutectoid cementite plus pearlite. And more carbon means harder, but "
               "less ductile.",
    "next": "Next, two step-by-step workshops: the lever rule in steels, and reading carbon content from a micrograph. "
            "Then lecture nine: heat treatment. This is The Science Lantern.",
}
CAPS = {
    "allot": "Pure Fe: α (BCC) to 912 °C, γ (FCC) 912–1394 °C, δ (BCC) 1394–1538 °C, liquid above 1538 °C.",
    "sol": "Max C: γ 2.14 wt% (1147 °C), α 0.022 wt% (727 °C).  Cementite Fe3C = 6.70 wt% C.",
    "points": "Eutectic 1147 °C, 4.30 wt% C: L → γ + Fe3C.   Eutectoid 727 °C, 0.76 wt% C: γ → α + Fe3C.",
    "pearl": "Pearlite: Wα = (6.70 − 0.76)/(6.70 − 0.022) = 0.89;  WFe3C = 0.11.",
    "hypo2": "0.40 wt% C: Wp = (0.40 − 0.022)/(0.76 − 0.022) = 0.51;  proeutectoid α = 0.49.",
    "hyper": "1.0 wt% C: Wp = (6.70 − 1.0)/(6.70 − 0.76) = 0.96;  proeutectoid Fe3C = 0.04.",
    "classes": "AISI 1040: plain carbon steel, 0.40 wt% C.",
}


class L08IronCarbon(MetLecture):
    NUM, TITLE, SUBTITLE = 8, "Iron-Carbon & Steels", "the most important phase diagram"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 9",
               "G. Krauss, Steels: Processing, Structure, and Performance, 2nd ed., ASM International (2015)",
               "ASM Handbook Vol. 3, Alloy Phase Diagrams, ASM International (2016)",
               "Diagrams and micrographs drawn schematically through Callister's key points"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def construct(self):
        self.setup_lecture()

        # ---- intro: paperclip, knife, file ----------------------------------------------------------------------------
        clip = VGroup(Line(LEFT * 0.5 + UP * 1.0, LEFT * 0.5 + DOWN * 0.9), Arc(0.3, PI, PI, arc_center=LEFT * 0.2 + DOWN * 0.9),
                      Line(RIGHT * 0.1 + DOWN * 0.9, RIGHT * 0.1 + UP * 1.2), Arc(0.22, 0, PI, arc_center=LEFT * 0.12 + UP * 1.2),
                      Line(LEFT * 0.34 + UP * 1.2, LEFT * 0.34 + DOWN * 0.5)).set_stroke(GREY_B, 6)
        knife = VGroup(Polygon(LEFT * 0.25 + DOWN * 0.3, RIGHT * 0.25 + DOWN * 0.3, RIGHT * 0.25 + UP * 1.5, LEFT * 0.25 + UP * 0.9,
                               fill_color=GREY_B, fill_opacity=1, stroke_width=0),
                       RoundedRectangle(width=0.5, height=1.1, corner_radius=0.12, fill_color="#784212", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.88))
        filet = VGroup(Rectangle(width=0.45, height=2.2, fill_color="#566573", fill_opacity=1, stroke_width=0),
                       *[Line(LEFT * 0.22 + UP * (y - 0.06), RIGHT * 0.22 + UP * (y + 0.06), stroke_color=GREY_A, stroke_width=2) for y in np.arange(-1.0, 1.05, 0.15)])
        tools = VGroup(clip, knife, filet).arrange(RIGHT, buff=2.2).move_to(UP * 0.5)
        tl = VGroup(*[T(s, 26, WHITE, HEAVY).next_to(m, DOWN, buff=0.35) for s, m in (("bends", clip), ("stays sharp", knife), ("scratches both", filet))])
        tl.align_to(tl[0], UP)
        cc = VGroup(*[T(s, 24, GOLD, BOLD).next_to(l, DOWN, buff=0.2) for s, l in (("≈ 0.1 % C", tl[0]), ("≈ 0.6–1 % C", tl[1]), ("≈ 1.2 % C", tl[2]))])
        tc = self.title_card()
        with self.say("intro") as t:
            for k in range(3):
                self.play(FadeIn(tools[k], shift=UP * 0.2), FadeIn(tl[k]), run_time=0.6)
            self.at(t, 0.35)
            self.play(LaggedStart(*[FadeIn(c) for c in cc], lag_ratio=0.3), run_time=1.2)
            self.at(t, 0.78)
            self.play(FadeOut(VGroup(tools, tl, cc)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][7], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["name the phases of iron and their carbon solubility",
                              "read the iron–iron carbide diagram",
                              "explain the eutectoid reaction and pearlite",
                              "predict steel microstructures with the lever rule",
                              "classify steels and cast irons by carbon content"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. phases of iron --------------------------------------------------------------------------------------------
        # schematic band heights (not to scale), so the thin delta band stays readable
        edges = [-2.3, -0.3, 1.2, 1.85, 2.4]
        bands = [(F_COL, "α ferrite", "BCC"), (G_COL, "γ austenite", "FCC"), ("#F1948A", "δ ferrite", "BCC"), (L_COL, "liquid", "")]
        col = VGroup()
        for k, (cc_, name, st) in enumerate(bands):
            r = Rectangle(width=1.6, height=edges[k + 1] - edges[k], fill_color=cc_, fill_opacity=0.55, stroke_color=WHITE, stroke_width=2)
            r.move_to(LEFT * 3.2 + UP * (edges[k] + edges[k + 1]) / 2)
            lab = VGroup(T(name, 26, cc_, HEAVY), T(st, 22, WHITE, BOLD)).arrange(RIGHT, buff=0.25).next_to(r, RIGHT, buff=0.35)
            col.add(VGroup(r, lab))
        temps = VGroup(*[T(f"{v} °C", 22, GREY_A, BOLD).next_to(LEFT * 4.0 + UP * y, LEFT, buff=0.1) for v, y in zip((912, 1394, 1538), edges[1:4])])
        ticks = VGroup(*[Line(LEFT * 4.05 + UP * y, LEFT * 2.35 + UP * y, stroke_color=WHITE, stroke_width=3) for y in edges[1:4]])
        nts = T("not to scale", 18, GREY_B, BOLD).next_to(LEFT * 3.2 + UP * edges[0], DOWN, buff=0.1)
        heat = Arrow(LEFT * 5.9 + DOWN * 2.1, LEFT * 5.9 + UP * 2.1, color=RED_M, stroke_width=6, buff=0)
        heatl = T("heat", 22, RED_M, HEAVY).next_to(heat, LEFT, buff=0.1)
        poly = VGroup(T("pure iron:", 28, WHITE, HEAVY), T("one element,", 26, GREY_A, BOLD), T("several crystal structures", 26, GREY_A, BOLD),
                      T("= polymorphism (allotropy)", 26, GOLD, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(RIGHT * 4.3 + UP * 0.3)
        with self.say("allot") as t:
            self.clear()
            self.set_chapter(1, "The phases of iron")
            self.play(GrowArrow(heat), FadeIn(heatl), FadeIn(nts), run_time=0.6)
            for k, f in enumerate((0.05, 0.25, 0.5, 0.68)):
                self.at(t, f)
                anims = [FadeIn(col[k])]
                if k < 3:
                    anims += [Create(ticks[k]), FadeIn(temps[k])]
                self.play(*anims, run_time=0.7)
            self.at(t, 0.8)
            self.play(LaggedStart(*[FadeIn(p) for p in poly], lag_ratio=0.3), run_time=1.2)

        st = self.table(["phase", "structure", "max carbon", "character"],
                        [["α ferrite", "BCC", "0.022 wt% (727 °C)", "soft, ductile"], ["γ austenite", "FCC", "2.14 wt% (1147 °C)", "only stable hot"],
                         ["Fe3C cementite", "orthorhombic", "6.70 wt% (fixed)", "very hard, brittle"]], [3.3, 2.6, 3.9, 3.4], size=26).move_to(DOWN * 0.75)
        holes = T("carbon sits in the holes between Fe atoms: bigger holes in FCC → more carbon", 24, GREY_A, BOLD).move_to(UP * 1.85)
        fitw(holes, 12.4)
        with self.say("sol") as t:
            self.clear()
            self.play(FadeIn(holes), run_time=0.6)
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for k, f in enumerate((0.25, 0.42, 0.62)):
                self.at(t, f)
                self.play(FadeIn(st[2 + k], shift=RIGHT * 0.2), run_time=0.6)
                if k == 1:
                    self.play(Indicate(st[2 + k], color=GOLD, scale_factor=1.04), run_time=0.7)

        # ---- 2. the Fe-Fe3C diagram ------------------------------------------------------------------------------------
        fd = FeC(c=LEFT * 2.0 + UP * 0.05, w=7.4, h=4.1)
        steel_b = DashedLine(fd.p(2.14, 400), fd.p(2.14, 1147), stroke_color=GOLD, stroke_width=3)
        sbl = VGroup(T("steels", 22, GOLD, HEAVY).move_to(fd.p(1.05, 470)), T("cast irons", 22, GOLD, HEAVY).move_to(fd.p(4.4, 470)))
        side = VGroup(T("0 % C: pure iron", 24, WHITE, BOLD), T("6.70 % C: pure Fe3C", 24, C_COL, BOLD),
                      T("steel: up to 2.14 % C", 24, GOLD, BOLD), T("cast iron: above 2.14 % C", 24, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        side.move_to(RIGHT * 4.9 + UP * 0.5)
        with self.say("diag") as t:
            self.clear()
            self.set_chapter(2, "The Fe–Fe3C diagram")
            self.play(Create(fd.ax), FadeIn(fd.xt), FadeIn(fd.yt), FadeIn(fd.xl), FadeIn(fd.yl), run_time=0.8)
            self.play(FadeIn(side[0]), FadeIn(side[1]), run_time=0.5)
            self.play(Create(fd.lines), run_time=1.6)
            self.at(t, 0.3)
            self.play(FadeIn(fd.Lreg), FadeIn(fd.rlab[0]), run_time=0.6)
            self.at(t, 0.4)
            self.play(FadeIn(fd.Greg), FadeIn(fd.rlab[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(VGroup(fd.AFreg, fd.Areg, fd.AGreg)), FadeIn(fd.rlab[2:]), run_time=0.7)
            self.at(t, 0.72)
            self.play(Create(steel_b), FadeIn(sbl), FadeIn(side[2]), run_time=0.7)
            self.at(t, 0.88)
            self.play(FadeIn(side[3]), run_time=0.5)

        eu = Dot(fd.p(4.30, 1147), color=RED_M, radius=0.12)
        ed = Dot(fd.p(0.76, 727), color=GOLD, radius=0.12)
        rx = VGroup(VGroup(chip("EUTECTIC", RED_M, 20), T("1147 °C, 4.30 % C", 24, WHITE, HEAVY)).arrange(RIGHT, buff=0.2),
                    MathTex(r"L \rightarrow \gamma + \mathrm{Fe_3C}", font_size=40),
                    VGroup(chip("EUTECTOID", GOLD, 20), T("727 °C, 0.76 % C", 24, WHITE, HEAVY)).arrange(RIGHT, buff=0.2),
                    MathTex(r"\gamma \rightarrow \alpha + \mathrm{Fe_3C}", font_size=40),
                    T("solid → two solids", 22, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        fitw(rx, 4.2).move_to(RIGHT * 4.45 + UP * 0.3)
        with self.say("points") as t:
            self.play(FadeOut(side), run_time=0.4)
            self.play(FadeIn(eu, scale=2), FadeIn(rx[0]), run_time=0.7)
            self.at(t, 0.2)
            self.play(Write(rx[1]), run_time=0.9)
            self.at(t, 0.45)
            self.play(FadeIn(ed, scale=2), FadeIn(rx[2]), run_time=0.7)
            self.at(t, 0.6)
            self.play(Write(rx[3]), FadeIn(rx[4]), run_time=1.0)
            self.at(t, 0.88)
            self.play(Indicate(ed, color=GOLD, scale_factor=1.8), Indicate(rx[2], color=GOLD), run_time=1.0)

        zd = FeC(c=LEFT * 2.2 + UP * 0.05, w=6.8, h=4.1, full=False)
        zed = Dot(zd.p(0.76, 727), color=GOLD, radius=0.11)
        zl = T("727 °C, 0.76 % C", 22, GOLD, HEAVY).next_to(zd.p(0.76, 727), DOWN, buff=0.18)
        zbox = VGroup(T("steel corner", 30, GOLD, HEAVY), T("V-shaped bottom of γ", 24, WHITE, BOLD), T("left: α + γ", 24, WHITE, BOLD),
                      T("right: γ + Fe3C", 24, WHITE, BOLD), T("below 727 °C: α + Fe3C", 24, C_COL, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to(RIGHT * 4.6 + UP * 0.4)
        with self.say("zoom") as t:
            self.clear()
            self.play(FadeIn(zd), FadeIn(zbox[0]), run_time=0.9)
            self.at(t, 0.15)
            self.play(FadeIn(zed, scale=2), FadeIn(zl), FadeIn(zbox[1]), run_time=0.7)
            for k, f in enumerate((0.5, 0.65, 0.8)):
                self.at(t, f)
                self.play(FadeIn(zbox[2 + k]), run_time=0.5)

        # ---- 3. eutectoid & pearlite ---------------------------------------------------------------------------------------
        ma = steel_micro(LEFT * 3.4 + DOWN * 0.4, 1.4, "austenite")
        mp = steel_micro(RIGHT * 2.2 + DOWN * 0.4, 1.4, "pearlite")
        arr = Arrow(LEFT * 1.75 + DOWN * 0.4, RIGHT * 0.6 + DOWN * 0.4, color=WHITE, stroke_width=6, buff=0)
        arl = fitw(T("cool through 727 °C", 22, WHITE, BOLD), 2.2).next_to(arr, UP, buff=0.12)
        mal = T("γ austenite, 0.76 % C", 26, G_COL, HEAVY).next_to(ma, UP, buff=0.25)
        mpl = T("pearlite", 30, GOLD, HEAVY).next_to(mp, UP, buff=0.25)
        key = VGroup(VGroup(Square(0.3, fill_color=FER, fill_opacity=1, stroke_width=0), T("α ferrite", 22, FER, BOLD)).arrange(RIGHT, buff=0.15),
                     VGroup(Square(0.3, fill_color=CEM, fill_opacity=1, stroke_width=0), T("Fe3C cementite", 22, "#D2B4DE", BOLD)).arrange(RIGHT, buff=0.15)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(mp, RIGHT, buff=0.35)
        pnote = T("'pearl': mother-of-pearl shine", 22, GREY_A, BOLD).next_to(mp, DOWN, buff=0.25)
        with self.say("eutd") as t:
            self.clear()
            self.set_chapter(3, "The eutectoid: pearlite")
            self.play(FadeIn(ma), FadeIn(mal), run_time=0.8)
            self.at(t, 0.25)
            self.play(GrowArrow(arr), FadeIn(arl), run_time=0.7)
            self.play(FadeIn(mp), FadeIn(mpl), run_time=1.0)
            self.play(FadeIn(key), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeIn(pnote), run_time=0.5)

        lv_c = UP * 1.0
        sx = 1.45
        X = lambda c: lv_c + RIGHT * (c - 3.36) * sx
        bar = Line(X(0.022), X(6.70), stroke_color=RED_M, stroke_width=10)
        fulc = Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(0.22).next_to(X(0.76), DOWN, buff=0.02)
        ends = VGroup(T("α: 0.022", 24, F_COL, HEAVY).next_to(X(0.022), DOWN, buff=0.3), T("C0 = 0.76", 24, WHITE, HEAVY).next_to(fulc, DOWN, buff=0.15).shift(RIGHT * 0.35),
                      T("Fe3C: 6.70", 24, "#D2B4DE", HEAVY).next_to(X(6.70), DOWN, buff=0.3))
        armR = BraceBetweenPoints(X(0.76), X(6.70), UP, color=F_COL).shift(UP * 0.1)
        opp = T("opposite arm → amount of α", 22, F_COL, BOLD).next_to(armR, UP, buff=0.1)
        pw = VGroup(MathTex(r"W_\alpha = \frac{6.70 - 0.76}{6.70 - 0.022} = 0.89", font_size=50),
                    MathTex(r"W_{\mathrm{Fe_3C}} = 1 - 0.89 = 0.11", font_size=50)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 1.45)
        pw[0][0][:2].set_color(F_COL)
        pw[1][0][:6].set_color("#D2B4DE")
        with self.say("pearl") as t:
            self.clear()
            self.play(Create(bar), FadeIn(fulc), FadeIn(ends), run_time=0.9)
            self.at(t, 0.3)
            self.play(GrowFromCenter(armR), FadeIn(opp), run_time=0.7)
            self.at(t, 0.42)
            self.play(Write(pw[0]), run_time=1.4)
            self.at(t, 0.8)
            self.play(Write(pw[1]), run_time=1.0)

        # ---- 4. hypo- and hypereutectoid ----------------------------------------------------------------------------------
        zd2 = FeC(c=LEFT * 3.0 + UP * 0.05, w=5.8, h=4.1, full=False)
        Tt = ValueTracker(950)
        dot = always_redraw(lambda: Dot(zd2.p(0.40, Tt.get_value()), color=WHITE, radius=0.1))
        path = DashedLine(zd2.p(0.40, 950), zd2.p(0.40, 600), stroke_color=GREY_B, stroke_width=3)
        c0l = T("0.40 % C", 22, WHITE, HEAVY).next_to(zd2.p(0.40, 950), UP, buff=0.12)
        mc = RIGHT * 3.7 + DOWN * 0.15
        ms = [steel_micro(mc, 1.3, k) for k in ("austenite", "alpha_gb", "hypo")]
        ml = [T(s, 24, c, HEAVY).next_to(ms[0], DOWN, buff=0.22) for s, c in (("all austenite", G_COL), ("α grows on γ boundaries", FER),
                                                                                ("proeutectoid α + pearlite", GOLD))]
        hh = VGroup(chip("HYPOEUTECTOID", "#5DADE2", 20), T("less than 0.76 % C", 24, WHITE, HEAVY)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.7 + UP * 2.15)
        with self.say("hypo") as t:
            self.clear()
            self.set_chapter(4, "Hypo- and hypereutectoid steels")
            self.add(zd2)
            self.play(FadeIn(zd2), FadeIn(hh), run_time=0.7)
            self.play(Create(path), FadeIn(c0l), FadeIn(ms[0]), FadeIn(ml[0]), run_time=0.7)
            self.add(dot)
            self.at(t, 0.25)
            self.play(Tt.animate.set_value(780), run_time=1.4)
            self.play(Transform(ms[0], ms[1]), Transform(ml[0], ml[1]), run_time=0.8)
            self.at(t, 0.72)
            self.play(Tt.animate.set_value(690), run_time=1.0)
            self.play(Transform(ms[0], ms[2]), Transform(ml[0], ml[2]), run_time=0.8)
        self.remove(dot)
        dot_s = Dot(zd2.p(0.40, 690), color=WHITE, radius=0.1)
        self.add(dot_s)

        hw = VGroup(MathTex(r"W_p = \frac{0.40 - 0.022}{0.76 - 0.022} = 0.51", font_size=40),
                    MathTex(r"W_{\alpha'} = 1 - 0.51 = 0.49", font_size=40)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        hw[0][0][:2].set_color(GOLD)
        hw[1][0][:3].set_color(FER)
        tie = Line(zd2.p(0.022, 727), zd2.p(0.76, 727), stroke_color=RED_M, stroke_width=7)
        with self.say("hypo2") as t:
            self.play(FadeOut(hh), ms[0].animate.scale(0.8).move_to(RIGHT * 4.6 + UP * 1.35), FadeOut(ml[0]), run_time=0.7)
            hw.move_to(RIGHT * 3.6 + DOWN * 1.2)
            self.at(t, 0.35)
            self.play(Create(tie), run_time=0.7)
            self.play(Write(hw[0]), run_time=1.3)
            self.at(t, 0.82)
            self.play(Write(hw[1]), run_time=0.9)

        zd3 = FeC(c=LEFT * 3.0 + UP * 0.05, w=5.8, h=4.1, full=False)
        p3 = Dot(zd3.p(1.0, 700), color=WHITE, radius=0.1)
        path3 = DashedLine(zd3.p(1.0, 950), zd3.p(1.0, 700), stroke_color=GREY_B, stroke_width=3)
        c3l = T("1.0 % C", 22, WHITE, HEAVY).next_to(zd3.p(1.0, 950), UP, buff=0.12)
        tie3 = Line(zd3.p(0.76, 727), zd3.p(2.2, 727), stroke_color=RED_M, stroke_width=7)
        to67 = T("→ 6.70", 22, RED_M, HEAVY).next_to(zd3.p(2.2, 727), UP, buff=0.1).shift(LEFT * 0.25)
        mh = steel_micro(RIGHT * 4.6 + UP * 1.0, 1.05, "hyper")
        mhl = T("Fe3C network + pearlite", 22, "#D2B4DE", HEAVY).next_to(mh, DOWN, buff=0.15)
        hy = VGroup(MathTex(r"W_p = \frac{6.70 - 1.0}{6.70 - 0.76} = 0.96", font_size=40),
                    MathTex(r"W_{\mathrm{Fe_3C}'} = 0.04", font_size=40)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 1.5)
        hy[0][0][:2].set_color(GOLD)
        hh2 = VGroup(chip("HYPEREUTECTOID", "#5DADE2", 20), T("more than 0.76 % C", 24, WHITE, HEAVY)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.4 + UP * 2.55)
        with self.say("hyper") as t:
            self.clear()
            self.add(zd3)
            self.play(FadeIn(zd3), FadeIn(hh2), run_time=0.7)
            self.play(Create(path3), FadeIn(c3l), FadeIn(p3), run_time=0.7)
            self.at(t, 0.25)
            self.play(FadeIn(mh), FadeIn(mhl), run_time=0.9)
            self.at(t, 0.6)
            self.play(Create(tie3), FadeIn(to67), run_time=0.7)
            self.play(Write(hy[0]), run_time=1.2)
            self.at(t, 0.85)
            self.play(Write(hy[1]), run_time=0.8)

        # ---- 5. properties and steel classes -------------------------------------------------------------------------------
        pa = Axes(x_range=[0, 1.4, 0.2], y_range=[0, 1, 0.25], x_length=6.4, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 1.8 + DOWN * 0.1)
        pxt = VGroup(*[T(f"{v:g}", 20, GREY_A).next_to(pa.c2p(v, 0), DOWN, buff=0.1) for v in (0, 0.4, 0.8, 1.2)])
        pxl = T("wt% C", 22, GREY_A, BOLD).next_to(pxt, DOWN, buff=0.1)
        hard = pa.plot(lambda x: 0.12 + 0.75 * (1 - np.exp(-x / 0.55)), x_range=[0, 1.4], color=RED_M, stroke_width=6)
        duct = pa.plot(lambda x: 0.85 * np.exp(-x / 0.45) + 0.05, x_range=[0, 1.4], color=L_COL, stroke_width=6)
        hl = T("strength, hardness", 24, RED_M, HEAVY).next_to(pa.c2p(1.4, 0.82), UP, buff=0.12).shift(LEFT * 0.9)
        dl = T("ductility, toughness", 24, L_COL, HEAVY).next_to(pa.c2p(0.45, 0.5), RIGHT, buff=0.1)
        sch = T("schematic trend (slowly cooled steels)", 20, GREY_A, BOLD).next_to(pa, UP, buff=0.3)
        why = VGroup(T("more carbon", 26, WHITE, HEAVY), T("→ more pearlite", 24, GOLD, BOLD), T("→ more Fe3C", 24, "#D2B4DE", BOLD),
                     T("→ harder, less ductile", 24, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.7 + UP * 0.2)
        with self.say("props") as t:
            self.clear()
            self.set_chapter(5, "Carbon content and properties")
            self.play(Create(pa), FadeIn(pxt), FadeIn(pxl), FadeIn(sch), run_time=0.8)
            self.play(FadeIn(why[0]), FadeIn(why[1]), run_time=0.6)
            self.play(FadeIn(why[2]), run_time=0.4)
            self.at(t, 0.4)
            self.play(Create(hard), FadeIn(hl), run_time=1.0)
            self.at(t, 0.62)
            self.play(Create(duct), FadeIn(dl), run_time=1.0)
            self.play(FadeIn(why[3]), run_time=0.5)

        cl = self.table(["class", "wt% C", "character", "examples"],
                        [["low-carbon steel", "below 0.25", "soft, ductile, weldable", "car bodies, beams, paperclips"],
                         ["medium-carbon", "0.25–0.60", "strong + tough", "gears, shafts, rails"],
                         ["high-carbon", "0.60–1.4", "hard, wear-resistant", "knives, springs, files"],
                         ["cast iron", "above 2.14", "castable, brittle", "engine blocks, pans"]], [3.2, 2.2, 3.5, 3.9], size=24).move_to(UP * 0.35)
        aisi = VGroup(T("AISI", 24, GREY_A, HEAVY), T("10", 34, WHITE, HEAVY), T("40", 34, GOLD, HEAVY)).arrange(RIGHT, buff=0.12)
        aisn = T("10 = plain carbon,  40 = 0.40 wt% C", 24, WHITE, BOLD)
        aisr = VGroup(aisi, aisn).arrange(RIGHT, buff=0.5).move_to(DOWN * 2.05)
        with self.say("classes") as t:
            self.clear()
            self.play(FadeIn(cl[0]), Create(cl[1]), run_time=0.6)
            for k, f in enumerate((0.02, 0.28, 0.45, 0.62)):
                self.at(t, f)
                self.play(FadeIn(cl[2 + k], shift=RIGHT * 0.2), run_time=0.5)
            self.at(t, 0.72)
            self.play(FadeIn(aisr), run_time=0.7)

        warn = VGroup(chip("EQUILIBRIUM ONLY", RED_M, 24), T("the diagram assumes SLOW cooling", 30, WHITE, HEAVY),
                      T("quench austenite → carbon trapped → martensite (very hard)", 26, GREY_A, BOLD),
                      VGroup(T("next:", 26, GREY_A, BOLD), chip("LECTURE 09: HEAT TREATMENT", GOLD, 22)).arrange(RIGHT, buff=0.25)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        with self.say("neq") as t:
            self.clear()
            self.play(FadeIn(warn[0]), FadeIn(warn[1]), run_time=0.7)
            self.at(t, 0.35)
            self.play(FadeIn(warn[2]), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(warn[3]), run_time=0.5)

        # ---- check yourself -------------------------------------------------------------------------------------------------
        qc = self.check_card("Cast iron (3–4 % C) is poured into moulds.\nWhy is it easier to cast than steel?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(6, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(T("near the eutectic (4.30 % C, 1147 °C)", 32, GOLD, HEAVY),
                     T("liquid down to ≈ 1150 °C   vs   ≈ 1500 °C for low-carbon steel", 28, WHITE, BOLD),
                     T("≈ 350 °C cooler, and it flows well into moulds", 28, WHITE, BOLD),
                     T("the eutectic idea again, just like solder", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.7)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(ans[1]), run_time=0.6)
            self.at(t, 0.6)
            self.play(FadeIn(ans[2]), run_time=0.6)
            self.at(t, 0.85)
            self.play(FadeIn(ans[3]), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        sm = self.table(["idea", "key fact"],
                        [["α ferrite / γ austenite", "BCC below 912 °C / FCC above"], ["carbon solubility", "α 0.022 %,  γ 2.14 %"],
                         ["cementite Fe3C", "6.70 % C, hard and brittle"], ["eutectoid (727 °C, 0.76 % C)", "γ → pearlite (α + Fe3C)"],
                         ["below 0.76 % C", "proeutectoid α + pearlite"], ["above 0.76 % C", "proeutectoid Fe3C + pearlite"],
                         ["more carbon", "harder, less ductile"]], [5.2, 6.4], size=26).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), Create(sm[1]), run_time=0.6)
            for r in sm[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.11, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 8{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

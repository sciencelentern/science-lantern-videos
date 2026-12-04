"""Metallurgy & Materials Science, Lecture 09: Heat Treatment (16:9, narrated).

    cd manim/lectures
    manim L09_heat_treatment.py L09HeatTreatment
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-09_heat-treatment_EN_16x9.mp4 \
        --clips media/videos/L09_heat_treatment/1080p30/L09HeatTreatment.mp4 --srt media/videos/L09_heat_treatment/1080p30/L09HeatTreatment.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Facts (Callister ch. 10-11; ASTM A255 for the Jominy test):
  A1 = 727 C (eutectoid line); A3 = alpha+gamma / gamma boundary (hypo); Acm = gamma / gamma+Fe3C boundary (hyper)
  full anneal: ~50 C above A3 (hypo) or A1 (hyper), furnace cool -> coarse pearlite
  normalizing: ~55 C above A3 (hypo) or Acm (hyper), air cool -> fine pearlite, refined grains
  spheroidizing: just below A1, 15-25 h -> spheroidite (softest, most machinable)
  hardening: austenitize, quench -> martensite (diffusionless, BCT, supersaturated in C)
  tempering: 250-650 C -> tempered martensite (fine Fe3C in ferrite): tougher, a little softer
  Jominy: 100 mm x 25 mm bar, water jet on one end; hardness vs distance from the quenched end
  carburizing ~900-950 C in a carbon-rich atmosphere (diffusion, lecture 4)
"""
from met_kit import *
from phase_diag import FeC, G_COL, F_COL, C_COL, L_COL
from L08_iron_carbon import plates, FER, CEM

MART = "#AEB6BF"


def ht_micro(c, r=1.3, kind="coarse"):
    """Schematic micrographs: coarse / fine pearlite, martensite, tempered martensite, spheroidite."""
    P = lambda x, y: c + np.array([x, y, 0])
    frame = Circle(r, stroke_color=WHITE, stroke_width=3).move_to(c)
    disk = Circle(r).move_to(c)
    inner = VGroup()
    rng = np.random.default_rng(7)
    if kind in ("coarse", "fine"):
        inner.add(plates(c, 2.6 * r, 2.6 * r, 11 if kind == "coarse" else 33, 0.55, FER, CEM))
    elif kind == "martensite":
        inner.add(Circle(r, fill_color="#5D6D7E", fill_opacity=1, stroke_width=0).move_to(c))
        for _ in range(46):
            x, y = rng.uniform(-0.8, 0.8, 2) * r
            if x * x + y * y > (0.62 * r) ** 2:
                continue
            a = rng.choice([0.3, 1.35, 2.4]) + rng.uniform(-0.1, 0.1)
            L = rng.uniform(0.25, 0.6) * r
            d = np.array([np.cos(a), np.sin(a), 0]) * L / 2
            inner.add(Line(P(x, y) - d, P(x, y) + d, stroke_color=MART, stroke_width=5))
    elif kind in ("tempered", "spheroidite"):
        inner.add(Circle(r, fill_color=FER, fill_opacity=1, stroke_width=0).move_to(c))
        n, rr = (110, 0.035) if kind == "tempered" else (26, 0.11)
        for _ in range(n):
            x, y = rng.uniform(-0.9, 0.9, 2) * r
            if x * x + y * y < (0.9 * r) ** 2:
                inner.add(Dot(P(x, y), radius=rr * r / 1.3 * 1.3, color=CEM))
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
    "intro": "A blacksmith heats a steel blade until it glows orange, then plunges it into water. Out comes a blade so hard "
             "it can scratch glass, but it could snap like glass, too. So the smith warms it again, gently. Same steel, "
             "same carbon. Only the heating and cooling changed. Welcome to lecture nine: heat treatment.",
    "roadmap": "We know what's inside a steel at equilibrium. Now we learn how to control it with temperature and time.",
    "objectives": "By the end, you'll be able to: find the critical temperatures A one, A three and A c m; describe "
                  "annealing, normalizing and spheroidizing; explain quenching and martensite; explain why we temper; read a "
                  "Jominy hardenability curve; and describe surface hardening.",
    "why": "Why heat-treat? Because one steel can have many microstructures. Coarse pearlite is soft. Fine pearlite is "
           "stronger. Martensite is the hardest of all. Tempered martensite is hard and tough. And spheroidite is the "
           "softest and easiest to machine. Heat treatment chooses which one we get.",
    "temps": "Every recipe starts from the iron-carbon diagram. A one is the eutectoid line, seven twenty-seven degrees. A "
             "three is the line above which a hypoeutectoid steel is fully austenite. And A c m is the matching line for "
             "hypereutectoid steels. To change the microstructure, we usually heat into austenite first. That's called "
             "austenitizing.",
    "anneal": "The annealing family. Full annealing: heat about fifty degrees above A three, then cool slowly, inside the "
              "switched-off furnace. Result: coarse pearlite, soft and ductile. Normalizing: heat a bit higher, then cool "
              "in still air. Faster cooling gives fine pearlite and smaller grains: stronger and more uniform.",
    "anneal2": "Spheroidizing: hold just below A one for fifteen to twenty-five hours. The cementite plates round up into "
               "small spheres: spheroidite, the softest steel, easy to machine and to form. And a process anneal, below A "
               "one, simply relieves stresses or restores ductility after cold work.",
    "quench": "Now the dramatic one. Austenitize, then quench: plunge into water or oil. Carbon atoms need time to diffuse "
              "out and form cementite. There is no time. So the FCC austenite shears into a new structure, with the "
              "carbon trapped inside. This is martensite: body-centred tetragonal, a stretched BCC cell. It forms without "
              "diffusion, almost at the speed of sound.",
    "mart": "Martensite is very hard and very brittle, and full of internal stress. Water quenches harder, but risks "
            "distortion and cracking. Oil is gentler. Air is gentlest. The mechanism and its timing are lecture ten: "
            "phase transformations.",
    "temper": "As-quenched martensite is too brittle to use. So we temper: reheat to between two hundred fifty and six "
              "hundred fifty degrees. Carbon can now move a little, and tiny cementite particles form in a ferrite "
              "matrix: tempered martensite. We lose a little hardness and gain a lot of toughness. Higher tempering "
              "temperature: softer, tougher. This quench and temper is the classic recipe for tools, springs and shafts.",
    "jominy": "But can we make martensite all the way through a thick part? The core of a big shaft cools slowly, even in "
              "water. Hardenability measures how easily a steel forms martensite deep inside. We test it with the Jominy "
              "end-quench: a hundred millimetre bar is austenitized, and one end is sprayed with water. Then hardness is "
              "measured along the bar.",
    "jominy2": "A plain carbon steel, like ten-forty, is hard only near the quenched end: low hardenability. An alloy steel, "
               "like forty-three forty, with nickel, chromium and molybdenum, stays hard far along the bar: high "
               "hardenability. Careful: hardenability is not hardness. It's how deep the hardness goes.",
    "surface": "Sometimes we want a hard skin and a tough core, like a gear tooth. Carburizing does it: heat a low-carbon "
               "steel to about nine hundred to nine hundred fifty degrees in a carbon-rich gas. Carbon diffuses in, just "
               "like in lecture four. Then quench and temper: the high-carbon case becomes hard martensite, the core stays "
               "tough. Nitriding and induction hardening are other ways to harden only the surface.",
    "check_q": "Check yourself. A knife maker quenches a blade, and it's harder than ever. Why not stop there? Why temper it "
               "and lose some of that hardness? Pause and think.",
    "check_a": "Because as-quenched martensite is brittle and full of internal stress. Drop the knife, or twist it, and it "
               "can chip or snap. Tempering trades a little hardness for a lot of toughness. A blade that bends a little "
               "is better than one that breaks.",
    "summary": "Let's summarise. Critical temperatures: A one, A three, A c m. Slow furnace cooling, full anneal: coarse "
               "pearlite. Air cooling, normalizing: fine pearlite. Long hold below A one: spheroidite. Quench: martensite, "
               "hard and brittle. Temper: tough tempered martensite. Hardenability, measured by Jominy, tells how deep "
               "martensite forms. And carburizing gives a hard case on a tough core.",
    "next": "Next, two step-by-step workshops: heat-treatment temperatures from the diagram, and tempering and martensite-start "
            "calculations. Then lecture ten: phase transformations. This is The Science Lantern.",
}
CAPS = {
    "temps": "A1 = 727 °C (eutectoid).  A3: α+γ / γ boundary (hypo).  Acm: γ / γ+Fe3C boundary (hyper).",
    "anneal": "Full anneal: about 50 °C above A3, furnace cool → coarse pearlite.  Normalize: above A3, air cool → fine pearlite.",
    "anneal2": "Spheroidize: just below A1, 15–25 h → spheroidite.  Process anneal: below A1.",
    "temper": "Tempering: 250–650 °C → tempered martensite (fine Fe3C in ferrite).",
    "jominy": "Jominy end-quench (ASTM A255): 100 mm bar, water jet on one end, hardness vs distance.",
    "surface": "Carburizing: about 900–950 °C in a carbon-rich gas, then quench and temper.",
}


class L09HeatTreatment(MetLecture):
    NUM, TITLE, SUBTITLE = 9, "Heat Treatment", "same steel, many personalities"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 10-11",
               "G. Krauss, Steels: Processing, Structure, and Performance, 2nd ed., ASM International (2015)",
               "ASTM A255, Standard Test Methods for Determining Hardenability of Steel (Jominy end-quench)",
               "ASM Handbook Vol. 4, Heat Treating, ASM International (1991)",
               "Diagrams, curves and micrographs drawn schematically"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def tt_axes(self, c, w=6.2, h=3.8):
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 1000, 100], x_length=w, y_length=h, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(c)
        xl = T("time", 20, GREY_A, BOLD).next_to(ax.x_axis, DOWN, buff=0.12)
        yl = T("T (°C)", 20, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.1)
        a1 = DashedLine(ax.c2p(0, 727), ax.c2p(10, 727), stroke_color=GOLD, stroke_width=2)
        a1l = T("A1 727 °C", 18, GOLD, BOLD).next_to(ax.c2p(10, 727), UP, buff=0.06).shift(LEFT * 0.55)
        return ax, VGroup(ax, xl, yl, a1, a1l)

    def construct(self):
        self.setup_lecture()

        # ---- intro: blacksmith quench --------------------------------------------------------------------------------
        blade = Polygon(LEFT * 2.2 + UP * 0.15, RIGHT * 1.4 + UP * 0.15, RIGHT * 2.0 + DOWN * 0.15, LEFT * 2.2 + DOWN * 0.15,
                        fill_color="#E67E22", fill_opacity=1, stroke_color=WHITE, stroke_width=2)
        handle = RoundedRectangle(width=1.3, height=0.42, corner_radius=0.12, fill_color="#784212", fill_opacity=1, stroke_width=0).next_to(blade, LEFT, buff=0)
        knife = VGroup(handle, blade).move_to(UP * 1.2)
        tank = VGroup(Line(LEFT * 2.2 + UP * 0.2, LEFT * 2.0 + DOWN * 1.9), Line(LEFT * 2.0 + DOWN * 1.9, RIGHT * 2.0 + DOWN * 1.9),
                      Line(RIGHT * 2.0 + DOWN * 1.9, RIGHT * 2.2 + UP * 0.2)).set_stroke(WHITE, 5).move_to(DOWN * 1.0)
        water = Polygon(LEFT * 2.15 + DOWN * 0.15, LEFT * 2.0 + DOWN * 1.9, RIGHT * 2.0 + DOWN * 1.9, RIGHT * 2.15 + DOWN * 0.15,
                        fill_color=L_COL, fill_opacity=0.4, stroke_width=0).move_to(tank.get_center() + DOWN * 0.1)
        steam = VGroup(*[Arc(0.25, -PI / 2, PI, stroke_color=GREY_B, stroke_width=4).move_to(UP * 0.3 + RIGHT * x) for x in (-1.0, 0, 1.0)])
        lbl = VGroup(T("glowing hot", 30, "#E67E22", HEAVY), T("quench → very hard, but brittle", 30, WHITE, HEAVY),
                     T("warm again → tough", 30, GOLD, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        fitw(lbl, 4.9).move_to(RIGHT * 4.2 + UP * 0.6)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(FadeIn(knife), Create(tank), FadeIn(water), FadeIn(lbl[0]), run_time=0.9)
            self.at(t, 0.22)
            self.play(knife.animate.move_to(DOWN * 1.1).rotate(-PI / 2), run_time=0.9)
            self.play(blade.animate.set_fill(GREY_B), FadeIn(steam, shift=UP * 0.4), FadeIn(lbl[1]), run_time=0.9)
            self.at(t, 0.55)
            self.play(FadeIn(lbl[2]), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeOut(VGroup(knife, tank, water, steam, lbl)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][8], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["find the critical temperatures A1, A3, Acm",
                              "describe annealing, normalizing, spheroidizing",
                              "explain quenching and martensite",
                              "explain tempering and its trade-off",
                              "read a Jominy curve; describe surface hardening"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. why heat-treat: one steel, five microstructures ---------------------------------------------------------
        kinds = [("coarse", "coarse pearlite", "soft"), ("fine", "fine pearlite", "stronger"), ("martensite", "martensite", "hardest, brittle"),
                 ("tempered", "tempered martensite", "hard + tough"), ("spheroidite", "spheroidite", "softest")]
        gal = VGroup()
        for k, name, prop in kinds:
            m = ht_micro(ORIGIN, 1.0, k)
            gal.add(VGroup(m, T(name, 20, WHITE, HEAVY).next_to(m, DOWN, buff=0.18), T(prop, 18, GOLD, BOLD)))
            gal[-1][2].next_to(gal[-1][1], DOWN, buff=0.08)
        gal.arrange(RIGHT, buff=0.38).move_to(DOWN * 0.1)
        fitw(gal, 12.8)
        hd = T("same 0.76 % C steel, different heat treatments", 26, GREY_A, BOLD).move_to(UP * 2.2)
        with self.say("why") as t:
            self.clear()
            self.set_chapter(1, "One steel, many microstructures")
            self.play(FadeIn(hd), run_time=0.5)
            for k, f in enumerate((0.15, 0.28, 0.42, 0.6, 0.78)):
                self.at(t, f)
                self.play(FadeIn(gal[k], shift=UP * 0.2), run_time=0.6)

        # ---- 2. critical temperatures ----------------------------------------------------------------------------------
        zd = FeC(c=LEFT * 2.2 + UP * 0.05, w=6.8, h=4.1, full=False)
        a1 = Line(zd.p(0.022, 727), zd.p(2.2, 727), stroke_color=GOLD, stroke_width=8)
        a3 = Line(zd.p(0, 912), zd.p(0.76, 727), stroke_color="#5DADE2", stroke_width=8)
        acm = Line(zd.p(0.76, 727), zd.p(1.985, 1100), stroke_color="#58D68D", stroke_width=8)
        a1l = T("A1", 28, GOLD, HEAVY).next_to(zd.p(2.2, 727), RIGHT, buff=0.12)
        a3l = T("A3", 28, "#5DADE2", HEAVY).next_to(zd.p(0.3, 839), LEFT, buff=0.05).shift(DOWN * 0.05 + RIGHT * 0.05)
        acml = T("Acm", 28, "#58D68D", HEAVY).next_to(zd.p(1.6, 983), RIGHT, buff=0.15)
        aus = VGroup(T("austenitize:", 28, G_COL, HEAVY), T("heat into the γ field first", 24, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 4.6 + UP * 1.6)
        with self.say("temps") as t:
            self.clear()
            self.set_chapter(2, "Critical temperatures")
            self.play(FadeIn(zd), run_time=0.8)
            self.at(t, 0.08)
            self.play(Create(a1), FadeIn(a1l), run_time=0.7)
            self.at(t, 0.28)
            self.play(Create(a3), FadeIn(a3l), run_time=0.7)
            self.at(t, 0.5)
            self.play(Create(acm), FadeIn(acml), run_time=0.7)
            self.at(t, 0.72)
            self.play(FadeIn(aus), Indicate(zd.Greg, color=G_COL), run_time=1.0)

        # ---- 3. annealing family -----------------------------------------------------------------------------------------
        ax, axg = self.tt_axes(LEFT * 2.6 + DOWN * 0.1)
        full = ax.plot(lambda x: 860 if x < 1.5 else 860 - 820 * (1 - np.exp(-(x - 1.5) / 3.2)), x_range=[0.3, 10], color="#E59866", stroke_width=6, use_smoothing=False)
        norm = ax.plot(lambda x: 880 if x < 1.5 else 880 - 840 * (1 - np.exp(-(x - 1.5) / 0.9)), x_range=[0.3, 10], color="#5DADE2", stroke_width=6, use_smoothing=False)
        fl = T("full anneal: furnace cool", 22, "#E59866", HEAVY).move_to(ax.c2p(6.3, 950))
        nl = T("normalize: air cool", 22, "#5DADE2", HEAVY).next_to(fl, DOWN, buff=0.15).align_to(fl, LEFT)
        m_c = ht_micro(RIGHT * 2.7 + UP * 0.9, 0.95, "coarse")
        m_f = ht_micro(RIGHT * 2.7 + DOWN * 1.35, 0.95, "fine")
        m_cl = VGroup(T("coarse pearlite", 22, "#E59866", HEAVY), T("soft, ductile", 20, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(m_c, RIGHT, buff=0.25)
        m_fl = VGroup(T("fine pearlite", 22, "#5DADE2", HEAVY), T("stronger, finer grains", 20, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(m_f, RIGHT, buff=0.25)
        with self.say("anneal") as t:
            self.clear()
            self.set_chapter(3, "Annealing and normalizing")
            self.play(FadeIn(axg), run_time=0.7)
            self.at(t, 0.1)
            self.play(Create(full), FadeIn(fl), run_time=1.4)
            self.at(t, 0.4)
            self.play(FadeIn(m_c), FadeIn(m_cl), run_time=0.7)
            self.at(t, 0.6)
            self.play(Create(norm), FadeIn(nl), run_time=1.2)
            self.at(t, 0.8)
            self.play(FadeIn(m_f), FadeIn(m_fl), run_time=0.7)

        ax2, axg2 = self.tt_axes(LEFT * 2.6 + DOWN * 0.1)
        sph = ax2.plot(lambda x: 700 if x < 8.5 else 700 - 300 * (x - 8.5), x_range=[0.3, 9.8], color="#BB8FCE", stroke_width=6)
        sphl = T("spheroidize: 15–25 h just below A1", 22, "#BB8FCE", HEAVY).next_to(ax2.c2p(4.5, 700), DOWN, buff=0.4)
        m_s = ht_micro(RIGHT * 3.9 + UP * 0.6, 1.2, "spheroidite")
        m_sl = VGroup(T("spheroidite", 24, "#BB8FCE", HEAVY), T("softest, most machinable", 20, WHITE, BOLD)).arrange(DOWN, buff=0.08).next_to(m_s, DOWN, buff=0.2)
        pa = T("process anneal (below A1): relieve stress after cold work", 22, GREY_A, BOLD).move_to(DOWN * 2.45)
        with self.say("anneal2") as t:
            self.clear()
            self.play(FadeIn(axg2), run_time=0.6)
            self.play(Create(sph), FadeIn(sphl), run_time=1.4)
            self.at(t, 0.3)
            self.play(FadeIn(m_s), FadeIn(m_sl), run_time=0.8)
            self.at(t, 0.72)
            self.play(FadeIn(pa), run_time=0.6)

        # ---- 4. quenching and martensite -----------------------------------------------------------------------------------
        ax3, axg3 = self.tt_axes(LEFT * 3.4 + DOWN * 0.1, w=5.2)
        q = ax3.plot(lambda x: 860 if x < 1.5 else max(25, 860 - 2600 * (x - 1.5)), x_range=[0.3, 10], color="#EC7063", stroke_width=6)
        ql = T("quench", 24, "#EC7063", HEAVY).next_to(ax3.c2p(1.8, 450), RIGHT, buff=0.15)
        # FCC -> BCT cells
        def cell(c, w, h, col):
            sq = Rectangle(width=w, height=h, stroke_color=col, stroke_width=5).move_to(c)
            ats = VGroup(*[Dot(sq.get_corner(d), radius=0.1, color=col) for d in (UL, UR, DL, DR)])
            return VGroup(sq, ats)
        fcc = cell(RIGHT * 1.6 + UP * 0.6, 1.4, 1.4, G_COL)
        fcc.add(*[Dot(fcc[0].get_center() + d, radius=0.1, color=G_COL) for d in (UP * 0.7, DOWN * 0.7, LEFT * 0.7, RIGHT * 0.7)])
        bct = cell(RIGHT * 4.6 + UP * 0.6, 1.1, 1.5, MART)
        bct.add(Dot(bct[0].get_center(), radius=0.1, color=MART), Dot(bct[0].get_center() + UP * 0.75, radius=0.07, color=RED_M))
        ar = Arrow(RIGHT * 2.5 + UP * 0.6, RIGHT * 3.8 + UP * 0.6, color=WHITE, stroke_width=5, buff=0)
        fl_ = T("γ (FCC)", 22, G_COL, HEAVY).next_to(fcc, DOWN, buff=0.2)
        bl_ = T("martensite (BCT)", 22, MART, HEAVY).next_to(bct, DOWN, buff=0.2)
        cl_ = T("C trapped", 18, RED_M, BOLD).next_to(bct, UP, buff=0.15)
        nd = T("no diffusion: atoms shift together", 22, WHITE, BOLD).move_to(RIGHT * 3.1 + DOWN * 1.35)
        with self.say("quench") as t:
            self.clear()
            self.set_chapter(4, "Quenching: martensite")
            self.play(FadeIn(axg3), run_time=0.6)
            self.play(Create(q), FadeIn(ql), run_time=1.0)
            self.at(t, 0.25)
            self.play(FadeIn(fcc), FadeIn(fl_), run_time=0.6)
            self.at(t, 0.45)
            self.play(GrowArrow(ar), run_time=0.5)
            self.play(FadeIn(bct), FadeIn(bl_), FadeIn(cl_), run_time=0.8)
            self.at(t, 0.8)
            self.play(FadeIn(nd), run_time=0.6)

        mm = ht_micro(LEFT * 3.6 + DOWN * 0.2, 1.5, "martensite")
        mml = T("martensite needles (schematic)", 22, MART, HEAVY).next_to(mm, DOWN, buff=0.2)
        props = VGroup(T("very hard", 28, WHITE, HEAVY), T("very brittle", 28, "#EC7063", HEAVY), T("internal stresses", 28, GREY_A, HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 0.9 + UP * 1.0)
        media = self.table(["quench in", "severity"], [["water / brine", "fastest: risk of cracks"], ["oil", "gentler"], ["air", "gentlest"]],
                           [2.6, 3.6], size=22).move_to(RIGHT * 3.6 + DOWN * 1.2)
        with self.say("mart") as t:
            self.clear()
            self.play(FadeIn(mm), FadeIn(mml), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(p) for p in props], lag_ratio=0.3), run_time=1.0)
            self.at(t, 0.3)
            self.play(FadeIn(media[0]), Create(media[1]), FadeIn(media[2:]), run_time=0.9)

        # ---- 5. tempering --------------------------------------------------------------------------------------------------
        ax4, axg4 = self.tt_axes(LEFT * 3.2 + DOWN * 0.1, w=5.6)
        qt = ax4.plot(lambda x: 860 if x < 1.0 else (max(25, 860 - 2600 * (x - 1.0)) if x < 3 else (25 + 475 * (x - 3) if x < 4 else (500 if x < 8 else max(25, 500 - 400 * (x - 8))))),
                      x_range=[0.3, 10], color="#EC7063", stroke_width=6, use_smoothing=False)
        tband = Rectangle(width=ax4.c2p(10, 0)[0] - ax4.c2p(0, 0)[0], height=ax4.c2p(0, 650)[1] - ax4.c2p(0, 250)[1], fill_color=GOLD, fill_opacity=0.12, stroke_width=0)
        tband.move_to((ax4.c2p(0, 250) + ax4.c2p(10, 650)) / 2)
        tbl = T("tempering 250–650 °C", 20, GOLD, HEAVY).next_to(ax4.c2p(6, 600), UP, buff=0.05)
        ql2 = T("quench", 20, "#EC7063", HEAVY).next_to(ax4.c2p(1.45, 400), RIGHT, buff=0.1)
        tm = ht_micro(RIGHT * 3.6 + UP * 0.75, 1.15, "tempered")
        tml = T("tempered martensite: fine Fe3C in ferrite", 20, WHITE, HEAVY).next_to(tm, DOWN, buff=0.15)
        trade = VGroup(T("hardness ↓ a little", 24, "#EC7063", HEAVY), T("toughness ↑ a lot", 24, "#58D68D", HEAVY)).arrange(RIGHT, buff=0.5).move_to(RIGHT * 3.4 + DOWN * 1.75)
        with self.say("temper") as t:
            self.clear()
            self.set_chapter(5, "Tempering")
            self.play(FadeIn(axg4), FadeIn(tband), FadeIn(tbl), run_time=0.7)
            self.at(t, 0.1)
            self.play(Create(qt), FadeIn(ql2), run_time=1.8)
            self.at(t, 0.4)
            self.play(FadeIn(tm), FadeIn(tml), run_time=0.8)
            self.at(t, 0.58)
            self.play(FadeIn(trade), run_time=0.7)

        # ---- 6. hardenability: Jominy ------------------------------------------------------------------------------------------
        bar = Rectangle(width=0.7, height=3.6, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(LEFT * 4.8 + UP * 0.35)
        grad = VGroup(*[Rectangle(width=0.7, height=0.36, fill_color=interpolate_color(ManimColor(MART), ManimColor("#E59866"), k / 9), fill_opacity=0.9, stroke_width=0)
                        .move_to(bar.get_bottom() + UP * (0.18 + 0.36 * k)) for k in range(10)])
        jet = VGroup(*[Line(bar.get_bottom() + DOWN * 0.9 + RIGHT * dx, bar.get_bottom() + DOWN * 0.05 + RIGHT * dx * 0.3, stroke_color=L_COL, stroke_width=4) for dx in (-0.3, 0, 0.3)])
        jl = VGroup(T("Jominy bar", 24, WHITE, HEAVY), T("100 mm × 25 mm", 20, GREY_A, BOLD)).arrange(DOWN, buff=0.08).next_to(bar, RIGHT, buff=0.25).shift(UP * 1.2)
        wl = T("water jet", 20, L_COL, HEAVY).next_to(jet, RIGHT, buff=0.15)
        hq = T("hardenability = how DEEP martensite forms", 26, GOLD, HEAVY).move_to(RIGHT * 2.2 + UP * 1.5)
        with self.say("jominy") as t:
            self.clear()
            self.set_chapter(6, "Hardenability: the Jominy test")
            self.at(t, 0.2)
            self.play(FadeIn(hq), run_time=0.7)
            self.at(t, 0.55)
            self.play(FadeIn(bar), FadeIn(jl), run_time=0.7)
            self.at(t, 0.72)
            self.play(Create(jet), FadeIn(wl), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(g) for g in grad], lag_ratio=0.1), run_time=1.0)

        jx = Axes(x_range=[0, 50, 10], y_range=[20, 60, 10], x_length=6.0, y_length=3.0, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(RIGHT * 2.3 + DOWN * 0.85)
        jxt = VGroup(*[T(str(v), 18, GREY_A).next_to(jx.c2p(v, 20), DOWN, buff=0.08) for v in (0, 10, 20, 30, 40, 50)])
        jxl = T("distance from quenched end (mm)", 18, GREY_A, BOLD).next_to(jxt, DOWN, buff=0.08)
        jyl = T("hardness (HRC)", 18, GREY_A, BOLD).next_to(jx.y_axis, UP, buff=0.08)
        c1040 = jx.plot(lambda d: 22 + 33 * np.exp(-d / 4.0), x_range=[0, 50], color="#EC7063", stroke_width=6)
        c4340 = jx.plot(lambda d: 57 - 0.14 * d, x_range=[0, 50], color="#58D68D", stroke_width=6)
        l1040 = T("1040: plain carbon", 20, "#EC7063", HEAVY).next_to(jx.c2p(12, 28), UR, buff=0.05)
        l4340 = T("4340: Ni-Cr-Mo alloy", 20, "#58D68D", HEAVY).next_to(jx.c2p(30, 53), UP, buff=0.12)
        jsch = T("schematic", 16, GREY_B, BOLD).next_to(jx.c2p(50, 20), UP, buff=0.05).shift(LEFT * 0.4)
        with self.say("jominy2") as t:
            self.play(FadeOut(hq), run_time=0.4)
            self.play(Create(jx), FadeIn(jxt), FadeIn(jxl), FadeIn(jyl), FadeIn(jsch), run_time=0.8)
            self.play(Create(c1040), FadeIn(l1040), run_time=1.2)
            self.at(t, 0.38)
            self.play(Create(c4340), FadeIn(l4340), run_time=1.2)
            self.at(t, 0.8)
            self.play(FadeIn(hq.copy().move_to(RIGHT * 2.3 + UP * 1.6)), run_time=0.6)

        # ---- 7. surface hardening ------------------------------------------------------------------------------------------
        gear_c = LEFT * 3.4 + DOWN * 0.15
        core = Circle(1.5, fill_color="#E59866", fill_opacity=0.5, stroke_width=0).move_to(gear_c)
        teeth = VGroup(*[Rectangle(width=0.5, height=0.55, fill_color="#E59866", fill_opacity=0.5, stroke_width=0).move_to(gear_c + UP * 1.7).rotate(a, about_point=gear_c)
                         for a in np.arange(0, TAU, TAU / 12)])
        gear = Union(core, *teeth, fill_color="#E59866", fill_opacity=0.5, stroke_color=MART, stroke_width=14)
        hole = Circle(0.45, fill_color="#0E1117", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(gear_c)
        cg = VGroup(T("hard case: high-C martensite", 22, MART, HEAVY), T("tough core: low-C steel", 22, "#E59866", HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(gear, DOWN, buff=0.25)
        dots = VGroup(*[Dot(gear_c + 2.6 * np.array([np.cos(a), np.sin(a), 0]), radius=0.06, color=GREY_A) for a in np.arange(0, TAU, TAU / 24)])
        steps = VGroup(T("carburizing", 30, GOLD, HEAVY), T("1. heat to ≈ 900–950 °C (austenite)", 24, WHITE, BOLD), T("2. carbon-rich gas: C diffuses in (lecture 4)", 24, WHITE, BOLD),
                       T("3. quench and temper", 24, WHITE, BOLD), T("also: nitriding, induction hardening", 22, GREY_A, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(RIGHT * 2.9 + UP * 0.35)
        with self.say("surface") as t:
            self.clear()
            self.set_chapter(7, "Surface hardening")
            self.play(FadeIn(gear), FadeIn(hole), run_time=0.8)
            self.at(t, 0.15)
            self.play(FadeIn(steps[0]), FadeIn(steps[1]), run_time=0.6)
            self.at(t, 0.32)
            self.play(FadeIn(steps[2]), LaggedStart(*[d.animate.move_to(gear_c + 1.75 * (d.get_center() - gear_c) / 2.6) for d in dots], lag_ratio=0.02), run_time=1.4)
            self.play(FadeOut(dots), run_time=0.3)
            self.at(t, 0.55)
            self.play(FadeIn(steps[3]), FadeIn(cg), run_time=0.7)
            self.at(t, 0.82)
            self.play(FadeIn(steps[4]), run_time=0.5)

        # ---- check yourself -------------------------------------------------------------------------------------------------
        qc = self.check_card("A blade is quenched and is harder than ever.\nWhy temper it and lose some hardness?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(8, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(T("as-quenched martensite is brittle + stressed", 32, GOLD, HEAVY),
                     T("drop it or twist it → it can chip or snap", 28, WHITE, BOLD),
                     T("tempering: a little hardness for a lot of toughness", 28, WHITE, BOLD),
                     T("a blade that bends a little beats one that breaks", 26, GREY_A, BOLD)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.7)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(ans[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(ans[2]), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(ans[3]), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        sm = self.table(["treatment", "how", "result"],
                        [["full anneal", "above A3, furnace cool", "coarse pearlite: soft"], ["normalize", "above A3, air cool", "fine pearlite: stronger"],
                         ["spheroidize", "just below A1, 15–25 h", "spheroidite: softest"], ["harden", "austenitize, quench", "martensite: hard, brittle"],
                         ["temper", "250–650 °C", "tempered martensite: tough"], ["carburize", "≈ 900–950 °C, C-rich gas", "hard case, tough core"]],
                        [3.0, 4.6, 4.8], size=24).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(9, "Summary")
            self.play(FadeIn(sm[0]), Create(sm[1]), run_time=0.6)
            for r in sm[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.12, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 9{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

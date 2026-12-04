"""Metallurgy & Materials Science, Lecture 12: Corrosion (16:9, narrated). Final lecture of the series.

    cd manim/lectures
    manim L12_corrosion.py L12Corrosion
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-12_corrosion_EN_16x9.mp4 \
        --clips media/videos/L12_corrosion/1080p30/L12Corrosion.mp4 \
        --srt media/videos/L12_corrosion/1080p30/L12Corrosion.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Facts and numbers (Callister ch. 17; checked with Python):
  global cost of corrosion ~ US$2.5 trillion per year, ~3.4 % of world GDP (NACE IMPACT study, 2016)
  the Statue of Liberty's copper skin (1886) turned green over a few decades (copper carbonate/sulfate patina)
  standard emf (V, 25 C, 1 M): Au3+/Au +1.420, Cu2+/Cu +0.340, H+/H2 0.000, Fe2+/Fe -0.440, Zn2+/Zn -0.763,
      Al3+/Al -1.662, Mg2+/Mg -2.363  (Callister Table 17.1);  Fe-Cu cell 0.780 V, Zn-Fe 0.323 V
  Evans water drop: anode at the centre (little O2), cathode at the rim (O2 + 2H2O + 4e- -> 4OH-)
  stainless steel: >= ~11 % Cr forms a thin passive Cr2O3 film
  Pilling-Bedworth ratios (Callister Table 17.3): Mg 0.81 (porous), Al 1.28, Ni 1.52 (protective), W 3.40 (spalls)
  zinc is anodic to steel (galvanizing protects even when scratched); tin is cathodic to steel in most outdoor conditions
"""
from met_kit import *

BG = "#0E1117"
FE, CU, ZN, RUST, WATER, OX = "#AEB6BF", "#D68910", "#85929E", "#A04000", "#5DADE2", "#58D68D"

N = {
    "intro": "When the Statue of Liberty was unveiled in eighteen eighty-six, it was the colour of a new penny: shiny copper. "
             "Over a few decades, it turned green. That's corrosion. Usually it's not so pretty: corrosion costs the world "
             "about two and a half trillion dollars a year. Welcome to the final lecture: corrosion.",
    "roadmap": "We've built strong, tough metals. In this last lecture, we protect them from their environment.",
    "objectives": "By the end, you'll be able to: explain corrosion as an electrochemical cell; use the emf and galvanic "
                  "series to predict which metal corrodes; recognise the main forms of corrosion; explain passivity and "
                  "protective oxides; and choose a way to prevent corrosion.",
    "cell": "Put a drop of salty water on clean steel. At the centre of the drop, where oxygen is scarce, iron atoms give up "
            "electrons and dissolve as iron ions. That's oxidation, at the anode.",
    "cell2": "The electrons travel through the metal to the rim of the drop, where oxygen is plentiful. There, oxygen and water "
             "take them, and make hydroxide. That's reduction, at the cathode. The iron and hydroxide ions meet, and form "
             "rust. Every corrosion cell needs four things: an anode, a cathode, a metal path for electrons, and an "
             "electrolyte.",
    "emf": "Which metal becomes the anode? The standard emf series ranks metals by their electrode potential, against "
           "hydrogen at zero. Gold and copper sit at the top: noble, cathodic. Iron, zinc, aluminium and magnesium sit lower: "
           "active, anodic.",
    "emf2": "Couple two metals, and the more negative one corrodes. Iron and copper: the cell voltage is zero point three four, "
            "minus minus zero point four four: zero point seven eight volts, and iron corrodes. Zinc and iron: zinc corrodes, "
            "and protects the iron.",
    "gal": "Real environments aren't one molar solutions. So engineers use the galvanic series, measured in seawater. "
           "Magnesium and zinc at the active end, then aluminium alloys, steels, brasses, and at the noble end, passive "
           "stainless steel, titanium and gold.",
    "gal2": "Area matters too. A small anode joined to a large cathode corrodes fast: all the current pours through a tiny "
            "area. Steel rivets in a copper plate: bad. Copper rivets in a steel plate: much safer.",
    "forms": "Corrosion takes many forms. Uniform attack, over the whole surface. Galvanic, between two metals. Crevice, in "
             "tight gaps. Pitting: small, deep holes. Intergranular, along grain boundaries. Selective leaching, like zinc "
             "removed from brass. Erosion-corrosion, in fast flowing fluids. And stress corrosion cracking, where stress and "
             "environment together grow cracks.",
    "forms2": "Pitting and stress corrosion are the most dangerous: little metal is lost, so they're hard to see, but the "
              "part can fail suddenly.",
    "pass": "Why doesn't stainless steel rust? With at least about eleven percent chromium, the surface forms a chromium "
            "oxide film, only a few nanometres thick. It's passive: it stops the reaction, and heals itself if scratched, "
            "as long as there's oxygen. Aluminium does the same.",
    "pass2": "Whether an oxide protects depends on its volume. The Pilling-Bedworth ratio compares the oxide volume to the "
             "metal it replaced. Below one, like magnesium, the oxide is porous. Between one and two, like aluminium and "
             "nickel, it protects. Far above two, like tungsten, it cracks and flakes off.",
    "prev": "How do we fight corrosion? Choose the right material. Coat it: paint, polymer, or a zinc layer, called "
            "galvanizing. Add inhibitors to the environment. Design it well: no crevices, no trapped water, no bad metal "
            "couples.",
    "prev2": "Or use cathodic protection: make the part the cathode. Bolt blocks of zinc or magnesium to a ship's hull, or bury "
             "magnesium anodes next to a pipeline. They corrode instead, sacrificially, and are replaced. Or apply a small "
             "current from a power supply: impressed current.",
    "check_q": "Check yourself. A zinc-coated bucket keeps protecting the steel even when it's scratched. A tin-coated steel "
               "can rusts quickly once it's scratched. Why the difference? Pause and think.",
    "check_a": "Zinc is more active than iron: at a scratch, zinc is the anode, and it corrodes to protect the steel. Tin is "
               "more noble than iron in most outdoor conditions: at a scratch, the exposed iron becomes a small anode next to "
               "a large tin cathode. It pits fast. Coatings must be chosen with the series in mind.",
    "summary": "Let's summarise. Corrosion is an electrochemical cell: anode, cathode, metal path and electrolyte. The emf and "
               "galvanic series tell you which metal corrodes. Small anodes and large cathodes are dangerous. Passive "
               "films protect stainless steel and aluminium. And we fight corrosion by material choice, coatings, "
               "inhibitors, design and cathodic protection.",
    "next": "Next, two last workshops: cell potentials, and corrosion rates with Faraday's law. And that completes our "
            "metallurgy series. Thank you for learning with us. This is The Science Lantern.",
}
CAPS = {
    "intro": "Global cost of corrosion: about US$2.5 trillion a year, about 3.4 % of world GDP (NACE IMPACT, 2016).",
    "cell": "Anode (oxidation): Fe → Fe²⁺ + 2e⁻.",
    "cell2": "Cathode (reduction): O₂ + 2H₂O + 4e⁻ → 4OH⁻.  Then Fe²⁺ + 2OH⁻ → Fe(OH)₂ → rust.",
    "emf2": "Fe–Cu cell: 0.340 − (−0.440) = 0.780 V, iron corrodes.  Zn–Fe: zinc corrodes.",
    "pass": "Stainless: at least about 11 % Cr → passive Cr₂O₃ film a few nm thick.",
    "pass2": "Pilling–Bedworth: Mg 0.81 (porous),  Al 1.28,  Ni 1.52 (protective),  W 3.40 (spalls).",
}


class L12Corrosion(MetLecture):
    NUM, TITLE, SUBTITLE = 12, "Corrosion", "why metals rust, and how we stop it"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 17, Tables 17.1-17.3",
               "M.G. Fontana, Corrosion Engineering, 3rd ed., McGraw-Hill (1986)",
               "NACE International, IMPACT: International Measures of Prevention, Application and Economics of Corrosion Technologies (2016)",
               "U.S. National Park Service, Statue of Liberty: the copper patina"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def construct(self):
        self.setup_lecture()

        # ---- intro: the copper that turned green ---------------------------------------------------------------------
        sheet = VGroup(*[Square(0.62, fill_color=CU, fill_opacity=1, stroke_color=BG, stroke_width=3) for _ in range(20)]).arrange_in_grid(4, 5, buff=0.04).move_to(LEFT * 3.2 + UP * 0.2)
        y1 = T("1886: shiny copper", 30, CU, HEAVY).next_to(sheet, DOWN, buff=0.35)
        y2 = T("a few decades later: green patina", 30, "#48C9B0", HEAVY).next_to(sheet, DOWN, buff=0.35)
        cost = VGroup(T("corrosion costs the world", 28, WHITE, BOLD), T("≈ US$2.5 trillion", 48, GOLD, HEAVY), T("every year  (≈ 3.4 % of world GDP)", 24, GREY_A, BOLD),
                      T("NACE IMPACT study, 2016", 18, GREY_B, BOLD)).arrange(DOWN, buff=0.22).move_to(RIGHT * 3.4 + UP * 0.2)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(s, scale=0.8) for s in sheet], lag_ratio=0.03), FadeIn(y1), run_time=1.0)
            self.at(t, 0.3)
            self.play(LaggedStart(*[s.animate.set_fill("#48C9B0") for s in sheet], lag_ratio=0.06), ReplacementTransform(y1, y2), run_time=2.2)
            self.at(t, 0.55)
            self.play(FadeIn(cost, shift=LEFT * 0.2), run_time=0.8)
            self.at(t, 0.85)
            self.play(FadeOut(VGroup(sheet, y2, cost)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][11], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["explain corrosion as an electrochemical cell",
                              "predict the anode with the emf and galvanic series",
                              "recognise the main forms of corrosion",
                              "explain passivity and protective oxides",
                              "choose a way to prevent corrosion"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. the corrosion cell: Evans drop ---------------------------------------------------------------------
        plate = Rectangle(width=10.0, height=0.9, fill_color=FE, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(DOWN * 1.2)
        drop = ArcBetweenPoints(plate.get_top() + LEFT * 3.4, plate.get_top() + RIGHT * 3.4, angle=-PI * 0.55)
        dropf = VMobject(fill_color=WATER, fill_opacity=0.35, stroke_color=WATER, stroke_width=3)
        dropf.set_points(drop.get_points())
        dropf.add_line_to(plate.get_top() + LEFT * 3.4)
        pl = T("steel", 24, BLACK, HEAVY).move_to(plate.get_center() + LEFT * 4.2)
        dl = T("salty water", 22, WATER, HEAVY).move_to(UP * 1.25 + LEFT * 3.8)
        an = VGroup(T("ANODE", 26, "#EC7063", HEAVY), MathTex(r"\text{Fe} \rightarrow \text{Fe}^{2+} + 2e^-", font_size=40)).arrange(DOWN, buff=0.12).move_to(plate.get_top() + UP * 0.85)
        ions = VGroup(*[MathTex(r"\text{Fe}^{2+}", font_size=26, color="#EC7063").move_to(plate.get_top() + np.array([x, 0.2, 0])) for x in (-0.6, 0.1, 0.7)])
        ca = VGroup(*[VGroup(T("CATHODE", 22, OX, HEAVY), MathTex(r"\text{O}_2 + 2\text{H}_2\text{O} + 4e^- \rightarrow 4\text{OH}^-", font_size=28)).arrange(DOWN, buff=0.08).move_to(plate.get_top() + np.array([s * 4.2, 1.0, 0])) for s in (-1, 1)])
        ca[0].shift(RIGHT * 0.3)
        ca[1].shift(LEFT * 0.3)
        e1 = Arrow(plate.get_center() + LEFT * 0.3, plate.get_center() + RIGHT * 2.9, buff=0, color=GOLD, stroke_width=5)
        e2 = Arrow(plate.get_center() + RIGHT * 0.3 + LEFT * 0.6, plate.get_center() + LEFT * 2.9, buff=0, color=GOLD, stroke_width=5)
        el = MathTex(r"e^-", font_size=36, color=BLACK).move_to(plate.get_center() + RIGHT * 1.4 + UP * 0.02)
        rust = VGroup(*[Dot(plate.get_top() + np.array([x, 0.08, 0]), radius=0.1, color=RUST) for x in (-2.4, -1.9, 1.9, 2.4, -1.5, 1.5)])
        four = VGroup(*[chip(s, c, 20) for s, c in (("anode", "#EC7063"), ("cathode", OX), ("metal path", GOLD), ("electrolyte", WATER))]).arrange(RIGHT, buff=0.25).move_to(UP * 2.4)
        with self.say("cell") as t:
            self.clear()
            self.set_chapter(1, "The corrosion cell")
            self.play(FadeIn(plate), FadeIn(pl), run_time=0.5)
            self.at(t, 0.1)
            self.play(FadeIn(dropf), FadeIn(dl), run_time=0.7)
            self.at(t, 0.35)
            self.play(FadeIn(an), run_time=0.6)
            self.at(t, 0.6)
            self.play(LaggedStart(*[FadeIn(i, shift=UP * 0.3) for i in ions], lag_ratio=0.3), run_time=1.0)
        with self.say("cell2") as t:
            self.play(GrowArrow(e1), GrowArrow(e2), FadeIn(el), run_time=0.8)
            self.at(t, 0.15)
            self.play(FadeIn(ca), run_time=0.7)
            self.at(t, 0.38)
            self.play(FadeIn(rust, scale=0.4), run_time=0.7)
            self.at(t, 0.55)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in four], lag_ratio=0.3), run_time=1.6)

        # ---- 2. emf series --------------------------------------------------------------------------------------------
        sc = NumberLine(x_range=[-2.5, 1.5, 0.5], length=5.0, rotation=PI / 2, color=GREY_B, include_ticks=True, tick_size=0.06).move_to(LEFT * 3.0 + DOWN * 0.45)
        data = [("Au", 1.420, GOLD), ("Cu", 0.340, CU), ("H₂ (reference)", 0.0, WHITE), ("Fe", -0.440, FE), ("Zn", -0.763, ZN), ("Al", -1.662, "#D5D8DC"), ("Mg", -2.363, "#F7DC6F")]
        marks = VGroup()
        for nm, v, c in data:
            p = sc.n2p(v)
            marks.add(VGroup(Dot(p, color=c, radius=0.09), T(nm, 24, c, HEAVY).next_to(p, RIGHT, buff=0.25), T(f"{v:+.3f} V" if v else "0.000 V", 22, GREY_A, BOLD).next_to(p, LEFT, buff=0.25)))
        top = VGroup(T("noble", 24, GOLD, HEAVY), T("cathodic", 20, GREY_A, BOLD)).arrange(DOWN, buff=0.05).next_to(sc.n2p(1.5), UP, buff=0.15)
        bot = VGroup(T("active", 24, "#EC7063", HEAVY), T("anodic", 20, GREY_A, BOLD)).arrange(DOWN, buff=0.05).next_to(sc.n2p(-2.5), DOWN, buff=0.12)
        rule = VGroup(T("the more negative metal corrodes", 28, GOLD, HEAVY),
                      MathTex(r"\text{Fe-Cu: } 0.340 - (-0.440) = 0.780\ \text{V}", font_size=40),
                      T("→ iron corrodes", 26, "#EC7063", HEAVY),
                      T("Zn–Fe: zinc corrodes, iron protected", 26, OX, HEAVY)).arrange(DOWN, buff=0.35)
        fitw(rule, 6.0).move_to(RIGHT * 3.7 + UP * 0.1)
        with self.say("emf") as t:
            self.clear()
            self.set_chapter(2, "The emf series")
            self.play(Create(sc), run_time=0.6)
            self.at(t, 0.2)
            self.play(FadeIn(marks[2]), run_time=0.5)
            self.at(t, 0.38)
            self.play(FadeIn(marks[0]), FadeIn(marks[1]), FadeIn(top), run_time=0.7)
            self.at(t, 0.62)
            self.play(LaggedStart(*[FadeIn(m) for m in marks[3:]], lag_ratio=0.3), FadeIn(bot), run_time=1.4)
        with self.say("emf2") as t:
            self.play(FadeIn(rule[0]), run_time=0.6)
            self.at(t, 0.2)
            self.play(Write(rule[1]), Indicate(marks[1], color=CU), Indicate(marks[3], color=FE), run_time=1.2)
            self.at(t, 0.62)
            self.play(FadeIn(rule[2]), run_time=0.5)
            self.at(t, 0.75)
            self.play(FadeIn(rule[3]), run_time=0.5)

        # ---- 3. galvanic series and area effect ---------------------------------------------------------------------------
        gs = ["magnesium", "zinc", "aluminium alloys", "carbon steel, cast iron", "brasses, copper", "nickel (passive)", "stainless steel (passive)", "titanium", "gold, graphite"]
        grad = Rectangle(width=0.5, height=4.6, stroke_width=0).set_fill(color=["#EC7063", GOLD], opacity=1).set_sheen_direction(UP).move_to(LEFT * 5.2 + DOWN * 0.4)
        glist = VGroup(*[T(s, 24, WHITE, BOLD) for s in gs[::-1]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(grad, RIGHT, buff=0.35)
        gtop = T("noble (cathodic)", 22, GOLD, HEAVY).next_to(grad, UP, buff=0.1).align_to(grad, LEFT)
        gbot = T("active (anodic)", 22, "#EC7063", HEAVY).next_to(grad, DOWN, buff=0.1).align_to(grad, LEFT)
        gti = T("galvanic series in seawater", 24, GREY_A, BOLD).next_to(gtop, UP, buff=0.15).align_to(grad, LEFT)
        with self.say("gal") as t:
            self.clear()
            self.set_chapter(3, "The galvanic series")
            self.play(FadeIn(gti), FadeIn(grad), FadeIn(gtop), FadeIn(gbot), run_time=0.6)
            self.at(t, 0.3)
            self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.2) for g in glist[::-1]], lag_ratio=0.25), run_time=rt(t.duration * 0.55))

        def riveted(c, plate_col, rivet_col, good):
            pl_ = Rectangle(width=3.6, height=1.6, fill_color=plate_col, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(c)
            rv = VGroup(*[Circle(0.17, fill_color=rivet_col, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(c + np.array([x, y, 0])) for x in (-1.1, 0, 1.1) for y in (-0.4, 0.4)])
            return VGroup(pl_, rv)
        bad = riveted(RIGHT * 3.6 + UP * 1.0, CU, FE, False)
        good = riveted(RIGHT * 3.6 + DOWN * 1.35, FE, CU, True)
        badl = T("steel rivets, copper plate: BAD", 22, "#EC7063", HEAVY).next_to(bad, DOWN, buff=0.12)
        goodl = T("copper rivets, steel plate: safer", 22, OX, HEAVY).next_to(good, DOWN, buff=0.12)
        rule2 = T("small anode + large cathode = fast attack", 24, GOLD, HEAVY).next_to(bad, UP, buff=0.2)
        with self.say("gal2") as t:
            self.play(FadeIn(rule2), run_time=0.5)
            self.at(t, 0.35)
            self.play(FadeIn(bad), FadeIn(badl), run_time=0.6)
            self.play(bad[1].animate.set_fill(RUST), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(good), FadeIn(goodl), run_time=0.6)

        # ---- 4. forms of corrosion --------------------------------------------------------------------------------------------
        def tile(name, icon):
            box = RoundedRectangle(width=2.9, height=2.0, corner_radius=0.15, fill_color=PANEL, fill_opacity=1, stroke_color=GREY_C, stroke_width=2)
            icon.move_to(box.get_center() + UP * 0.25)
            lab = T(name, 20, WHITE, HEAVY).move_to(box.get_bottom() + UP * 0.3)
            fitw(lab, 2.7)
            return VGroup(box, icon, lab)

        def bar(w=2.2):
            return Rectangle(width=w, height=0.5, fill_color=FE, fill_opacity=1, stroke_width=0)
        i_uni = VGroup(bar(), Rectangle(width=2.2, height=0.12, fill_color=RUST, fill_opacity=1, stroke_width=0).shift(UP * 0.31))
        i_gal = VGroup(Rectangle(width=1.1, height=0.5, fill_color=ZN, fill_opacity=1, stroke_width=0).shift(LEFT * 0.55), Rectangle(width=1.1, height=0.5, fill_color=CU, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.55))
        i_cre = VGroup(bar(), Rectangle(width=1.4, height=0.18, fill_color=GREY_B, fill_opacity=1, stroke_width=0).shift(UP * 0.36 + RIGHT * 0.4), Dot(LEFT * 0.25 + UP * 0.28, radius=0.08, color=RUST))
        i_pit = VGroup(bar(), *[Polygon(np.array([x - 0.1, 0.25, 0]), np.array([x + 0.1, 0.25, 0]), np.array([x, 0.25 - d, 0]), fill_color=BG, fill_opacity=1, stroke_width=0) for x, d in ((-0.6, 0.35), (0.2, 0.42), (0.7, 0.25))])
        i_igc = VGroup(*[RegularPolygon(6, fill_color=FE, fill_opacity=1, stroke_color=RUST, stroke_width=4).scale(0.3).shift(np.array([x, y, 0])) for x, y in ((-0.5, 0), (0.0, 0.28), (0.5, 0), (0.0, -0.28))])
        i_sel = VGroup(Rectangle(width=2.2, height=0.5, fill_color="#F4D03F", fill_opacity=1, stroke_width=0), Rectangle(width=2.2, height=0.15, fill_color="#B9770E", fill_opacity=1, stroke_width=0).shift(UP * 0.18))
        i_ero = VGroup(bar(), *[Arrow(LEFT * 1.1 + UP * (0.5 + 0.12 * k), RIGHT * 1.1 + UP * (0.5 + 0.12 * k), buff=0, color=WATER, stroke_width=3, tip_length=0.12) for k in range(2)])
        i_scc = VGroup(bar(), VMobject(stroke_color=BG, stroke_width=4).set_points_as_corners([UP * 0.25, DOWN * 0.0 + RIGHT * 0.08, DOWN * 0.12 + LEFT * 0.05, DOWN * 0.22 + RIGHT * 0.1]),
                       Arrow(LEFT * 0.3, LEFT * 1.25, buff=0, color=GOLD, stroke_width=3, tip_length=0.12).shift(DOWN * 0.45), Arrow(RIGHT * 0.3, RIGHT * 1.25, buff=0, color=GOLD, stroke_width=3, tip_length=0.12).shift(DOWN * 0.45))
        tiles = VGroup(*[tile(n, i) for n, i in (("uniform", i_uni), ("galvanic", i_gal), ("crevice", i_cre), ("pitting", i_pit), ("intergranular", i_igc),
                                                  ("selective leaching", i_sel), ("erosion-corrosion", i_ero), ("stress corrosion cracking", i_scc))])
        tiles.arrange_in_grid(2, 4, buff=0.25).move_to(DOWN * 0.15)
        with self.say("forms") as t:
            self.clear()
            self.set_chapter(4, "Forms of corrosion")
            for k, f in enumerate((0.02, 0.12, 0.22, 0.32, 0.42, 0.55, 0.68, 0.8)):
                self.at(t, f)
                self.play(FadeIn(tiles[k], scale=0.9), run_time=0.5)
        with self.say("forms2") as t:
            self.play(tiles[3][0].animate.set_stroke("#EC7063", 5), tiles[7][0].animate.set_stroke("#EC7063", 5), run_time=0.7)
            self.play(Indicate(tiles[3], color="#EC7063", scale_factor=1.05), Indicate(tiles[7], color="#EC7063", scale_factor=1.05), run_time=1.0)

        # ---- 5. passivity and Pilling-Bedworth --------------------------------------------------------------------------
        blk = Rectangle(width=5.0, height=2.2, fill_color=FE, fill_opacity=1, stroke_width=0).move_to(LEFT * 3.2 + DOWN * 0.6)
        film = Rectangle(width=5.0, height=0.12, fill_color=OX, fill_opacity=1, stroke_width=0).next_to(blk, UP, buff=0)
        bl = T("stainless steel (≥ ≈ 11 % Cr)", 24, BLACK, HEAVY).move_to(blk)
        fl = T("Cr₂O₃ film, a few nm: passive", 24, OX, HEAVY).next_to(film, UP, buff=0.35)
        sc_ = VMobject(stroke_color=BG, stroke_width=8).set_points_as_corners([film.get_top() + LEFT * 0.4, film.get_bottom() + DOWN * 0.15, film.get_top() + RIGHT * 0.4])
        heal = T("scratch heals (needs oxygen)", 22, WHITE, BOLD).next_to(fl, UP, buff=0.2)
        with self.say("pass") as t:
            self.clear()
            self.set_chapter(5, "Passivity and oxide films")
            self.play(FadeIn(blk), FadeIn(bl), run_time=0.5)
            self.at(t, 0.2)
            self.play(GrowFromEdge(film, DOWN), FadeIn(fl), run_time=0.7)
            self.at(t, 0.55)
            self.play(Create(sc_), run_time=0.4)
            self.play(FadeOut(sc_), FadeIn(heal), run_time=0.8)

        pbx = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=5.0, y_length=3.6, tips=False, axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(RIGHT * 2.9 + DOWN * 0.2)
        pbd = [("Mg", 0.81, "#EC7063"), ("Al", 1.28, OX), ("Ni", 1.52, OX), ("W", 3.40, "#EC7063")]
        bars = VGroup()
        for k, (nm, v, c) in enumerate(pbd):
            b = Rectangle(width=0.7, height=pbx.c2p(0, v)[1] - pbx.c2p(0, 0)[1], fill_color=c, fill_opacity=0.9, stroke_width=0)
            b.move_to(pbx.c2p(0.6 + k * 0.95, 0), aligned_edge=DOWN)
            bars.add(VGroup(b, T(nm, 22, WHITE, HEAVY).next_to(b, DOWN, buff=0.1), T(f"{v:.2f}", 20, c, HEAVY).next_to(b, UP, buff=0.08)))
        band = Rectangle(width=5.0, height=pbx.c2p(0, 2)[1] - pbx.c2p(0, 1)[1], fill_color=OX, fill_opacity=0.12, stroke_width=0).move_to(pbx.c2p(2, 1.5))
        bandl = T("1–2: protective", 20, OX, HEAVY).next_to(band, RIGHT, buff=0.1)
        fitw(bandl, 1.4)
        pbt = VGroup(T("Pilling–Bedworth ratio", 24, GOLD, HEAVY), T("oxide volume / metal volume", 20, GREY_A, BOLD)).arrange(DOWN, buff=0.08).next_to(pbx, UP, buff=0.15)
        with self.say("pass2") as t:
            self.play(VGroup(blk, film, bl, fl, heal).animate.scale(0.75).move_to(LEFT * 3.8 + DOWN * 0.2), run_time=0.6)
            self.play(Create(pbx), FadeIn(pbt), FadeIn(band), FadeIn(bandl), run_time=0.7)
            for k, f in enumerate((0.3, 0.52, 0.6, 0.78)):
                self.at(t, f)
                self.play(GrowFromEdge(bars[k][0], DOWN), FadeIn(bars[k][1:]), run_time=0.5)

        # ---- 6. prevention ------------------------------------------------------------------------------------------------
        pv = VGroup(*[VGroup(T(a, 28, GOLD, HEAVY), T(b, 22, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1) for a, b in
                      (("material choice", "stainless, Ti, Al, polymers"), ("coatings", "paint, polymer, zinc (galvanizing)"),
                       ("inhibitors", "added to the water or coolant"), ("design", "no crevices, no trapped water, no bad couples"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(LEFT * 2.8 + DOWN * 0.1)
        hull = Polygon(RIGHT * 1.3 + UP * 0.5, RIGHT * 6.6 + UP * 0.5, RIGHT * 6.1 + DOWN * 0.9, RIGHT * 1.9 + DOWN * 0.9, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
        seaw = Rectangle(width=6.2, height=1.6, fill_color="#1B4F72", fill_opacity=0.7, stroke_width=0).move_to(RIGHT * 3.95 + DOWN * 1.0)
        anodes = VGroup(*[Rectangle(width=0.45, height=0.2, fill_color=ZN, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(RIGHT * x + DOWN * 0.98) for x in (2.8, 4.0, 5.2)])
        al_ = T("zinc anodes corrode instead", 22, ZN, HEAVY).next_to(seaw, DOWN, buff=0.15)
        cp = VGroup(T("cathodic protection", 28, GOLD, HEAVY), T("make the part the cathode", 22, WHITE, BOLD)).arrange(DOWN, buff=0.1).move_to(RIGHT * 3.95 + UP * 1.7)
        ic = T("or impressed current from a power supply", 22, GREY_A, BOLD).move_to(RIGHT * 3.95 + DOWN * 2.45)
        with self.say("prev") as t:
            self.clear()
            self.set_chapter(6, "Fighting corrosion")
            for k, f in enumerate((0.02, 0.15, 0.45, 0.62)):
                self.at(t, f)
                self.play(FadeIn(pv[k], shift=RIGHT * 0.2), run_time=0.5)
        with self.say("prev2") as t:
            self.play(FadeIn(cp), FadeIn(seaw), FadeIn(hull), run_time=0.7)
            self.at(t, 0.2)
            self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in anodes], lag_ratio=0.3), FadeIn(al_), run_time=1.0)
            self.at(t, 0.55)
            self.play(*[a.animate.scale(0.6).set_fill(RUST) for a in anodes], run_time=1.2)
            self.at(t, 0.8)
            self.play(FadeIn(ic), run_time=0.5)

        # ---- check yourself -------------------------------------------------------------------------------------------
        qc = self.check_card("Scratched zinc-coated steel keeps protecting itself.\nScratched tin-coated steel rusts fast. Why?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(7, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(T("Zn is more active than Fe: zinc is the anode, steel protected", 28, OX, HEAVY),
                     T("Sn is more noble than Fe (most outdoor conditions):", 28, "#EC7063", HEAVY),
                     T("exposed iron = small anode next to a large tin cathode", 26, WHITE, BOLD),
                     T("choose coatings with the galvanic series in mind", 26, GOLD, HEAVY)).arrange(DOWN, buff=0.32).move_to(DOWN * 0.75)
        for a in ans:
            fitw(a, 12.4)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(ans[1]), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(ans[2]), run_time=0.6)
            self.at(t, 0.82)
            self.play(FadeIn(ans[3]), run_time=0.6)

        # ---- summary ------------------------------------------------------------------------------------------------------
        sm = self.table(["idea", "key result"],
                        [["corrosion cell", "anode + cathode + metal path + electrolyte"], ["which metal corrodes?", "the more active one (emf / galvanic series)"],
                         ["area effect", "small anode + large cathode = fast attack"], ["dangerous forms", "pitting, stress corrosion cracking"],
                         ["passivity", "thin Cr₂O₃ / Al₂O₃ film;  P-B ratio 1–2"], ["prevention", "material, coating, inhibitor, design, cathodic"]],
                        [4.4, 7.6], size=24).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(FadeIn(sm[0]), Create(sm[1]), run_time=0.6)
            for r in sm[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.1, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 12{L}", "#5DADE2", 24) for L in "AB"]).arrange(RIGHT, buff=0.25)
        fin = VGroup(T("NEXT: the last two workshops", 28, GREY_B, BOLD), ws, T("That completes the series.", 54, WHITE, HEAVY),
                     T("Thank you for learning with us", 30, GOLD, BOLD)).arrange(DOWN, buff=0.4).move_to(UP * 0.1)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(FadeIn(fin[0]), FadeIn(fin[1]), run_time=0.8)
            self.at(t, 0.4)
            self.play(FadeIn(fin[2], shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(fin[3]), run_time=0.6)

        self.outro()

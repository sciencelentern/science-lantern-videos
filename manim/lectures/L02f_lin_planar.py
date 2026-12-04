"""Metallurgy Lecture 02, Workshop 2F: linear and planar density, step by step (16:9, narrated).

    cd manim/lectures
    manim L02f_lin_planar.py L02fLinPlanar
"""
from met_workshop import *

N = {
    "intro": "Metals don't deform the same way in every direction. They slip along the directions and planes that are "
             "most crowded with atoms. To find those, we calculate linear density and planar density. In this last "
             "workshop of lecture two, we'll do both, step by step.",
    "map": "This is workshop two F. It uses the Miller indices from two E, and the a to R relations from two B.",
    "ld_def": "Linear density, L D, is the number of atoms per unit length along a direction. We count only atoms whose "
              "centres lie exactly on the line. And an atom at the end of the segment counts as one half, because the "
              "next segment shares it.",
    "ld_method": "The method. Step one: draw the direction inside one cell, and find its length in terms of R. Step two: "
                 "count the atoms centred on it, with halves at the ends. Step three: divide. Step four: put in a value "
                 "of R, if you're asked for a number.",
    "l1": "Example one: the one one zero direction in FCC. Step one: it's the face diagonal, a root two. From workshop "
          "two B, in FCC the atoms touch along the face diagonal, so its length is four R.",
    "l1b": "Step two: let's lay the line flat. A corner atom at each end, counting half each. And the face-centre atom "
           "in the middle, counting one. One half plus one plus one half: two atoms. Step three: L D equals two over "
           "four R, which is one over two R. Step four: for copper, R is zero point one two eight nanometres, so L D is "
           "three point nine one atoms per nanometre.",
    "l2": "Example two: the one zero zero direction in FCC, along a cube edge. Step one: the length is a, which is two "
          "root two R. Step two: there's a corner atom at each end, half and half, and nothing in between: one atom. "
          "Notice the gap: the atoms don't touch along the edge.",
    "l2b": "Step three: L D equals one over two root two R. For copper: two point seven six atoms per nanometre. Less "
           "than along one one zero. So in FCC, the most crowded direction, the close-packed direction, is one one zero.",
    "pd_def": "Now planar density, P D: the number of atoms per unit area on a plane. Again, only atoms whose centres "
              "lie on the plane. This time, an atom can be cut into a half, a quarter, or a sixth, depending on the "
              "angle of the corner it sits in.",
    "pd_method": "The method. Step one: draw the plane inside one cell, and find its shape and area in terms of R. Step "
                 "two: count the fractions of atoms inside that shape. Step three: divide. Step four: put in R.",
    "p1": "Example three: the one zero zero plane in FCC. It's a face of the cube: a square of side a, which is two root "
          "two R. The area is a squared: eight R squared.",
    "p1b": "Step two: look at the atoms. Each corner atom has a quarter inside the square, because the corner angle is "
           "ninety degrees, a quarter of a full turn. Four quarters make one. The face-centre atom is fully inside: one. "
           "Total: two atoms. Step three: P D equals two over eight R squared: one over four R squared. For copper, "
           "that's fifteen point three atoms per square nanometre.",
    "p2": "Example four: the one one one plane in FCC. Inside one cell, it's a triangle. Its sides are face diagonals, "
          "so each side is four R. The area of an equilateral triangle is root three over four, times the side squared. "
          "That's root three over four times sixteen R squared: four root three R squared.",
    "p2b": "Step two: the corner atoms. The triangle's corner angle is sixty degrees, one sixth of a full turn, so each "
           "corner gives one sixth. Three sixths make a half. The atoms in the middle of each side give a half each: "
           "three halves. A half plus three halves: two atoms.",
    "p2c": "Step three: P D equals two over four root three R squared, which is one over two root three R squared. For "
           "copper: seventeen point six atoms per square nanometre. The highest of all. That's why the one one one plane "
           "is the close-packed plane in FCC, and the plane on which FCC metals slip.",
    "traps": "Exam traps. One: count only atoms whose centres are on the line or plane. Two: use the right fraction: one "
             "half at the end of a line or on the edge of a plane, one quarter in a ninety degree corner, one sixth in a "
             "sixty degree corner. Three: use a in terms of R for the right structure. And the check: the close-packed "
             "directions and planes always give the highest values.",
    "try_q": "Your turn. Iron is BCC. Find the planar density of the one one zero plane, in terms of R, and then for "
             "iron, with R equal to zero point one two four nanometres. Hint: the plane is a rectangle, a by a root two. "
             "Pause the video.",
    "try_a": "The rectangle has four corner atoms, each giving a quarter: one atom. And the body-centre atom lies right in "
             "the middle of the plane: one more. Two atoms. In BCC, a is four R over root three, so the area, a times a "
             "root two, is sixteen root two R squared over three. P D equals two divided by that: three over eight root "
             "two R squared, about zero point two six five over R squared. For iron: about seventeen point two atoms "
             "per square nanometre. It's the most densely packed plane in BCC.",
    "summary": "Let's summarise. Linear density: atoms centred on the line, over its length. Planar density: atoms "
               "centred on the plane, over its area. Count halves, quarters and sixths carefully, and use a in terms "
               "of R. The highest values show the close-packed directions and planes, where slip happens.",
    "next": "That completes the six workshops of lecture two. In lecture three, we'll look at what's wrong with real "
            "crystals: the defects, from vacancies to dislocations. This is The Science Lantern.",
}
CAPS = {
    "l1b": "FCC [110]: ½ + 1 + ½ = 2 atoms over 4R. LD = 2/(4R) = 1/(2R). Cu: 3.91 atoms/nm.",
    "l2": "FCC [100]: length a = 2√2·R. Atoms: ½ + ½ = 1 (gap: they don't touch).",
    "l2b": "LD = 1/(2√2·R). Cu: 2.76 atoms/nm < 3.91 → [110] is the close-packed direction in FCC.",
    "p1": "FCC (100): a square of side a = 2√2·R. Area = a² = 8R².",
    "p1b": "4 corners × ¼ + 1 centre = 2 atoms. PD = 2/(8R²) = 1/(4R²). Cu: 15.3 atoms/nm².",
    "p2": "FCC (111) in one cell: an equilateral triangle of side 4R. Area = (√3/4)(4R)² = 4√3·R².",
    "p2b": "3 corners × ⅙ + 3 edge atoms × ½ = ½ + 3/2 = 2 atoms.",
    "p2c": "PD = 2/(4√3·R²) = 1/(2√3·R²). Cu: 17.6 atoms/nm², the highest → (111) is close-packed.",
    "try_q": "Iron (BCC, R = 0.124 nm): planar density of (110)? The plane is a rectangle a × a√2.",
    "try_a": "4 × ¼ + 1 = 2 atoms. a = 4R/√3 → area = a·a√2 = 16√2R²/3. PD = 3/(8√2R²) ≈ 0.265/R². Fe: ≈ 17.2 atoms/nm².",
}

TH, PH = -2.0, 0.42
X0, W = -0.7, 7.4
FIG = LEFT * 3.9 + DOWN * 0.75
C_ON, C_OFF = "#F5B041", "#5D6D7E"


class L02fLinPlanar(Workshop):
    NUM, LETTER = 2, "F"
    TITLE, SUBTITLE = "Linear & Planar Density", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 3.11",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 3",
               "D. Hull & D.J. Bacon, Introduction to Dislocations, 5th ed., Butterworth-Heinemann (2011): slip systems"]

    # ---- helpers ----------------------------------------------------------------------------------------------------
    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def inset(self, kind, line=None, plane=None, c=LEFT * 5.9 + UP * 1.85, s=1.15):
        g = VGroup(cube_lines((0, 0, 0), TH, PH, s, c, color=GREY_B, width=2))
        r = 0.1
        sites = [(v, C_CORNER) for v in CORNERS] + ([(f, C_FACE) for f in FACES] if kind == "fcc" else [(CENTRE[0], C_INSIDE)])
        for p, col in sites:
            g.add(Dot(screen(p, TH, PH, s, c), radius=r, color=col))
        if line:
            g.add(Arrow(screen(line[0], TH, PH, s, c), screen(line[1], TH, PH, s, c), buff=0, stroke_width=5, color="#FF7F50",
                        max_tip_length_to_length_ratio=0.15))
        if plane:
            g.add(Polygon(*[screen(p, TH, PH, s, c) for p in plane], fill_color=C_ON, fill_opacity=0.4, stroke_color=C_ON, stroke_width=3))
        return g

    def strip(self, centers, L, u, c=FIG + DOWN * 0.3, names=None):
        """Atoms (radius u) centred at x = centers (in units of R) along a segment of length L (units of R)."""
        x0 = np.array(c) + LEFT * L * u / 2
        rect = Rectangle(width=L * u, height=2.4 * u).move_to(np.array(c))
        on, off = VGroup(), VGroup()
        for x in centers:
            circ = Circle(u).move_to(x0 + RIGHT * x * u)
            on.add(Intersection(circ, rect, fill_color=C_ON, fill_opacity=1, stroke_color=WHITE, stroke_width=2))
            d = Difference(circ, rect, fill_color=C_OFF, fill_opacity=0.35, stroke_color=GREY_B, stroke_width=1)
            off.add(d)
        line = Line(x0, x0 + RIGHT * L * u, stroke_color="#FF7F50", stroke_width=6)
        ends = VGroup(*[Line(UP * 0.25, DOWN * 0.25, stroke_color="#FF7F50", stroke_width=6).move_to(x0 + RIGHT * x * u) for x in (0, L)])
        return VGroup(off, on, line, ends), x0

    def section(self, poly, atoms, u, c=FIG):
        """poly: 2D vertices in units of R; atoms: 2D centres in units of R (centred around the polygon centroid)."""
        P = np.array([[x, y, 0] for x, y in poly], float)
        cen = P.mean(axis=0)
        f = lambda q: np.array(c) + (np.array([q[0], q[1], 0]) - cen) * u
        pg = Polygon(*[f(p) for p in P], stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        on, off = VGroup(), VGroup()
        for a in atoms:
            circ = Circle(u).move_to(f(a))
            on.add(Intersection(circ, pg, fill_color=C_ON, fill_opacity=1, stroke_color=WHITE, stroke_width=2))
            off.add(Difference(circ, pg, fill_color=C_OFF, fill_opacity=0.35, stroke_color=GREY_B, stroke_width=1))
        return VGroup(off, on, pg), f

    def board(self, head, texs, top=1.95, size=40):
        h = self.ex_head(head[0], head[1], x0=X0, w=W)
        ls = self.math_lines(texs, x0=X0, top=top, size=size, w=W, buff=0.3)
        return h, ls

    def run_lines(self, t, lines, fracs, run=0.8):
        for m, fr in zip(lines, fracs):
            self.at(t, fr)
            self.play(Write(m), run_time=run)

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][5], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- linear density -------------------------------------------------------------------------------------------------
        ld = MathTex(r"\text{LD} = \frac{\text{number of atoms centred on the line}}{\text{length of the line}}", font_size=46, color=GOLD).move_to(UP * 1.6)
        demo, _ = self.strip([0, 2, 4], 4, 0.75, c=DOWN * 1.0)
        halfs = VGroup(T("½", 36, GOLD, HEAVY).next_to(demo[3][0], DOWN, buff=0.75), T("1", 36, GOLD, HEAVY).next_to(demo[2], DOWN, buff=0.75),
                       T("½", 36, GOLD, HEAVY).next_to(demo[3][1], DOWN, buff=0.75))
        with self.say("ld_def") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Linear density")
            self.play(Write(ld), run_time=1.6)
            self.at(t, 0.35)
            self.play(Create(demo[2]), FadeIn(demo[3]), FadeIn(demo[1]), FadeIn(demo[0]), run_time=1.0)
            self.at(t, 0.65)
            self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in halfs], lag_ratio=0.3), run_time=1.0)

        lm = self.method_card(["draw the direction in one cell; length in terms of R", "count atoms centred on it (ends = ½)",
                               "divide: atoms / length", "put in R for a number"], "Linear density").move_to(ORIGIN)
        with self.say("ld_method") as t:
            self.clear()
            self.play(FadeIn(lm[0]), FadeIn(lm[1][0]), run_time=0.6)
            for k, fr in enumerate((0.08, 0.38, 0.65, 0.8)):
                self.at(t, fr)
                self.play(FadeIn(lm[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # example 1: FCC [110]
        ins = self.inset("fcc", line=((1, 0, 0), (0, 1, 0)))
        s1, x0 = self.strip([0, 2, 4], 4, 0.72)
        lab1 = VGroup(T("½", 34, GOLD, HEAVY).move_to(x0 + RIGHT * 0.0 * 0.72 + DOWN * 1.15), T("1", 34, GOLD, HEAVY).move_to(x0 + RIGHT * 2 * 0.72 + DOWN * 1.15),
                      T("½", 34, GOLD, HEAVY).move_to(x0 + RIGHT * 4 * 0.72 + DOWN * 1.15))
        br = BraceBetweenPoints(x0 + UP * 0.85, x0 + RIGHT * 4 * 0.72 + UP * 0.85, UP)
        brl = MathTex(r"a\sqrt2 = 4R", font_size=36).next_to(br, UP, buff=0.1)
        h, ls = self.board(("EXAMPLE 1", "FCC, direction [110]"),
                           [r"\text{1. face diagonal: length } a\sqrt2 = 4R", r"\text{2. atoms: } \tfrac12 + 1 + \tfrac12 = 2",
                            r"\text{3. LD} = \frac{2}{4R} = \frac{1}{2R}", r"\text{4. Cu, } R = 0.128\ \text{nm}:\ \text{LD} = \frac{1}{0.256} = 3.91\ \text{nm}^{-1}"])
        with self.say("l1") as t:
            self.clear()
            self.set_chapter(1, "Linear density")
            self.play(FadeIn(ins), FadeIn(h), run_time=0.8)
            self.at(t, 0.45)
            self.play(Write(ls[0]), run_time=0.9)
        with self.say("l1b") as t:
            self.play(Create(s1[2]), FadeIn(s1[3]), FadeIn(s1[0]), FadeIn(s1[1]), GrowFromCenter(br), FadeIn(brl), run_time=1.0)
            self.at(t, 0.08)
            self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in lab1], lag_ratio=0.4), run_time=1.4)
            self.run_lines(t, ls[1:], [0.25, 0.45, 0.68])
            self.play(Circumscribe(ls[3], color=GOLD), run_time=0.9)
        # example 2: FCC [100]
        u2 = 0.72
        L2 = 2 * np.sqrt(2)
        ins2 = self.inset("fcc", line=((0, 0, 0), (1, 0, 0)))
        s2, x02 = self.strip([0, L2], L2, u2)
        lab2 = VGroup(T("½", 34, GOLD, HEAVY).move_to(x02 + DOWN * 1.15), T("½", 34, GOLD, HEAVY).move_to(x02 + RIGHT * L2 * u2 + DOWN * 1.15),
                      T("gap", 26, "#EC7063", BOLD).move_to(x02 + RIGHT * L2 * u2 / 2 + DOWN * 0.45))
        br2 = BraceBetweenPoints(x02 + UP * 0.85, x02 + RIGHT * L2 * u2 + UP * 0.85, UP)
        brl2 = MathTex(r"a = 2\sqrt2\,R", font_size=36).next_to(br2, UP, buff=0.1)
        h2, ls2 = self.board(("EXAMPLE 2", "FCC, direction [100]"),
                             [r"\text{1. cube edge: length } a = 2\sqrt2\,R", r"\text{2. atoms: } \tfrac12 + \tfrac12 = 1",
                              r"\text{3. LD} = \frac{1}{2\sqrt2\,R}", r"\text{4. Cu: LD} = \frac{1}{0.362} = 2.76\ \text{nm}^{-1}"])
        cmp_ = T("2.76 < 3.91  →  [110] is the close-packed direction", 28, GOLD, BOLD)
        fitw(cmp_, W)
        cmp_.move_to([X0 + cmp_.width / 2, ls2[-1].get_bottom()[1] - 0.5, 0])
        with self.say("l2") as t:
            self.clear()
            self.play(FadeIn(ins2), FadeIn(h2), run_time=0.8)
            self.at(t, 0.15)
            self.play(Write(ls2[0]), Create(s2[2]), FadeIn(s2[3]), FadeIn(s2[0]), FadeIn(s2[1]), GrowFromCenter(br2), FadeIn(brl2), run_time=1.2)
            self.at(t, 0.45)
            self.play(FadeIn(lab2[:2], scale=1.3), Write(ls2[1]), run_time=0.9)
            self.at(t, 0.8)
            self.play(FadeIn(lab2[2]), run_time=0.6)
        with self.say("l2b") as t:
            self.run_lines(t, ls2[2:], [0.02, 0.2])
            self.at(t, 0.55)
            self.play(FadeIn(cmp_, shift=UP * 0.2), run_time=0.8)

        # ---- planar density -------------------------------------------------------------------------------------------------
        pd = MathTex(r"\text{PD} = \frac{\text{number of atoms centred on the plane}}{\text{area of the plane}}", font_size=46, color=GOLD).move_to(UP * 1.6)
        fr_t = VGroup(*[VGroup(MathTex(m, font_size=48, color=GOLD), T(d, 26, WHITE, BOLD)).arrange(DOWN, buff=0.2)
                        for m, d in ((r"\tfrac12", "on an edge"), (r"\tfrac14", "90° corner"), (r"\tfrac16", "60° corner"))]).arrange(RIGHT, buff=1.4).move_to(DOWN * 1.0)
        with self.say("pd_def") as t:
            self.clear()
            self.set_chapter(2, "Planar density")
            self.play(Write(pd), run_time=1.6)
            self.at(t, 0.55)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in fr_t], lag_ratio=0.3), run_time=1.4)

        pm = self.method_card(["draw the plane in one cell; shape and area in terms of R", "count the fractions of atoms inside",
                               "divide: atoms / area", "put in R for a number"], "Planar density").move_to(ORIGIN)
        with self.say("pd_method") as t:
            self.clear()
            self.play(FadeIn(pm[0]), FadeIn(pm[1][0]), run_time=0.6)
            for k, fr in enumerate((0.08, 0.45, 0.65, 0.8)):
                self.at(t, fr)
                self.play(FadeIn(pm[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # example 3: FCC (100)
        a_ = 2 * np.sqrt(2)
        ins3 = self.inset("fcc", plane=((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)))
        sec3, f3 = self.section([(0, 0), (a_, 0), (a_, a_), (0, a_)], [(0, 0), (a_, 0), (a_, a_), (0, a_), (a_ / 2, a_ / 2)], 0.7)
        q3 = VGroup(*[T("¼", 30, BLACK, HEAVY).move_to(f3(p) + 0.32 * np.array([np.sign(a_ / 2 - p[0]), np.sign(a_ / 2 - p[1]), 0]))
                      for p in [(0, 0), (a_, 0), (a_, a_), (0, a_)]], T("1", 30, BLACK, HEAVY).move_to(f3((a_ / 2, a_ / 2))))
        side3 = MathTex(r"a = 2\sqrt2\,R", font_size=34).next_to(sec3[2], DOWN, buff=0.95)
        h3, ls3 = self.board(("EXAMPLE 3", "FCC, plane (100)"),
                             [r"\text{1. square, side } a = 2\sqrt2\,R:\ \text{area} = 8R^2", r"\text{2. atoms: } 4\times\tfrac14 + 1 = 2",
                              r"\text{3. PD} = \frac{2}{8R^2} = \frac{1}{4R^2}", r"\text{4. Cu: PD} = \frac{1}{4\,(0.128)^2} = 15.3\ \text{nm}^{-2}"])
        with self.say("p1") as t:
            self.clear()
            self.set_chapter(2, "Planar density")
            self.play(FadeIn(ins3), FadeIn(h3), run_time=0.8)
            self.at(t, 0.3)
            self.play(Create(sec3[2]), FadeIn(side3), run_time=0.9)
            self.at(t, 0.6)
            self.play(Write(ls3[0]), run_time=0.9)
        with self.say("p1b") as t:
            self.play(FadeIn(sec3[0]), FadeIn(sec3[1]), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in q3], lag_ratio=0.25), run_time=1.4)
            self.run_lines(t, ls3[1:], [0.3, 0.5, 0.72])
            self.play(Circumscribe(ls3[3], color=GOLD), run_time=0.9)

        # example 4: FCC (111)
        sd = 4.0
        tri = [(0, 0), (sd, 0), (sd / 2, sd * np.sqrt(3) / 2)]
        mids = [((tri[i][0] + tri[(i + 1) % 3][0]) / 2, (tri[i][1] + tri[(i + 1) % 3][1]) / 2) for i in range(3)]
        ins4 = self.inset("fcc", plane=((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        sec4, f4 = self.section(tri, tri + mids, 0.62, c=FIG + DOWN * 0.15)
        cen4 = f4((sd / 2, sd * np.sqrt(3) / 6))
        q4 = VGroup(*[T("⅙", 26, BLACK, HEAVY).move_to(f4(p) + (cen4 - f4(p)) / np.linalg.norm(cen4 - f4(p)) * 0.4) for p in tri],
                    *[T("½", 28, BLACK, HEAVY).move_to(f4(p) + (cen4 - f4(p)) / np.linalg.norm(cen4 - f4(p)) * 0.3) for p in mids])
        side4 = MathTex(r"\text{side} = a\sqrt2 = 4R", font_size=34).next_to(sec4[2], DOWN, buff=0.75)
        h4, ls4 = self.board(("EXAMPLE 4", "FCC, plane (111)"),
                             [r"\text{1. triangle, side } 4R:\ \text{area} = \tfrac{\sqrt3}{4}(4R)^2 = 4\sqrt3\,R^2",
                              r"\text{2. atoms: } 3\times\tfrac16 + 3\times\tfrac12 = \tfrac12 + \tfrac32 = 2",
                              r"\text{3. PD} = \frac{2}{4\sqrt3\,R^2} = \frac{1}{2\sqrt3\,R^2}",
                              r"\text{4. Cu: PD} = 17.6\ \text{nm}^{-2}"])
        best = T("the highest  →  (111) is the close-packed plane: FCC slips on it", 26, GOLD, BOLD)
        fitw(best, W)
        best.move_to([X0 + best.width / 2, ls4[-1].get_bottom()[1] - 0.45, 0])
        with self.say("p2") as t:
            self.clear()
            self.play(FadeIn(ins4), FadeIn(h4), run_time=0.8)
            self.at(t, 0.2)
            self.play(Create(sec4[2]), FadeIn(side4), run_time=0.9)
            self.at(t, 0.55)
            self.play(Write(ls4[0]), run_time=1.0)
        with self.say("p2b") as t:
            self.play(FadeIn(sec4[0]), FadeIn(sec4[1]), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in q4[:3]], lag_ratio=0.25), run_time=1.0)
            self.at(t, 0.5)
            self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in q4[3:]], lag_ratio=0.25), run_time=1.0)
            self.at(t, 0.75)
            self.play(Write(ls4[1]), run_time=0.9)
        with self.say("p2c") as t:
            self.run_lines(t, ls4[2:], [0.02, 0.25])
            self.at(t, 0.5)
            self.play(FadeIn(best, shift=UP * 0.2), run_time=0.8)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tr = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  count only atoms whose CENTRES are on the line / plane", 30, WHITE, BOLD),
                    T("2.  fractions: ½ at a line end or plane edge · ¼ in a 90° corner · ⅙ in a 60° corner", 30, WHITE, BOLD),
                    T("3.  use a in terms of R for the right structure (2B)", 30, WHITE, BOLD),
                    T("check: close-packed directions & planes give the highest values", 28, GOLD, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tr[1:]:
            fitw(m, 12.6)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(3, "Exam traps")
            self.play(FadeIn(tr[0]), run_time=0.5)
            for k, fr in enumerate((0.02, 0.25, 0.62, 0.78)):
                self.at(t, fr)
                self.play(FadeIn(tr[1 + k], shift=RIGHT * 0.2), run_time=0.7)

        # ---- your turn ----------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Iron is BCC (R = 0.124 nm). Find the planar density of the (110) plane,\nfirst in terms of R, then as a number.").move_to(UP * 2.0)
        insy = self.inset("bcc", plane=((1, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1)), c=DOWN * 0.3, s=1.5)
        hint = T("hint: the plane is a rectangle  a × a√2", 28, GREY_A, BOLD).move_to(DOWN * 2.1)
        pb = self.pause_badge().move_to(RIGHT * 4.2 + DOWN * 0.3)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(4, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), FadeIn(insy), run_time=0.8)
            self.at(t, 0.62)
            self.play(FadeIn(hint), run_time=0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        aa = 4 / np.sqrt(3)
        secy, fy = self.section([(0, 0), (aa * np.sqrt(2), 0), (aa * np.sqrt(2), aa), (0, aa)],
                                [(0, 0), (aa * np.sqrt(2), 0), (aa * np.sqrt(2), aa), (0, aa), (aa * np.sqrt(2) / 2, aa / 2)], 0.6, c=LEFT * 4.3 + DOWN * 0.6)
        diag = DashedLine(fy((0, 0)), fy((aa * np.sqrt(2), aa)), stroke_color="#FF7F50", stroke_width=3)
        ay = self.math_lines([r"\text{atoms: } 4\times\tfrac14 + 1 = 2", r"a = \frac{4R}{\sqrt3}\ \Rightarrow\ \text{area} = a\cdot a\sqrt2 = \frac{16\sqrt2\,R^2}{3}",
                              r"\text{PD} = \frac{2 \cdot 3}{16\sqrt2\,R^2} = \frac{3}{8\sqrt2\,R^2} \approx \frac{0.265}{R^2}",
                              r"\text{Fe: PD} = \frac{0.265}{(0.124)^2} \approx 17.2\ \text{nm}^{-2}"], x0=-1.6, top=1.3, size=40, w=8.3, buff=0.32)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), FadeOut(hint), FadeOut(insy), yt.animate.scale(0.75).move_to(UP * 2.55), run_time=0.5)
            self.play(Create(secy[2]), FadeIn(secy[0]), FadeIn(secy[1]), Create(diag), run_time=1.0)
            self.run_lines(t, ay, [0.1, 0.35, 0.6, 0.82], run=1.0)
            self.play(Circumscribe(ay[3], color=GOLD), run_time=0.9)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(MathTex(r"\text{LD} = \frac{\text{atoms on the line}}{\text{length}} \qquad \text{PD} = \frac{\text{atoms on the plane}}{\text{area}}", font_size=48, color=GOLD),
                    self.table(["structure", "close-packed direction", "close-packed plane"], [["FCC", "<110>", "{111}"], ["BCC", "<111>", "{110}"]],
                               [2.0, 4.6, 4.6], size=32),
                    T("count ½, ¼ and ⅙ carefully  ·  use a in terms of R", 28, WHITE, BOLD)).arrange(DOWN, buff=0.55).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(5, "Summary")
            self.play(Write(sm[0]), run_time=1.2)
            self.at(t, 0.35)
            self.play(FadeIn(sm[2]), run_time=0.6)
            self.at(t, 0.6)
            self.play(FadeIn(sm[1]), run_time=0.8)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("LECTURE 03", GOLD, 28), T("Imperfections in Crystals", 60, WHITE, HEAVY),
                     T("vacancies · interstitials · dislocations · grain boundaries", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

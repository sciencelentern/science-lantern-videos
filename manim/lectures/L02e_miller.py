"""Metallurgy Lecture 02, Workshop 2E: Miller indices for directions and planes, step by step (16:9, narrated).

    cd manim/lectures
    manim L02e_miller.py L02eMiller
"""
from met_workshop import *

N = {
    "intro": "Engineers need a short name for every direction and every plane in a crystal: to say which way a crack "
             "runs, or on which plane metal atoms slip. Those names are Miller indices. In this workshop, we'll learn "
             "both recipes, slowly, with lots of examples.",
    "map": "This is workshop two E. No heavy calculations this time, just a careful method.",
    "axes": "First, the setup. We put the origin at one corner of the cell, with axes x, y and z along the edges. "
            "Every distance is measured in units of the cell edge a. So the opposite corner is at one, one, one.",
    "notation": "And the notation. Square brackets are for a single direction. Round brackets are for a single plane. "
                "Angle brackets mean a family of equivalent directions, and curly brackets a family of equivalent "
                "planes. A negative number is written with a bar on top.",
    "d_method": "Directions first. Step one: find the coordinates of the head and the tail of the vector. Step two: "
                "subtract, head minus tail. Step three: if there are fractions, multiply to get the smallest whole "
                "numbers. Step four: write them in square brackets, with no commas.",
    "d_axes": "The easiest ones are along the axes. From the origin to one, zero, zero: that's the direction one zero "
              "zero. Along y: zero one zero. And along z: zero zero one.",
    "d1": "Example one. A vector from the origin to the opposite corner, the body diagonal. Step one: the tail is at "
          "zero, zero, zero, and the head is at one, one, one. Step two: head minus tail gives one, one, one. Step "
          "three: no fractions. Step four: the direction is one one one.",
    "d2": "Example two. From the origin to the middle of the edge, at one, one half, zero. Step one: tail zero, zero, "
          "zero. Head: one, one half, zero. Step two: subtract, one, one half, zero. Step three: there's a fraction, so "
          "multiply everything by two: two, one, zero. Step four: the direction is two one zero.",
    "d3": "Example three, with a negative. The tail is at one, zero, zero, and the head is at zero, one, zero. Step "
          "two: head minus tail. Zero minus one is minus one. One minus zero is one. Zero minus zero is zero. Step four: "
          "we write the minus one as a one with a bar on top. The direction is one-bar, one, zero.",
    "p_method": "Now planes. The recipe is different, so be careful. Step one: find where the plane cuts the three axes, "
                "the intercepts. If the plane is parallel to an axis, the intercept is infinity. Step two: take the "
                "reciprocals, one over each intercept. One over infinity is zero. Step three: clear fractions. Step "
                "four: write them in round brackets.",
    "p1": "Let's start with the three most important planes. The front face cuts x at one, and never cuts y or z. "
          "Intercepts: one, infinity, infinity. Reciprocals: one, zero, zero. That's the one zero zero plane.",
    "p2": "This diagonal plane cuts x at one and y at one, and runs parallel to z. Intercepts: one, one, infinity. "
          "Reciprocals: one, one, zero. The one one zero plane.",
    "p3": "And this triangle cuts all three axes at one. Reciprocals: one, one, one. The one one one plane. In FCC "
          "metals, this is the close-packed plane, where slip happens.",
    "p4": "Example four, with a fraction. This plane cuts x at one half, cuts y at one, and is parallel to z. Step "
          "one: intercepts one half, one, infinity. Step two: reciprocals. One over one half is two. One over one is "
          "one. One over infinity is zero. Step three: no fractions left. Step four: the two one zero plane.",
    "p5": "Example five is the classic exam trap. This plane passes through the origin. Its intercepts would all be "
          "zero, and one over zero is impossible. The fix: move the origin to another corner of the cell. Let's use "
          "the corner at zero, one, zero.",
    "p5b": "From the new origin, the plane never cuts the x axis: infinity. It cuts the y axis at minus one, going "
           "backwards. And it cuts the z axis at one half. Reciprocals: zero, minus one, two. So the plane is zero, "
           "one-bar, two.",
    "traps": "Exam traps. One: directions use head minus tail, and no reciprocals. Planes use reciprocals of the "
             "intercepts. Don't mix them up. Two: parallel to an axis means intercept infinity, which gives a zero. "
             "Three: if a plane passes through the origin, move the origin first. And a nice check for cubic crystals: "
             "the direction h k l is always perpendicular to the plane h k l.",
    "try_q": "Your turn. Part one: a plane cuts x at one half, y at one third, and is parallel to z. What are its Miller "
             "indices? Part two: a direction goes from one, one, zero, to zero, zero, one half. What are its indices? "
             "Pause the video.",
    "try_a": "Part one. Intercepts one half, one third, infinity. Reciprocals: two, three, zero. The plane is two three "
             "zero. Part two. Head minus tail: zero minus one is minus one, zero minus one is minus one, and one half "
             "minus zero is one half. Multiply by two: minus two, minus two, one. The direction is two-bar, two-bar, "
             "one.",
    "summary": "Let's summarise. For directions: head minus tail, clear fractions, square brackets. For planes: "
               "intercepts, reciprocals, clear fractions, round brackets. Bars for negatives. And if a plane goes "
               "through the origin, move the origin.",
    "next": "In workshop two F, we'll use these indices to count how many atoms sit on a line or on a plane: linear and "
            "planar density. This is The Science Lantern.",
}
CAPS = {
    "d1": "Tail (0,0,0), head (1,1,1). Head − tail = (1,1,1) → [111].",
    "d2": "Tail (0,0,0), head (1, ½, 0). Head − tail = (1, ½, 0) × 2 = (2,1,0) → [210].",
    "d3": "Tail (1,0,0), head (0,1,0). Head − tail = (−1, 1, 0) → [1̄10].",
    "p1": "Intercepts 1, ∞, ∞ → reciprocals 1, 0, 0 → (100).",
    "p2": "Intercepts 1, 1, ∞ → reciprocals 1, 1, 0 → (110).",
    "p3": "Intercepts 1, 1, 1 → reciprocals 1, 1, 1 → (111): the close-packed plane in FCC.",
    "p4": "Intercepts ½, 1, ∞ → reciprocals 2, 1, 0 → (210).",
    "p5b": "From the new origin (0,1,0): intercepts ∞, −1, ½ → reciprocals 0, −1, 2 → (01̄2).",
    "try_q": "1) Plane: x = ½, y = ⅓, parallel to z. 2) Direction from (1,1,0) to (0,0,½).",
    "try_a": "1) Reciprocals 2, 3, 0 → (230). 2) Head − tail = (−1, −1, ½) × 2 = (−2, −2, 1) → [2̄2̄1].",
}

TH, PH = -2.0, 0.42
S, C = 2.4, LEFT * 4.2 + DOWN * 0.35
X0, W = -0.9, 7.6
C_DIR, C_PL = "#FF7F50", "#F5B041"


def sp(p):
    return screen(p, TH, PH, S, C)


class L02eMiller(Workshop):
    NUM, LETTER = 2, "E"
    TITLE, SUBTITLE = "Miller Indices Step by Step", "workshop: directions and planes, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 3.9-3.10",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 3",
               "W.H. Miller, A Treatise on Crystallography, Cambridge (1839)"]

    # ---- drawing helpers ---------------------------------------------------------------------------------------
    def frame(self, o_label=True):
        g = VGroup(cube_lines((0, 0, 0), TH, PH, S, C, color=GREY_B, width=3))
        o = sp((0, 0, 0))
        for v, name in (((1.45, 0, 0), "x"), ((0, 1.45, 0), "y"), ((0, 0, 1.45), "z")):
            e = sp(v)
            g.add(Arrow(o, e, buff=0, stroke_width=3, color=GREY_A, max_tip_length_to_length_ratio=0.08))
            g.add(T(name, 28, GREY_A, HEAVY).move_to(e + (e - o) / np.linalg.norm(e - o) * 0.25))
        g.add(Dot(o, radius=0.07, color=WHITE), T("O", 22, WHITE, BOLD).next_to(o, UL, buff=0.08).set_opacity(1 if o_label else 0))
        return g

    def vec(self, t, h, color=C_DIR):
        return Arrow(sp(t), sp(h), buff=0, stroke_width=7, color=color, max_tip_length_to_length_ratio=0.12)

    def plabel(self, p, text, d=UP, color=WHITE, size=22):
        return T(text, size, color, BOLD).next_to(sp(p), d, buff=0.1)

    def plane(self, pts, color=C_PL):
        return Polygon(*[sp(p) for p in pts], fill_color=color, fill_opacity=0.4, stroke_color=color, stroke_width=4)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def board(self, head, texs, size=40):
        h = self.ex_head(head[0], head[1], x0=X0, w=W)
        ls = self.math_lines(texs, x0=X0, top=1.95, size=size, w=W, buff=0.32)
        return h, ls

    def run_lines(self, t, lines, fracs, run=0.8):
        for m, f in zip(lines, fracs):
            self.at(t, f)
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
            self.play(Indicate(wm[1][4], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- setup ---------------------------------------------------------------------------------------------------
        fr = self.frame()
        corner = VGroup(Dot(sp((1, 1, 1)), radius=0.08, color=GOLD), self.plabel((1, 1, 1), "(1, 1, 1)", UR, GOLD, 24))
        ax_t = VGroup(T("origin O at a corner", 28, WHITE, BOLD), T("axes x, y, z along the edges", 28, WHITE, BOLD),
                      T("distances in units of a", 28, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        ax_t.move_to([X0 + ax_t.width / 2, 0.6, 0])
        with self.say("axes") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The setup")
            self.play(Create(fr[0]), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(m) for m in fr[1:]], lag_ratio=0.1), FadeIn(ax_t[0]), run_time=1.2)
            self.at(t, 0.35)
            self.play(FadeIn(ax_t[1]), run_time=0.6)
            self.at(t, 0.6)
            self.play(FadeIn(ax_t[2]), FadeIn(corner, scale=1.3), run_time=0.8)

        nt = self.table(["written", "means", "example"],
                        [["[u v w]", "one direction", "[1 1 0]"], ["(h k l)", "one plane", "(1 1 1)"],
                         ["<u v w>", "family of directions", "<1 0 0>"], ["{h k l}", "family of planes", "{1 1 1}"],
                         ["bar on top", "negative number", "[1̄ 1 0]"]], [2.6, 4.4, 2.6], size=30).move_to(DOWN * 0.2)
        with self.say("notation") as t:
            self.clear()
            self.set_chapter(1, "The setup")
            self.play(FadeIn(nt[0]), Create(nt[1]), run_time=0.6)
            for k, f in enumerate((0.05, 0.2, 0.42, 0.6, 0.8)):
                self.at(t, f)
                self.play(FadeIn(nt[2 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- directions ------------------------------------------------------------------------------------------------
        dm = self.method_card(["find the tail and head coordinates", "subtract: head − tail", "clear fractions (smallest whole numbers)",
                               "write in [square brackets], bar for negatives"], "Directions [u v w]").move_to(ORIGIN)
        with self.say("d_method") as t:
            self.clear()
            self.set_chapter(2, "Directions")
            self.play(FadeIn(dm[0]), FadeIn(dm[1][0]), run_time=0.6)
            for k, r in enumerate(dm[1][1]):
                self.at(t, 0.08 + 0.22 * k)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        fr = self.frame()
        axv = VGroup()
        for h, name, d in (((1, 0, 0), "[100]", LEFT), ((0, 1, 0), "[010]", DR), ((0, 0, 1), "[001]", UL)):
            a_ = self.vec((0, 0, 0), h)
            axv.add(VGroup(a_, MathTex(name, font_size=40, color=C_DIR).next_to(sp(h), d, buff=0.15)))
        with self.say("d_axes") as t:
            self.clear()
            self.play(FadeIn(fr), run_time=0.6)
            for k, f in enumerate((0.1, 0.5, 0.75)):
                self.at(t, f)
                self.play(GrowArrow(axv[k][0]), FadeIn(axv[k][1]), run_time=0.8)

        def dir_example(key, head, tail_p, head_p, tl, hl, texs, fracs, extra=None):
            fr_ = self.frame(o_label=tail_p != (0, 0, 0))
            v = self.vec(tail_p, head_p)
            tdot = VGroup(Dot(sp(tail_p), radius=0.09, color=WHITE), self.plabel(tail_p, tl[0], tl[1], WHITE))
            hdot = VGroup(Dot(sp(head_p), radius=0.09, color=C_DIR), self.plabel(head_p, hl[0], hl[1], C_DIR))
            h, ls = self.board(head, texs)
            with self.say(key) as t:
                self.clear()
                self.play(FadeIn(fr_), FadeIn(h), run_time=0.6)
                self.at(t, fracs[0] - 0.04)
                self.play(FadeIn(tdot), FadeIn(hdot), run_time=0.6)
                self.play(GrowArrow(v), run_time=0.8)
                if extra:
                    self.play(FadeIn(extra), run_time=0.4)
                self.run_lines(t, ls, fracs)
                self.play(Circumscribe(ls[-1], color=GOLD), run_time=0.9)

        dir_example("d1", ("EXAMPLE 1", "The body diagonal"), (0, 0, 0), (1, 1, 1), ("O = tail (0,0,0)", LEFT), ("head (1,1,1)", UR),
                    [r"\text{1. tail } (0,0,0),\ \text{head } (1,1,1)", r"\text{2. } (1-0,\ 1-0,\ 1-0) = (1,1,1)",
                     r"\text{3. no fractions}", r"\text{4. } [1\,1\,1]"], [0.22, 0.55, 0.72, 0.85])
        dir_example("d2", ("EXAMPLE 2", "With a fraction"), (0, 0, 0), (1, 0.5, 0), ("O = tail (0,0,0)", LEFT), ("head (1, ½, 0)", DOWN),
                    [r"\text{1. tail } (0,0,0),\ \text{head } (1,\tfrac12,0)", r"\text{2. } (1,\ \tfrac12,\ 0)",
                     r"\text{3. } \times 2:\ (2,\ 1,\ 0)", r"\text{4. } [2\,1\,0]"], [0.12, 0.42, 0.62, 0.85])
        dir_example("d3", ("EXAMPLE 3", "With a negative"), (1, 0, 0), (0, 1, 0), ("tail (1,0,0)", DR), ("head (0,1,0)", UR),
                    [r"\text{1. tail } (1,0,0),\ \text{head } (0,1,0)", r"\text{2. } (0-1,\ 1-0,\ 0-0) = (-1,\ 1,\ 0)",
                     r"\text{3. no fractions}", r"\text{4. } [\bar{1}\,1\,0]"], [0.1, 0.3, 0.62, 0.75])

        # ---- planes ---------------------------------------------------------------------------------------------------------
        pm = self.method_card(["find the intercepts with x, y, z (parallel → ∞)", "take reciprocals: 1/intercept (1/∞ = 0)",
                               "clear fractions", "write in (round brackets), bar for negatives"], "Planes (h k l)").move_to(ORIGIN)
        with self.say("p_method") as t:
            self.clear()
            self.set_chapter(3, "Planes")
            self.play(FadeIn(pm[0]), FadeIn(pm[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.42, 0.72, 0.85)):
                self.at(t, f)
                self.play(FadeIn(pm[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        def plane_example(key, head, pts, texs, fracs, marks=(), pre=None):
            fr_ = self.frame()
            pl = self.plane(pts)
            mk = VGroup(*[VGroup(Dot(sp(p), radius=0.09, color=GOLD), self.plabel(p, lab, d, GOLD, 24)) for p, lab, d in marks])
            h, ls = self.board(head, texs)
            with self.say(key) as t:
                self.clear()
                self.play(FadeIn(fr_), FadeIn(h), run_time=0.6)
                self.play(FadeIn(pl), run_time=0.8)
                self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in mk], lag_ratio=0.3), run_time=0.8)
                self.run_lines(t, ls, fracs)
                self.play(Circumscribe(ls[-1], color=GOLD), run_time=0.9)

        plane_example("p1", ("PLANE", "The front face"), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
                      [r"\text{intercepts: } 1,\ \infty,\ \infty", r"\text{reciprocals: } 1,\ 0,\ 0", r"(1\,0\,0)"],
                      [0.3, 0.6, 0.85], [((1, 0, 0), "x = 1", LEFT)])
        plane_example("p2", ("PLANE", "A diagonal plane"), [(1, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1)],
                      [r"\text{intercepts: } 1,\ 1,\ \infty", r"\text{reciprocals: } 1,\ 1,\ 0", r"(1\,1\,0)"],
                      [0.35, 0.6, 0.8], [((1, 0, 0), "x = 1", LEFT), ((0, 1, 0), "y = 1", DOWN)])
        plane_example("p3", ("PLANE", "The close-packed plane"), [(1, 0, 0), (0, 1, 0), (0, 0, 1)],
                      [r"\text{intercepts: } 1,\ 1,\ 1", r"\text{reciprocals: } 1,\ 1,\ 1", r"(1\,1\,1)"],
                      [0.2, 0.3, 0.45], [((1, 0, 0), "x = 1", LEFT), ((0, 1, 0), "y = 1", DOWN), ((0, 0, 1), "z = 1", UL)])
        plane_example("p4", ("EXAMPLE 4", "With a fraction"), [(0.5, 0, 0), (0, 1, 0), (0, 1, 1), (0.5, 0, 1)],
                      [r"\text{1. intercepts: } \tfrac12,\ 1,\ \infty", r"\text{2. reciprocals: } \tfrac{1}{1/2},\ \tfrac11,\ \tfrac{1}{\infty} = 2,\ 1,\ 0",
                       r"\text{3. no fractions}", r"\text{4. } (2\,1\,0)"], [0.2, 0.45, 0.78, 0.88],
                      [((0.5, 0, 0), "x = ½", LEFT), ((0, 1, 0), "y = 1", DOWN)])

        # through the origin: move the origin to (0,1,0)
        fr_ = self.frame()
        pts5 = [(0, 0, 0), (1, 0, 0), (1, 1, 0.5), (0, 1, 0.5)]
        pl5 = self.plane(pts5, "#AF7AC5")
        warn = VGroup(chip("TRAP", "#EC7063", 22, WHITE), T("the plane passes through O", 28, WHITE, BOLD)).arrange(RIGHT, buff=0.25)
        fitw(warn, W)
        warn.move_to([X0 + warn.width / 2, 2.55, 0])
        w2 = T("intercepts 0, 0, 0 → 1/0 is impossible", 26, "#EC7063", BOLD)
        w3 = T("fix: move the origin to another corner", 28, GOLD, BOLD)
        for k, m in enumerate((w2, w3)):
            fitw(m, W)
            m.move_to([X0 + m.width / 2, 1.6 - 0.75 * k, 0])
        o2 = sp((0, 1, 0))
        new_o = VGroup(Dot(o2, radius=0.11, color=GOLD), T("O′", 30, GOLD, HEAVY).next_to(o2, UR, buff=0.08))
        new_ax = VGroup()
        for v, name in (((1.45, 1, 0), "x′"), ((0, -0.45, 0), "−y′"), ((0, 1, 1.45), "z′")):
            e = sp(v)
            new_ax.add(DashedLine(o2, e, stroke_color=GOLD, stroke_width=3, dash_length=0.1),
                       T(name, 24, GOLD, HEAVY).move_to(e + (e - o2) / np.linalg.norm(e - o2) * 0.28))
        with self.say("p5") as t:
            self.clear()
            self.play(FadeIn(fr_), FadeIn(warn), run_time=0.6)
            self.play(FadeIn(pl5), run_time=0.8)
            self.play(Indicate(fr_[-2], color="#EC7063", scale_factor=2.0), run_time=1.0)
            self.at(t, 0.3)
            self.play(FadeIn(w2), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(w3), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(new_o, scale=1.5), run_time=0.6)
            self.play(LaggedStart(*[Create(m) if isinstance(m, DashedLine) else FadeIn(m) for m in new_ax], lag_ratio=0.15), run_time=1.0)
        mk5 = VGroup(VGroup(Dot(sp((0, 0, 0)), radius=0.09, color="#AF7AC5"), self.plabel((0, 0, 0), "y′ = −1", DL, "#AF7AC5", 24)),
                     VGroup(Dot(sp((0, 1, 0.5)), radius=0.09, color="#AF7AC5"), self.plabel((0, 1, 0.5), "z′ = ½", RIGHT, "#AF7AC5", 24)))
        ls5 = self.math_lines([r"\text{1. intercepts from } O'\!:\ \infty,\ -1,\ \tfrac12", r"\text{2. reciprocals: } 0,\ -1,\ 2",
                               r"\text{3. no fractions}", r"\text{4. } (0\,\bar{1}\,2)"], x0=X0, top=1.65, size=40, w=W, buff=0.3)
        with self.say("p5b") as t:
            self.play(FadeOut(w2), FadeOut(w3), run_time=0.4)
            self.at(t, 0.15)
            self.play(FadeIn(mk5[0], scale=1.3), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(mk5[1], scale=1.3), run_time=0.6)
            self.run_lines(t, ls5, [0.4, 0.6, 0.75, 0.85])
            self.play(Circumscribe(ls5[-1], color=GOLD), run_time=0.9)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tr = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  directions: head − tail (no reciprocals)   ·   planes: reciprocals of intercepts", 28, WHITE, BOLD),
                    T("2.  parallel to an axis → intercept ∞ → index 0", 30, WHITE, BOLD),
                    T("3.  plane through the origin → move the origin first", 30, WHITE, BOLD),
                    T("cubic check: direction [h k l] is perpendicular to plane (h k l)", 28, GOLD, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tr[1:]:
            fitw(m, 12.6)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(4, "Exam traps")
            self.play(FadeIn(tr[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.33, 0.55, 0.72)):
                self.at(t, f)
                self.play(FadeIn(tr[1 + k], shift=RIGHT * 0.2), run_time=0.7)

        # ---- your turn ---------------------------------------------------------------------------------------------------------
        yt = self.your_turn("1)  A plane cuts x at ½, y at ⅓, and is parallel to z. Miller indices?\n"
                            "2)  A direction goes from (1, 1, 0) to (0, 0, ½). Miller indices?").move_to(UP * 1.2)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(5, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        ans = self.math_lines([r"\text{1) intercepts } \tfrac12,\ \tfrac13,\ \infty \ \to\ \text{reciprocals } 2,\ 3,\ 0 \ \to\ (2\,3\,0)",
                               r"\text{2) } (0-1,\ 0-1,\ \tfrac12-0) = (-1,\ -1,\ \tfrac12)",
                               r"\times 2:\ (-2,\ -2,\ 1) \ \to\ [\bar{2}\,\bar{2}\,1]"],
                              x0=-5.8, top=0.9, size=44, w=11.6, buff=0.45)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.2), run_time=0.5)
            self.run_lines(t, ans, [0.05, 0.4, 0.75], run=1.0)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        st = self.table(["step", "directions [u v w]", "planes (h k l)"],
                        [["1", "tail and head", "intercepts (∞ if parallel)"], ["2", "head − tail", "reciprocals"],
                         ["3", "clear fractions", "clear fractions"], ["4", "[square brackets]", "(round brackets)"]],
                        [1.0, 4.6, 5.6], size=30).move_to(UP * 0.4)
        note = T("bar = negative  ·  plane through O → move the origin", 28, GOLD, BOLD).next_to(st, DOWN, buff=0.45)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(6, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in st[2:]], lag_ratio=0.35), run_time=rt(t.duration * 0.5, 1.5))
            self.at(t, 0.7)
            self.play(FadeIn(note), run_time=0.6)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 2F", "#5DADE2", 28), T("Linear & planar density", 60, WHITE, HEAVY),
                     T("how many atoms on a line, or on a plane?", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

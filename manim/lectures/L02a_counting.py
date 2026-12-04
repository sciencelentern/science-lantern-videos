"""Metallurgy Lecture 02, Workshop 2A: counting atoms in a unit cell (16:9, narrated, step by step).

    cd manim/lectures
    manim L02a_counting.py L02aCounting
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-02a_counting-atoms-in-a-unit-cell_EN_16x9.mp4 \
        --clips media/videos/L02a_counting/1080p30/L02aCounting.mp4 --srt media/videos/L02a_counting/1080p30/L02aCounting.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
from met_workshop import *

NA_C, CL_C = "#A569BD", "#48C9B0"

N = {
    "intro": "In lecture two, we said that a body-centred cubic cell holds two atoms, and a face-centred cubic cell holds "
             "four. But where do those numbers come from? In this workshop, we'll work it out slowly, step by step, with "
             "worked examples. It's exactly the kind of question you'll meet in exams.",
    "map": "This is the first of six workshops for lecture two. Today: counting atoms in a unit cell. Next, we'll relate "
           "the cell size to the atomic radius, then packing, density, Miller indices, and linear and planar density.",
    "idea": "Here is the key idea. Unit cells are stacked side by side, with no gaps, like bricks. So an atom sitting on "
            "the boundary of a cell is shared with the neighbouring cells. Only the part of the atom inside our cell "
            "counts.",
    "tile": "Let's start in two dimensions, where it's easy to see. Here is a floor of square tiles, with an atom at every "
            "corner. Pick one tile. Now look at one of its corner atoms. That atom touches four tiles at once.",
    "tile2": "So the atom is cut into four quarters, one quarter for each tile. Our tile gets only one quarter of it.",
    "tile3": "Our tile has four corners, and each corner gives it one quarter of an atom. Four times one quarter equals "
             "one. So in two dimensions, this tile contains exactly one atom.",
    "corner": "Now, three dimensions. Stack cubes: four in the bottom layer, and four more on top. Right in the middle, "
              "where all eight cubes meet, there is one corner atom. It is shared by all eight cubes.",
    "corner2": "Pull the cubes apart, and each cube takes away one eighth of the atom. So, in a cubic cell, an atom at a "
               "corner counts as one eighth.",
    "edge": "Next, an atom in the middle of an edge. Along one edge, four cubes meet. Pull them apart, and each cube takes "
            "one quarter. An edge atom counts as one quarter.",
    "face": "An atom in the centre of a face is shared by only two cubes, one on each side of the face. Each cube gets one "
            "half.",
    "inside": "And an atom completely inside the cube is not shared at all. It counts as one whole atom.",
    "rule": "So here is the rule we'll use in every problem. Corner: one eighth. Edge: one quarter. Face: one half. "
            "Inside: one. Write this down. You'll need it.",
    "method": "And here is the method, in four steps. Step one: find every atom position in the cell. Step two: write "
              "the share for each type of position. Step three: multiply the number of atoms by their share. Step four: "
              "add everything up.",
    "sc1": "Example one: simple cubic. Step one: where are the atoms? Only at the corners of the cube. Let's count them "
           "together. One, two, three, four, five, six, seven, eight. Eight corner atoms.",
    "sc2": "Step two: each corner atom counts as one eighth. Step three: eight atoms, times one eighth, equals one. "
           "Step four: there's nothing else to add. So a simple cubic cell contains one atom.",
    "bcc1": "Example two: body-centred cubic. Step one: the eight corners again, in grey. Plus one more atom, in red, in "
            "the very centre of the cube.",
    "bcc2": "Step two: the corner atoms count one eighth each. The centre atom is completely inside, so it counts as "
            "one. Step three: eight times one eighth gives one. One times one gives one. Step four: one plus one. "
            "A BCC cell contains two atoms.",
    "fcc1": "Example three: face-centred cubic. Step one: the eight corners, plus one atom, in gold, at the centre of each "
            "face. A cube has six faces: front and back, left and right, top and bottom. So six face atoms.",
    "fcc2": "Step two: corners count one eighth, faces count one half. Step three: eight times one eighth gives one. Six "
            "times one half gives three. Step four: one plus three. An FCC cell contains four atoms.",
    "check": "Here's a quick check that helps in exams. The total must be a whole number. If you ever find two and a "
             "half atoms in a cell, you've missed a position, or used the wrong share.",
    "hcp1": "Example four: the hexagonal cell. And here is a classic trap. Its corners are not shared by eight cells. Look "
            "from above: at each corner of a hexagon, three hexagonal prisms meet. Add the layer above, or below, and "
            "that's six prisms. So in a hexagonal cell, a corner atom counts as one sixth.",
    "hcp2": "Now the four steps. Step one: twelve corners, six on top and six on the bottom. Two face centres, in the "
            "middle of the top and bottom hexagons. And three atoms fully inside.",
    "hcp3": "Steps two and three: twelve times one sixth gives two. Two times one half gives one. Three times one gives "
            "three. Step four: two plus one plus three. A hexagonal close-packed cell contains six atoms.",
    "nacl1": "Now an exam-style example: table salt, sodium chloride. The sodium ions, in purple, sit at the corners and "
             "the face centres. The chloride ions, in green, sit at the middle of every edge, and at the body centre. "
             "How many of each belong to one cell?",
    "nacl2": "Sodium first. Eight corners times one eighth gives one. Six faces times one half gives three. One plus three: "
             "four sodium ions.",
    "nacl3": "Now chloride. A cube has twelve edges. Twelve times one quarter gives three. Plus one in the centre: four "
             "chloride ions. Four sodium and four chloride: a one to one ratio, exactly the formula N a C l. Checking "
             "the formula is a great way to confirm your answer.",
    "try_q": "Your turn. In caesium chloride, the chloride ions sit at the eight corners, and one caesium ion sits at the "
             "body centre. How many of each ion belong to one cell? Pause the video, and use the four steps.",
    "try_a": "Chloride: eight corners times one eighth: one ion. Caesium: one ion, fully inside. One to one, so C s C l. "
             "And careful: it looks like BCC, but the corner and centre atoms are different elements. So it's really a "
             "simple cubic arrangement of two kinds of ions.",
    "summary": "Let's summarise. In a cubic cell, a corner counts one eighth, an edge one quarter, a face one half, and an "
               "atom inside counts one. In a hexagonal cell, a corner counts one sixth. Use the four steps every time, and "
               "check that you get a whole number, and the right chemical formula.",
    "next": "In workshop two B, we'll use geometry, step by step, to connect the cell size a to the atomic radius R, for "
            "simple cubic, BCC and FCC. This is The Science Lantern.",
}
CAPS = {
    "sc2": "Step 2: each corner counts 1/8. Step 3: 8 × 1/8 = 1. Step 4: nothing else to add. Simple cubic: 1 atom per cell.",
    "bcc2": "Step 2: corners 1/8, centre 1. Step 3: 8 × 1/8 = 1 and 1 × 1 = 1. Step 4: 1 + 1 = 2 atoms per BCC cell.",
    "fcc2": "Step 2: corners 1/8, faces 1/2. Step 3: 8 × 1/8 = 1 and 6 × 1/2 = 3. Step 4: 1 + 3 = 4 atoms per FCC cell.",
    "hcp3": "12 × 1/6 = 2, 2 × 1/2 = 1, 3 × 1 = 3. Total: 2 + 1 + 3 = 6 atoms per HCP cell.",
    "nacl2": "Sodium: 8 × 1/8 = 1, plus 6 × 1/2 = 3. Total: 4 Na⁺ ions.",
    "nacl3": "Chloride: 12 edges × 1/4 = 3, plus 1 in the centre = 4 Cl⁻. 4 Na⁺ : 4 Cl⁻ = 1 : 1, the formula NaCl.",
    "try_a": "Cl⁻: 8 × 1/8 = 1. Cs⁺: 1 inside. 1 : 1, so CsCl. It looks like BCC, but the two sites hold different ions: "
             "it's simple cubic with two kinds of ions.",
}

TH, PH = -0.5, 0.42


class L02aCounting(Workshop):
    NUM, LETTER = 2, "A"
    TITLE, SUBTITLE = "Counting Atoms in a Unit Cell", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 3 & 12",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 3",
               "W.D. Callister, Fundamentals of Materials Science and Engineering, 5th ed., Wiley (2001): rock salt and CsCl structures"]

    # ---- exploded-block picture: cubes sharing one atom ---------------------------------------------------------
    def explode(self, offsets, atom, label, e, s=1.25, c=LEFT * 3.3 + DOWN * 0.2, show_whole=None):
        g = VGroup()
        atom = np.array(atom, float)
        items = []
        arr = np.array(offsets, float)
        split = np.array([0.0 if np.allclose(arr[:, k], arr[0, k]) else 1.0 for k in range(3)])
        for o in offsets:
            o = np.array(o, float)
            sign = np.sign(o + 0.5) * split
            d = sign * e
            ctr = o + 0.5 + d
            _, depth = proj(ctr, TH, PH, s, c)
            items.append((depth, o, d))
        whole = e < 0.02 if show_whole is None else show_whole
        for depth, o, d in sorted(items, key=lambda x: -x[0]):
            g.add(cube_lines(o + d, TH, PH, s, c, center=(0, 0, 0), dim_back=False, width=2.5))
            if not whole:
                p = proj(atom + d + np.sign(d) * 0.17, TH, PH, s, c)[0]
                piece = ball(p, 0.16 * s, GOLD)
                g.add(piece)
                if e > 0.25:
                    g.add(MathTex(label, font_size=30, color=GOLD).next_to(piece, UP, buff=0.04))
        if whole:
            g.add(ball(proj(atom, TH, PH, s, c)[0], 0.3 * s, GOLD))
        return g

    def construct(self):
        self.setup_lecture()

        # ---- title ---------------------------------------------------------------------------------------------
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)

        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][0], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- 1. the idea: shared atoms ----------------------------------------------------------------------------
        bricks = VGroup()
        for j in range(3):
            for i in range(5):
                bricks.add(Square(1.3, stroke_color=GREY_B, stroke_width=3).move_to(np.array([(i - 2) * 1.3, (j - 1) * 1.3 - 0.2, 0])))
        bdots = VGroup(*[ball(np.array([(i - 2.5) * 1.3, (j - 1.5) * 1.3 - 0.2, 0]), 0.2, C_CORNER) for i in range(6) for j in range(4)])
        mine = bricks[7].copy().set_stroke(GOLD, 7)
        idea_t = T("an atom on the boundary is shared with the neighbours", 28, GOLD, BOLD).move_to(DOWN * 2.45)
        with self.say("idea") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Shared atoms")
            self.play(LaggedStart(*[Create(b) for b in bricks], lag_ratio=0.05), run_time=1.5)
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in bdots], lag_ratio=0.03), run_time=1.2)
            self.at(t, 0.45)
            self.play(Create(mine), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(idea_t), run_time=0.6)

        # ---- 2D tile ------------------------------------------------------------------------------------------------
        a2 = 2.0
        cen2 = LEFT * 3.2 + DOWN * 0.1
        tiles = VGroup(*[Square(a2, stroke_color=GREY_B, stroke_width=3).move_to(cen2 + np.array([(i - 0.5) * a2, (j - 0.5) * a2, 0]))
                         for i in range(2) for j in range(2)])
        mytile = tiles[3].copy().set_stroke(GOLD, 7)            # top-right tile
        pivot = cen2
        whole = ball(pivot, 0.55, C_CORNER)
        qcols = [GOLD, "#5DADE2", "#58D68D", "#EC7063"]
        quarters = VGroup(*[Sector(radius=0.55, angle=PI / 2, start_angle=k * PI / 2, fill_color=qcols[k], fill_opacity=0.95,
                                   stroke_color=BLACK, stroke_width=2).move_arc_center_to(pivot) for k in range(4)])
        touch = T("touches 4 tiles", 28, WHITE, BOLD).move_to(RIGHT * 3.2 + UP * 1.6)
        with self.say("tile") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(LaggedStart(*[Create(s_) for s_ in tiles], lag_ratio=0.2), run_time=1.2)
            self.play(Create(mytile), run_time=0.6)
            self.at(t, 0.5)
            self.play(FadeIn(whole, scale=0.5), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(touch), *[Indicate(s_, color=WHITE, scale_factor=1.02) for s_ in tiles], run_time=1.0)

        out = [quarters[k].copy().shift(0.42 * np.array([np.cos(k * PI / 2 + PI / 4), np.sin(k * PI / 2 + PI / 4), 0])) for k in range(4)]
        q_lab = MathTex(r"\tfrac14", font_size=40, color=GOLD).next_to(out[0], UR, buff=0.05)
        cut_t = T("each tile gets one quarter", 28, GOLD, BOLD).move_to(RIGHT * 3.2 + UP * 0.8)
        with self.say("tile2") as t:
            self.remove(whole)
            self.add(quarters)
            self.play(*[Transform(quarters[k], out[k]) for k in range(4)], run_time=1.4)
            self.play(FadeIn(q_lab), FadeIn(cut_t), run_time=0.6)

        corners2 = [cen2 + np.array([0, 0, 0]), cen2 + np.array([a2, 0, 0]), cen2 + np.array([0, a2, 0]), cen2 + np.array([a2, a2, 0])]
        starts = [0, PI / 2, -PI / 2, PI]
        mq = VGroup(*[Sector(radius=0.4, angle=PI / 2, start_angle=st, fill_color=GOLD, fill_opacity=0.95, stroke_color=BLACK, stroke_width=2).move_arc_center_to(p)
                      for p, st in zip(corners2, starts)])
        eq2 = MathTex(r"4 \times \tfrac14 = 1 \text{ atom per tile}", font_size=46).move_to(RIGHT * 3.2 + DOWN * 0.8)
        with self.say("tile3") as t:
            self.play(FadeOut(quarters), FadeOut(q_lab), FadeOut(touch), run_time=0.5)
            for k in range(4):
                self.play(FadeIn(mq[k], scale=0.5), run_time=0.5)
                self.wait(0.3)
            self.at(t, 0.55)
            self.play(Write(eq2), run_time=1.5)

        # ---- 3D corner: 8 cubes ---------------------------------------------------------------------------------
        offs8 = [np.array([i, j, k], float) for i in (-1, 0) for j in (-1, 0) for k in (-1, 0)]
        e = ValueTracker(0.0)
        blk = always_redraw(lambda: self.explode(offs8, (0, 0, 0), r"\tfrac18", e.get_value(), s=1.05))
        rule_c = VGroup(T("corner atom", 30, WHITE, BOLD), T("shared by 8 cubes", 28, GREY_A),
                        MathTex(r"\Rightarrow \ \tfrac18 \text{ each}", font_size=48, color=GOLD)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("corner") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(2, "Who owns which part?")
            self.add(blk)
            self.play(FadeIn(blk), run_time=1.0)
            self.at(t, 0.5)
            self.play(FadeIn(rule_c[0]), FadeIn(rule_c[1]), run_time=0.7)
        with self.say("corner2") as t:
            self.play(e.animate.set_value(0.95), run_time=2.0)
            self.at(t, 0.55)
            self.play(Write(rule_c[2]), run_time=1.2)

        blk.clear_updaters()
        offs4 = [np.array([i, j, 0], float) for i in (-1, 0) for j in (-1, 0)]
        e2 = ValueTracker(0.0)
        blk_e = always_redraw(lambda: self.explode(offs4, (0, 0, 0.5), r"\tfrac14", e2.get_value(), s=1.5))
        rule_e = VGroup(T("edge atom", 30, WHITE, BOLD), T("shared by 4 cubes", 28, GREY_A),
                        MathTex(r"\Rightarrow \ \tfrac14 \text{ each}", font_size=48, color=C_EDGE)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("edge") as t:
            self.play(FadeOut(blk), FadeOut(rule_c), run_time=0.5)
            self.add(blk_e)
            self.play(FadeIn(rule_e[0]), FadeIn(rule_e[1]), run_time=0.7)
            self.at(t, 0.35)
            self.play(e2.animate.set_value(0.55), run_time=1.8)
            self.play(Write(rule_e[2]), run_time=1.0)

        blk_e.clear_updaters()
        offs2 = [np.array([i, 0, 0], float) for i in (-1, 0)]
        e3 = ValueTracker(0.0)
        blk_f = always_redraw(lambda: self.explode(offs2, (0, 0.5, 0.5), r"\tfrac12", e3.get_value(), s=1.7))
        rule_f = VGroup(T("face atom", 30, WHITE, BOLD), T("shared by 2 cubes", 28, GREY_A),
                        MathTex(r"\Rightarrow \ \tfrac12 \text{ each}", font_size=48, color=C_FACE)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("face") as t:
            self.play(FadeOut(blk_e), FadeOut(rule_e), run_time=0.5)
            self.add(blk_f)
            self.play(FadeIn(rule_f[0]), FadeIn(rule_f[1]), run_time=0.7)
            self.play(e3.animate.set_value(0.6), run_time=1.6)
            self.play(Write(rule_f[2]), run_time=1.0)

        blk_f.clear_updaters()
        one = cell([((0.5, 0.5, 0.5), C_INSIDE, 0.16)], TH, PH, s=2.4, c=LEFT * 3.3 + DOWN * 0.2)
        rule_i = VGroup(T("atom inside", 30, WHITE, BOLD), T("not shared", 28, GREY_A),
                        MathTex(r"\Rightarrow \ 1", font_size=48, color=C_INSIDE)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("inside") as t:
            self.play(FadeOut(blk_f), FadeOut(rule_f), run_time=0.5)
            self.play(FadeIn(one), FadeIn(rule_i[0]), FadeIn(rule_i[1]), run_time=0.8)
            self.play(Write(rule_i[2]), run_time=0.8)

        # ---- the rule + method ---------------------------------------------------------------------------------
        tbl = self.table(["position", "shared by", "counts as"],
                         [["corner (cube)", "8 cells", "1/8"], ["edge", "4 cells", "1/4"], ["face", "2 cells", "1/2"], ["inside", "1 cell", "1"]],
                         [3.4, 2.6, 2.4], size=30).move_to(DOWN * 0.1)
        dots_ = VGroup(*[Dot(radius=0.13, color=col).next_to(tbl[2 + k][0], LEFT, buff=0.25) for k, col in enumerate((C_CORNER, C_EDGE, C_FACE, C_INSIDE))])
        with self.say("rule") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(3, "The rule")
            self.play(FadeIn(tbl[0]), Create(tbl[1]), run_time=0.6)
            for k, r in enumerate(tbl[2:]):
                self.play(FadeIn(r, shift=RIGHT * 0.2), FadeIn(dots_[k]), run_time=0.6)
                self.wait(rt(t.duration * 0.12, 0.3))

        mc = self.method_card(["find every atom position", "write the share of each type", "multiply: number × share", "add everything up"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.play(FadeOut(tbl), FadeOut(dots_), run_time=0.5)
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, r in enumerate(mc[1][1]):
                self.at(t, 0.12 + 0.2 * k)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- worked examples --------------------------------------------------------------------------------------
        CC = LEFT * 3.4 + DOWN * 0.25
        S = 2.6

        def corner_numbers():
            g = VGroup()
            for k, v in enumerate(CORNERS):
                p = screen(v, TH, PH, S, CC)
                d = p - CC
                g.add(T(str(k + 1), 24, WHITE, HEAVY).move_to(p + 0.42 * d / np.linalg.norm(d)))
            return g

        corner_sites = [(v, C_CORNER, 0.09) for v in CORNERS]
        sc = cell(corner_sites, TH, PH, S, CC)
        nums = corner_numbers()
        h1 = self.ex_head("EXAMPLE 1", "Simple cubic (SC)")
        s1 = self.step_row(1, "positions: 8 corners", 1.6)
        with self.say("sc1") as t:
            self.play(FadeOut(mc), run_time=0.5)
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(sc), FadeIn(h1), run_time=0.8)
            self.at(t, 0.15)
            self.play(FadeIn(s1, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.45)
            for k in range(8):
                self.play(FadeIn(nums[k], scale=1.5), run_time=0.35)
                self.wait(0.15)

        s2 = self.step_row(2, "corner share = 1/8", 0.8)
        s3 = VGroup(self.step_row(3, "multiply:", 0.0), MathTex(r"8 \times \tfrac18 = 1", font_size=42)).arrange(RIGHT, buff=0.3)
        s3.move_to([0.4 + s3.width / 2, 0.0, 0])
        s4 = self.step_row(4, "add: nothing else", -0.8)
        r1 = self.result_box(r"n_{SC} = 1 \text{ atom / cell}")
        with self.say("sc2") as t:
            self.play(FadeIn(s2, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(s3, shift=RIGHT * 0.2), run_time=0.8)
            self.at(t, 0.6)
            self.play(FadeIn(s4, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(r1, scale=1.2), run_time=0.7)

        # BCC
        bcc = cell(corner_sites + [(CENTRE[0], C_INSIDE, 0.13)], TH, PH, S, CC)
        h2 = self.ex_head("EXAMPLE 2", "Body-centred cubic (BCC)")
        b1 = self.step_row(1, "8 corners + 1 centre", 1.6)
        with self.say("bcc1") as t:
            self.play(FadeOut(VGroup(sc, nums, h1, s1, s2, s3, s4, r1)), run_time=0.5)
            self.play(FadeIn(bcc), FadeIn(h2), run_time=0.8)
            self.play(FadeIn(b1, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.55)
            ring = Circle(0.5, stroke_color=C_INSIDE, stroke_width=5).move_to(screen(CENTRE[0], TH, PH, S, CC))
            self.play(Create(ring), run_time=0.6)
            self.play(FadeOut(ring), run_time=0.4)

        b2 = self.step_row(2, "corner 1/8,  centre 1", 0.8)
        b3 = VGroup(self.step_row(3, "multiply:", 0.0), MathTex(r"8\times\tfrac18 = 1", font_size=36), MathTex(r"1\times1=1", font_size=36)).arrange(RIGHT, buff=0.3)
        fitw(b3, 6.4)
        b3.move_to([0.4 + b3.width / 2, 0.0, 0])
        b4 = VGroup(self.step_row(4, "add:", -0.8), MathTex(r"1 + 1 = 2", font_size=42)).arrange(RIGHT, buff=0.3)
        b4.move_to([0.4 + b4.width / 2, -0.8, 0])
        r2 = self.result_box(r"n_{BCC} = 2 \text{ atoms / cell}")
        with self.say("bcc2") as t:
            self.play(FadeIn(b2, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.35)
            self.play(FadeIn(b3[0]), FadeIn(b3[1]), run_time=0.7)
            self.play(FadeIn(b3[2]), run_time=0.6)
            self.at(t, 0.7)
            self.play(FadeIn(b4, shift=RIGHT * 0.2), run_time=0.6)
            self.play(FadeIn(r2, scale=1.2), run_time=0.7)

        # FCC
        face_names = ["bottom", "top", "front", "back", "left", "right"]
        fcc = cell(corner_sites + [(f, C_FACE, 0.11) for f in FACES], TH, PH, S, CC)
        h3 = self.ex_head("EXAMPLE 3", "Face-centred cubic (FCC)")
        f1 = self.step_row(1, "8 corners + 6 face centres", 1.6)
        flabels = VGroup()
        for f, nm in zip(FACES, face_names):
            p = screen(f, TH, PH, S, CC)
            d = p - CC
            if np.linalg.norm(d) < 0.3:
                d = np.array([0.3, -0.3, 0])
            flabels.add(T(nm, 20, GOLD, BOLD).move_to(p + 0.45 * d / np.linalg.norm(d) + DOWN * 0.05))
        with self.say("fcc1") as t:
            self.play(FadeOut(VGroup(bcc, h2, b1, b2, b3, b4, r2)), run_time=0.5)
            self.play(FadeIn(fcc), FadeIn(h3), run_time=0.8)
            self.play(FadeIn(f1, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.45)
            for k in (2, 3, 4, 5, 1, 0):
                self.play(FadeIn(flabels[k]), run_time=0.4)
                self.wait(0.25)

        f2 = self.step_row(2, "corner 1/8,  face 1/2", 0.8)
        f3 = VGroup(self.step_row(3, "multiply:", 0.0), MathTex(r"8\times\tfrac18 = 1", font_size=36), MathTex(r"6\times\tfrac12=3", font_size=36)).arrange(RIGHT, buff=0.3)
        fitw(f3, 6.4)
        f3.move_to([0.4 + f3.width / 2, 0.0, 0])
        f4 = VGroup(self.step_row(4, "add:", -0.8), MathTex(r"1 + 3 = 4", font_size=42)).arrange(RIGHT, buff=0.3)
        f4.move_to([0.4 + f4.width / 2, -0.8, 0])
        r3 = self.result_box(r"n_{FCC} = 4 \text{ atoms / cell}")
        with self.say("fcc2") as t:
            self.play(FadeOut(flabels), FadeIn(f2, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(f3[0]), FadeIn(f3[1]), run_time=0.7)
            self.at(t, 0.5)
            self.play(FadeIn(f3[2]), run_time=0.6)
            self.at(t, 0.72)
            self.play(FadeIn(f4, shift=RIGHT * 0.2), run_time=0.6)
            self.play(FadeIn(r3, scale=1.2), run_time=0.7)

        chk = VGroup(chip("EXAM TIP", "#EC7063", 26, WHITE), T("the total must be a whole number", 34, WHITE, HEAVY),
                     T("2.5 atoms?  you missed a position, or used a wrong share", 26, GREY_A)).arrange(DOWN, buff=0.35).move_to(UP * 0.2)
        with self.say("check") as t:
            self.play(FadeOut(VGroup(fcc, h3, f1, f2, f3, f4, r3)), run_time=0.5)
            self.play(FadeIn(chk[0]), FadeIn(chk[1], shift=UP * 0.2), run_time=0.8)
            self.at(t, 0.5)
            self.play(FadeIn(chk[2]), run_time=0.6)

        # HCP: top view first
        hexr = 1.0
        def hexagon(cn, col, op=0.25):
            return RegularPolygon(6, start_angle=0, fill_color=col, fill_opacity=op, stroke_color=WHITE, stroke_width=3).scale(hexr).move_to(cn)
        V0 = LEFT * 3.3 + DOWN * 0.1
        cens = [V0 + hexr * np.array([np.cos(a_), np.sin(a_), 0]) for a_ in (PI, PI / 3, -PI / 3)]
        hexes = VGroup(*[hexagon(cn, col) for cn, col in zip(cens, ("#5DADE2", GOLD, "#58D68D"))])
        vdot = ball(V0, 0.22, C_CORNER)
        top_t = T("seen from above", 24, GREY_A).next_to(hexes, UP, buff=0.3)
        h4 = self.ex_head("EXAMPLE 4", "Hexagonal close-packed (HCP)")
        trap = VGroup(chip("TRAP", "#EC7063", 24, WHITE), T("hexagonal corners are not 1/8!", 28, WHITE, BOLD)).arrange(RIGHT, buff=0.25)
        fitw(trap, 6.4)
        trap.move_to([0.4 + trap.width / 2, 1.6, 0])
        hx = VGroup(T("3 prisms meet at a corner", 26, WHITE, BOLD), T("× 2 layers (above and below)", 26, GREY_A),
                    MathTex(r"= 6 \ \Rightarrow \ \text{corner counts } \tfrac16", font_size=44, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        hx.move_to([0.4 + hx.width / 2, -0.5, 0])
        with self.say("hcp1") as t:
            self.play(FadeOut(chk), run_time=0.5)
            self.play(FadeIn(h4), FadeIn(trap), run_time=0.7)
            self.at(t, 0.3)
            self.play(LaggedStart(*[DrawBorderThenFill(h_) for h_ in hexes], lag_ratio=0.3), FadeIn(top_t), run_time=1.5)
            self.play(FadeIn(vdot, scale=0.4), run_time=0.5)
            self.play(FadeIn(hx[0]), run_time=0.6)
            self.at(t, 0.68)
            self.play(FadeIn(hx[1]), run_time=0.6)
            self.at(t, 0.85)
            self.play(Write(hx[2]), run_time=1.0)

        # HCP cell with coloured positions
        ch = 1.633
        hexv = [np.array([np.cos(k * PI / 3), np.sin(k * PI / 3), 0]) for k in range(6)]
        hs, hcen = 1.25, LEFT * 3.4 + DOWN * 0.3
        thh, phh = -0.25, 0.42
        Ph = lambda v: proj(np.array(v, float) - np.array([0, 0, ch / 2]), thh, phh, hs, hcen)
        def hcp_draw():
            g = VGroup()
            for z in (0, ch):
                for k in range(6):
                    g.add(Line(Ph(hexv[k] + [0, 0, z])[0], Ph(hexv[(k + 1) % 6] + [0, 0, z])[0], stroke_color=GREY_B, stroke_width=3))
            for k in range(6):
                g.add(Line(Ph(hexv[k])[0], Ph(hexv[k] + [0, 0, ch])[0], stroke_color=GREY_B, stroke_width=2.5, stroke_opacity=0.7))
            pts = [(hexv[k] + [0, 0, z], C_CORNER, 0.14) for z in (0, ch) for k in range(6)]
            pts += [(np.array([0, 0, z]), C_FACE, 0.15) for z in (0, ch)]
            pts += [(np.array([np.cos(PI / 6 + k * 2 * PI / 3) / np.sqrt(3), np.sin(PI / 6 + k * 2 * PI / 3) / np.sqrt(3), ch / 2]), C_INSIDE, 0.15) for k in range(3)]
            items = []
            for v, col, r in pts:
                pt, d = Ph(v)
                items.append((d, ball(pt, r * hs, col)))
            for d, b in sorted(items, key=lambda x: -x[0]):
                g.add(b)
            return g
        hc = hcp_draw()
        key = VGroup(*[VGroup(Dot(radius=0.12, color=c_), T(t_, 22, WHITE, BOLD)).arrange(RIGHT, buff=0.15) for c_, t_ in
                       ((C_CORNER, "12 corners"), (C_FACE, "2 face centres"), (C_INSIDE, "3 inside"))]).arrange(RIGHT, buff=0.35)
        key.move_to(LEFT * 3.4 + DOWN * 2.45)
        k1 = self.step_row(1, "12 corners, 2 face centres, 3 inside", 1.75)
        with self.say("hcp2") as t:
            self.play(FadeOut(VGroup(hexes, vdot, top_t, trap, hx)), run_time=0.5)
            self.play(FadeIn(hc), run_time=0.8)
            self.play(FadeIn(k1, shift=RIGHT * 0.2), run_time=0.6)
            for k in range(3):
                self.at(t, 0.25 + 0.25 * k)
                self.play(FadeIn(key[k], shift=UP * 0.2), run_time=0.5)

        k23 = VGroup(MathTex(r"12 \times \tfrac16 = 2", font_size=42), MathTex(r"2 \times \tfrac12 = 1", font_size=42),
                     MathTex(r"3 \times 1 = 3", font_size=42)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        k23.move_to([1.3 + k23.width / 2, -0.2, 0])
        lab23 = self.step_row(2, "& 3:  share × number", 1.0)
        k4 = VGroup(self.step_row(4, "add:", -1.45), MathTex(r"2+1+3 = 6", font_size=42)).arrange(RIGHT, buff=0.3)
        k4.move_to([0.4 + k4.width / 2, -1.45, 0])
        r4 = self.result_box(r"n_{HCP} = 6 \text{ atoms / cell}", y=-2.35)
        with self.say("hcp3") as t:
            self.play(FadeIn(lab23), run_time=0.5)
            for k in range(3):
                self.at(t, 0.12 + 0.2 * k)
                self.play(FadeIn(k23[k], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.72)
            self.play(FadeIn(k4), run_time=0.6)
            self.play(FadeIn(r4, scale=1.2), run_time=0.7)

        # NaCl
        na = [(v, NA_C, 0.08) for v in CORNERS] + [(f, NA_C, 0.08) for f in FACES]
        cl = [(e_, CL_C, 0.12) for e_ in EDGES] + [(CENTRE[0], CL_C, 0.12)]
        nacl = cell(na + cl, TH, PH, S, CC)
        h5 = self.ex_head("EXAM-STYLE", "Sodium chloride (rock salt)")
        legend = VGroup(VGroup(Dot(radius=0.12, color=NA_C), T("Na⁺: corners + face centres", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.15),
                        VGroup(Dot(radius=0.15, color=CL_C), T("Cl⁻: edge centres + body centre", 24, WHITE, BOLD)).arrange(RIGHT, buff=0.15)
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        legend.move_to([0.4 + legend.width / 2, 1.55, 0])
        with self.say("nacl1") as t:
            self.play(FadeOut(VGroup(hc, key, h4, k1, lab23, k23, k4, r4)), run_time=0.5)
            self.set_chapter(5, "Exam-style example")
            self.play(FadeIn(nacl), FadeIn(h5), run_time=0.9)
            self.at(t, 0.15)
            self.play(FadeIn(legend[0]), run_time=0.6)
            self.at(t, 0.4)
            self.play(FadeIn(legend[1]), run_time=0.6)

        nar = VGroup(T("Na⁺", 30, NA_C, HEAVY), MathTex(r"8\times\tfrac18 + 6\times\tfrac12 = 1 + 3 = 4", font_size=40)).arrange(RIGHT, buff=0.3)
        nar.move_to([0.4 + nar.width / 2, 0.35, 0])
        with self.say("nacl2") as t:
            self.play(FadeIn(nar[0]), run_time=0.5)
            self.at(t, 0.15)
            self.play(Write(nar[1]), run_time=rt(t.duration * 0.6, 1.5))

        clr = VGroup(T("Cl⁻", 30, CL_C, HEAVY), MathTex(r"12\times\tfrac14 + 1 = 3 + 1 = 4", font_size=40)).arrange(RIGHT, buff=0.3)
        clr.move_to([0.4 + clr.width / 2, -0.55, 0])
        r5 = self.result_box(r"4\,\text{Na}^+ : 4\,\text{Cl}^- = 1:1 \ \Rightarrow\ \text{NaCl}\ \checkmark", y=-1.75, size=40)
        with self.say("nacl3") as t:
            self.play(FadeIn(clr[0]), run_time=0.5)
            self.play(Write(clr[1]), run_time=rt(t.duration * 0.3, 1.5))
            self.at(t, 0.5)
            self.play(FadeIn(r5, scale=1.15), run_time=0.8)

        # your turn: CsCl
        cs = cell([(v, CL_C, 0.1) for v in CORNERS] + [(CENTRE[0], "#F39C12", 0.15)], TH, PH, 2.0, LEFT * 4.2 + DOWN * 1.0)
        yt = self.your_turn("Caesium chloride: Cl⁻ at the 8 corners, one Cs⁺ at the body centre.\nHow many of each ion belong to one cell?").to_edge(UP, buff=0.4).shift(RIGHT * 0.4)
        pb = self.pause_badge().move_to(RIGHT * 2.2 + DOWN * 1.0)
        with self.say("try_q") as t:
            self.play(FadeOut(VGroup(nacl, h5, legend, nar, clr, r5)), run_time=0.5)
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), FadeIn(cs), run_time=0.9)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(4.0)

        ans = VGroup(MathTex(r"\text{Cl}^-:\ 8\times\tfrac18 = 1", font_size=42), MathTex(r"\text{Cs}^+:\ 1 \text{ (inside)}", font_size=42),
                     MathTex(r"1:1 \Rightarrow \text{CsCl}", font_size=44, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 1.6 + DOWN * 0.7)
        warn = T("looks like BCC, but it is simple cubic with two kinds of ions", 24, "#EC7063", BOLD).move_to(DOWN * 2.5 + RIGHT * 1.4)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), run_time=0.4)
            for k in range(3):
                self.at(t, 0.05 + 0.18 * k)
                self.play(FadeIn(ans[k], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(warn), run_time=0.7)

        # ---- summary ------------------------------------------------------------------------------------------------
        st = self.table(["position", "cubic cell", "hexagonal cell"],
                        [["corner", "1/8", "1/6"], ["edge", "1/4", "—"], ["face", "1/2", "1/2"], ["inside", "1", "1"]],
                        [2.4, 2.3, 2.8], size=28).move_to(LEFT * 3.2 + DOWN * 0.1)
        res = VGroup(T("SC = 1", 30, WHITE, BOLD), T("BCC = 2", 30, WHITE, BOLD), T("FCC = 4", 30, WHITE, BOLD), T("HCP = 6", 30, WHITE, BOLD),
                     T("check: whole number + formula", 24, GOLD, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.0 + DOWN * 0.1)
        with self.say("summary") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(7, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in st[2:]], lag_ratio=0.3), run_time=rt(t.duration * 0.35, 1.5))
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in res], lag_ratio=0.25), run_time=rt(t.duration * 0.35, 1.5))

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 2B", "#5DADE2", 28), T("Relating a and R", 60, WHITE, HEAVY),
                     MathTex(r"a = 2R \qquad a = \frac{4R}{\sqrt3} \qquad a = 2\sqrt2\,R", font_size=48, color=GOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

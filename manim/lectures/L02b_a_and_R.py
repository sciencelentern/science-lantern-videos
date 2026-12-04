"""Metallurgy Lecture 02, Workshop 2B: relating the lattice parameter a and the atomic radius R (16:9, narrated).

    cd manim/lectures
    manim L02b_a_and_R.py L02bAandR
"""
from met_workshop import *

N = {
    "intro": "In this workshop, we connect two numbers: the size of the unit cell, a, and the radius of the atoms, R. "
             "Exam questions use this all the time, because it's the first step towards density and packing. We'll go "
             "slowly, with geometry you already know: Pythagoras.",
    "map": "This is workshop two B. Last time, we counted atoms in a cell. Today: relating a and R, for simple cubic, "
           "body-centred cubic and face-centred cubic.",
    "touch": "The key idea: we treat atoms as hard spheres that touch their nearest neighbours. So the question is always "
             "the same. Along which line in the cube do the atoms touch? Then we just add up the radii along that line.",
    "pyth": "First, a quick refresher. In a right-angled triangle, the square of the long side equals the sum of the "
            "squares of the other two sides. c squared equals a squared plus b squared.",
    "face": "Let's use it on one face of the cube. The face is a square with side a. Its diagonal is the long side of a "
            "right triangle whose two short sides are both a. So the diagonal squared equals a squared plus a squared, "
            "which is two a squared. Take the square root: the face diagonal is a root two.",
    "body": "Now the body diagonal, which goes through the middle of the cube, from one corner to the opposite corner. It's "
            "the long side of another right triangle. One short side is the face diagonal, a root two. The other short "
            "side is a vertical edge, a. So the body diagonal squared equals two a squared plus a squared: three a squared. "
            "The body diagonal is a root three.",
    "lengths": "So we have three lengths to remember. The edge: a. The face diagonal: a root two. The body diagonal: a "
               "root three.",
    "sc1": "Case one: simple cubic. The atoms sit only at the corners, and neighbours touch along the cube edge. Along that "
           "edge, we cross one radius from the first atom, and one radius from the second. So the edge length a equals R "
           "plus R.",
    "sc2": "Which gives: a equals two R. That's the simplest one.",
    "bcc1": "Case two: body-centred cubic. Here's an important point: the corner atoms do not touch each other along the "
            "edge. They touch the centre atom, along the body diagonal. To see it, we slice the cube through two opposite "
            "edges. This slice is a rectangle, a wide and a root two long, and the body diagonals lie in it.",
    "bcc2": "Now count the radii along the body diagonal. One radius from the first corner atom. The full diameter of the "
            "centre atom: two R. And one radius from the far corner atom. One plus two plus one: four R.",
    "bcc3": "So the body diagonal, a root three, equals four R. Divide both sides by root three: a equals four R over root "
            "three.",
    "fcc1": "Case three: face-centred cubic. Here the atoms touch along the face diagonal. Look straight at one face. There "
            "is a corner atom, the atom at the centre of the face, and the opposite corner atom, all in a line.",
    "fcc2": "Along that face diagonal: one radius, plus one diameter, plus one radius. Again, four R. So the face diagonal, "
            "a root two, equals four R.",
    "fcc3": "Divide by root two: a equals four R over root two. And four over root two simplifies to two root two. So a "
            "equals two root two R.",
    "trap": "Exam trap! In BCC and FCC, the atoms along the cube edge do not touch. There's a gap. So never write a equals "
            "two R for BCC or FCC. That only works for simple cubic.",
    "ex1": "Worked example one. Copper is FCC, with an atomic radius of zero point one two eight nanometres. Find the "
           "lattice parameter. Step one: the structure is FCC, so atoms touch along the face diagonal. Step two: the "
           "relation is a equals two root two R.",
    "ex1b": "Step three: substitute. Two root two is about two point eight two eight. Times zero point one two eight "
            "nanometres gives zero point three six two nanometres. The measured value is zero point three six one five. "
            "Excellent agreement.",
    "ex2": "Worked example two. Iron at room temperature is BCC, with R equal to zero point one two four nanometres. Step "
           "one: BCC, so the atoms touch along the body diagonal. Step two: a equals four R over root three.",
    "ex2b": "Step three: four times zero point one two four is zero point four nine six. Divide by root three, about one "
            "point seven three two. The result: zero point two eight six four nanometres. Measured: zero point two eight "
            "six six.",
    "ex3": "Worked example three, going backwards. Aluminium is FCC, and X-ray diffraction gives a equals zero point four "
           "zero five nanometres. What is the atomic radius? Start from a equals two root two R, and rearrange: R equals "
           "a over two root two.",
    "ex3b": "Zero point four zero five divided by two point eight two eight gives zero point one four three nanometres. "
            "That's the tabulated radius of aluminium.",
    "try_q": "Your turn. Tungsten is BCC, with an atomic radius of zero point one three seven nanometres. What is its "
             "lattice parameter? Pause the video, and follow the three steps.",
    "try_a": "BCC, so the atoms touch along the body diagonal, and a equals four R over root three. Four times zero point "
             "one three seven is zero point five four eight. Divided by one point seven three two: zero point three one six "
             "nanometres. The measured value is zero point three one six five.",
    "summary": "Let's summarise. Simple cubic: atoms touch along the edge, so a equals two R. BCC: along the body "
               "diagonal, so a root three equals four R. FCC: along the face diagonal, so a root two equals four R, and a "
               "equals two root two R. Always ask first: where do the atoms touch?",
    "next": "In workshop two C, we'll use these relations to find the coordination number and the atomic packing factor, "
            "step by step. This is The Science Lantern.",
}
CAPS = {
    "face": "The face is a square of side a. Diagonal² = a² + a² = 2a², so the face diagonal = a√2.",
    "body": "Body diagonal: legs a√2 (face diagonal) and a (edge). Diagonal² = 2a² + a² = 3a², so the body diagonal = a√3.",
    "bcc3": "Body diagonal a√3 = 4R, so a = 4R/√3.",
    "fcc3": "a = 4R/√2 = 2√2·R.",
    "ex1b": "a = 2√2 × 0.128 nm ≈ 2.828 × 0.128 = 0.362 nm. Measured: 0.3615 nm.",
    "ex2b": "a = 4 × 0.124 / √3 = 0.496 / 1.732 = 0.2864 nm. Measured: 0.2866 nm.",
    "ex3b": "R = 0.405 / 2.828 = 0.143 nm: the tabulated radius of aluminium.",
    "try_a": "BCC: a = 4R/√3 = 4 × 0.137 / 1.732 = 0.548 / 1.732 ≈ 0.316 nm. Measured: 0.3165 nm.",
}

TH, PH = -0.5, 0.42


class L02bAandR(Workshop):
    NUM, LETTER = 2, "B"
    TITLE, SUBTITLE = "Relating a and R", "workshop: geometry step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 3",
               "Atomic radii (Cu 0.128, Fe 0.124, Al 0.143, W 0.137 nm): Callister, Table 3.1",
               "Lattice parameters (Cu 0.3615, α-Fe 0.2866, Al 0.4049, W 0.3165 nm): CRC Handbook of Chemistry and Physics, 97th ed. (2016)"]

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][1], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- the key idea -----------------------------------------------------------------------------------------
        bs = VGroup(*[Circle(0.8, fill_color=C_CORNER, fill_opacity=1, stroke_color=BLACK, stroke_width=2).move_to(LEFT * 1.6 * (1 - k)) for k in range(3)]).move_to(UP * 0.5)
        rad = VGroup(*[Line(bs[k].get_center(), bs[k].get_center() + RIGHT * 0.8, stroke_color=GOLD, stroke_width=5) for k in range(3)])
        rl = VGroup(*[MathTex("R", font_size=36, color=GOLD).next_to(r, UP, buff=0.05) for r in rad])
        q = T("Where do the atoms touch?  →  add up the radii along that line", 30, GOLD, HEAVY).move_to(DOWN * 1.7)
        with self.say("touch") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The key idea")
            self.play(LaggedStart(*[FadeIn(b, scale=0.6) for b in bs], lag_ratio=0.3), run_time=1.2)
            self.play(LaggedStart(*[Create(r) for r in rad], lag_ratio=0.3), FadeIn(rl), run_time=1.2)
            self.at(t, 0.45)
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.8)

        # ---- Pythagoras ---------------------------------------------------------------------------------------------
        A, B, C = LEFT * 4.6 + DOWN * 1.4, LEFT * 1.4 + DOWN * 1.4, LEFT * 1.4 + UP * 1.2
        tri = Polygon(A, B, C, stroke_color=WHITE, stroke_width=4)
        ra = RightAngle(Line(B, A), Line(B, C), length=0.3, stroke_color=WHITE)
        la = MathTex("a", font_size=44).next_to(Line(A, B), DOWN, buff=0.15)
        lb = MathTex("b", font_size=44).next_to(Line(B, C), RIGHT, buff=0.15)
        lc = MathTex("c", font_size=44, color=GOLD).move_to((A + C) / 2 + UL * 0.3)
        pyth = MathTex("c^2 = a^2 + b^2", font_size=64, color=GOLD).move_to(RIGHT * 3.2)
        with self.say("pyth") as t:
            self.play(FadeOut(VGroup(bs, rad, rl, q)), run_time=0.5)
            self.set_chapter(2, "Two diagonals")
            self.play(Create(tri), Create(ra), run_time=1.2)
            self.play(FadeIn(la), FadeIn(lb), FadeIn(lc), run_time=0.6)
            self.at(t, 0.45)
            self.play(Write(pyth), run_time=1.4)

        # face diagonal on a square
        sq_c = LEFT * 3.4 + DOWN * 0.2
        sq = Square(3.2, stroke_color=WHITE, stroke_width=4).move_to(sq_c)
        dl = Line(sq.get_corner(DL), sq.get_corner(UR), stroke_color=GOLD, stroke_width=6)
        sa = MathTex("a", font_size=44).next_to(sq, DOWN, buff=0.15)
        sb = MathTex("a", font_size=44).next_to(sq, RIGHT, buff=0.15)
        dlab = MathTex("d_f", font_size=44, color=GOLD).move_to(sq_c + UL * 0.45)
        fd = VGroup(MathTex(r"d_f^2 = a^2 + a^2", font_size=46), MathTex(r"d_f^2 = 2a^2", font_size=46),
                    MathTex(r"d_f = a\sqrt{2}", font_size=56, color=GOLD)).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.0 + DOWN * 0.1)
        with self.say("face") as t:
            self.play(FadeOut(VGroup(tri, ra, la, lb, lc)), pyth.animate.scale(0.6).move_to(RIGHT * 3.0 + UP * 2.3), run_time=0.6)
            self.play(Create(sq), FadeIn(sa), FadeIn(sb), run_time=0.9)
            self.at(t, 0.2)
            self.play(Create(dl), FadeIn(dlab), run_time=0.8)
            self.at(t, 0.45)
            self.play(Write(fd[0]), run_time=1.0)
            self.at(t, 0.65)
            self.play(Write(fd[1]), run_time=0.8)
            self.at(t, 0.82)
            self.play(Write(fd[2]), run_time=0.9)

        # body diagonal on the cube
        S, CC = 2.6, LEFT * 3.4 + DOWN * 0.25
        P = lambda v: screen(v, TH, PH, S, CC)
        cube = cube_lines((0, 0, 0), TH, PH, S, CC)
        fdl = Line(P((0, 0, 0)), P((1, 1, 0)), stroke_color="#5DADE2", stroke_width=6)
        ed = Line(P((1, 1, 0)), P((1, 1, 1)), stroke_color=WHITE, stroke_width=7)
        bd = Line(P((0, 0, 0)), P((1, 1, 1)), stroke_color=GOLD, stroke_width=7)
        tri3 = Polygon(P((0, 0, 0)), P((1, 1, 0)), P((1, 1, 1)), fill_color=GOLD, fill_opacity=0.15, stroke_width=0)
        l_fd = MathTex(r"a\sqrt2", font_size=36, color="#5DADE2").next_to(fdl.get_center(), DOWN, buff=0.15)
        l_ed = MathTex("a", font_size=36).next_to(ed, RIGHT, buff=0.1)
        l_bd = MathTex("d_b", font_size=36, color=GOLD).next_to(bd.get_center(), UL, buff=0.1)
        bdq = VGroup(MathTex(r"d_b^2 = (a\sqrt2)^2 + a^2", font_size=44), MathTex(r"d_b^2 = 2a^2 + a^2 = 3a^2", font_size=44),
                     MathTex(r"d_b = a\sqrt{3}", font_size=56, color=GOLD)).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.0 + DOWN * 0.1)
        with self.say("body") as t:
            self.play(FadeOut(VGroup(sq, dl, sa, sb, dlab, fd)), run_time=0.5)
            self.play(Create(cube), run_time=1.0)
            self.at(t, 0.15)
            self.play(Create(bd), FadeIn(l_bd), run_time=0.8)
            self.at(t, 0.35)
            self.play(Create(fdl), FadeIn(l_fd), run_time=0.8)
            self.at(t, 0.5)
            self.play(Create(ed), FadeIn(l_ed), FadeIn(tri3), run_time=0.8)
            self.at(t, 0.62)
            self.play(Write(bdq[0]), run_time=1.0)
            self.at(t, 0.78)
            self.play(Write(bdq[1]), run_time=1.0)
            self.at(t, 0.9)
            self.play(Write(bdq[2]), run_time=0.8)

        lens = self.table(["line", "length"], [["edge", "a"], ["face diagonal", "a√2"], ["body diagonal", "a√3"]], [3.4, 2.6], size=34).move_to(DOWN * 0.1)
        with self.say("lengths") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(FadeIn(lens[0]), Create(lens[1]), run_time=0.6)
            for r in lens[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
                self.wait(0.6)

        # ---- SC -----------------------------------------------------------------------------------------------------
        L2 = LEFT * 3.4 + DOWN * 0.3
        a_sc = 3.2
        r_sc = a_sc / 2
        sqs = Square(a_sc, stroke_color=WHITE, stroke_width=3).move_to(L2)
        circs = VGroup(*[Circle(r_sc, fill_color=C_CORNER, fill_opacity=0.55, stroke_color=WHITE, stroke_width=2).move_to(sqs.get_corner(cn))
                         for cn in (DL, DR, UL, UR)])
        clip = VGroup(*[Intersection(c_, sqs, fill_color=C_CORNER, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2) for c_ in circs])
        edge_l = Line(sqs.get_corner(DL), sqs.get_corner(DR), stroke_color=GOLD, stroke_width=6)
        r1 = Brace(Line(sqs.get_corner(DL), sqs.get_bottom()), DOWN, buff=0.1, color=GOLD)
        r2 = Brace(Line(sqs.get_bottom(), sqs.get_corner(DR)), DOWN, buff=0.1, color=GOLD)
        r1l, r2l = MathTex("R", color=GOLD, font_size=40).next_to(r1, DOWN, buff=0.08), MathTex("R", color=GOLD, font_size=40).next_to(r2, DOWN, buff=0.08)
        hs = self.ex_head("CASE 1", "Simple cubic: touch along the edge")
        s_eq = VGroup(MathTex(r"a = R + R", font_size=50), MathTex(r"a = 2R", font_size=64, color=GOLD)).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.4 + DOWN * 0.2)
        with self.say("sc1") as t:
            self.play(FadeOut(lens), run_time=0.5)
            self.set_chapter(3, "Where do atoms touch?")
            self.play(FadeIn(hs), Create(sqs), run_time=0.8)
            self.play(FadeIn(clip), run_time=0.8)
            self.at(t, 0.45)
            self.play(Create(edge_l), run_time=0.6)
            self.play(GrowFromCenter(r1), FadeIn(r1l), run_time=0.6)
            self.play(GrowFromCenter(r2), FadeIn(r2l), run_time=0.6)
            self.at(t, 0.8)
            self.play(Write(s_eq[0]), run_time=0.9)
        with self.say("sc2") as t:
            self.play(Write(s_eq[1]), run_time=0.9)

        # ---- BCC: diagonal slice ------------------------------------------------------------------------------------------
        cube2 = cube_lines((0, 0, 0), TH, PH, 2.4, LEFT * 3.4 + DOWN * 0.2)
        P2 = lambda v: screen(v, TH, PH, 2.4, LEFT * 3.4 + DOWN * 0.2)
        slice_ = Polygon(P2((0, 0, 0)), P2((1, 1, 0)), P2((1, 1, 1)), P2((0, 0, 1)), fill_color=GOLD, fill_opacity=0.3, stroke_color=GOLD, stroke_width=4)
        hb = self.ex_head("CASE 2", "BCC: touch along the body diagonal")
        sl_t = T("slice through two opposite edges", 26, GREY_A).move_to(RIGHT * 3.4 + UP * 1.4)
        with self.say("bcc1") as t:
            self.play(FadeOut(VGroup(sqs, clip, edge_l, r1, r2, r1l, r2l, hs, s_eq)), run_time=0.5)
            self.play(FadeIn(hb), Create(cube2), run_time=1.0)
            self.at(t, 0.55)
            self.play(FadeIn(slice_), FadeIn(sl_t), run_time=1.0)

        # the slice as a rectangle: width a*sqrt2, height a
        u = 2.4
        W, H = u * np.sqrt(2), u
        rc = RIGHT * 2.9 + UP * 0.05
        rect = Rectangle(width=W, height=H, stroke_color=GOLD, stroke_width=4).move_to(rc)
        R_b = np.sqrt(3) * u / 4
        cpos = [rect.get_corner(DL), rect.get_corner(DR), rect.get_corner(UL), rect.get_corner(UR)]
        corner_c = VGroup(*[Intersection(Circle(R_b).move_to(p), rect, fill_color=C_CORNER, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2) for p in cpos])
        centre_c = Circle(R_b, fill_color=C_INSIDE, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2).move_to(rc)
        diag = Line(rect.get_corner(DL), rect.get_corner(UR), stroke_color=WHITE, stroke_width=5)
        wl = MathTex(r"a\sqrt2", font_size=36).next_to(rect, DOWN, buff=0.12)
        hl = MathTex("a", font_size=36).next_to(rect, RIGHT, buff=0.12)
        with self.say("bcc2") as t:
            self.play(FadeOut(sl_t), TransformFromCopy(slice_, rect), run_time=1.0)
            self.play(FadeIn(wl), FadeIn(hl), FadeIn(corner_c), FadeIn(centre_c), run_time=0.8)
            self.play(Create(diag), run_time=0.6)
            dvec = (rect.get_corner(UR) - rect.get_corner(DL))
            dun = dvec / np.linalg.norm(dvec)
            p0 = rect.get_corner(DL)
            segs = [(0, R_b, "R", C_CORNER), (R_b, 3 * R_b, "2R", C_INSIDE), (3 * R_b, 4 * R_b, "R", C_CORNER)]
            marks = VGroup()
            for k, (s0, s1, lab, col) in enumerate(segs):
                self.at(t, 0.3 + 0.17 * k)
                ln = Line(p0 + dun * s0, p0 + dun * s1, stroke_color=GOLD if k != 1 else "#FF9F43", stroke_width=9)
                tx = MathTex(lab, font_size=36, color=GOLD).move_to(ln.get_center() + np.array([-dun[1], dun[0], 0]) * 0.32)
                marks.add(ln, tx)
                self.play(Create(ln), FadeIn(tx), run_time=0.6)
            sumR = MathTex(r"R + 2R + R = 4R", font_size=40, color=GOLD).move_to(RIGHT * 2.9 + UP * 1.85)
            self.play(Write(sumR), run_time=0.8)

        beq = VGroup(MathTex(r"a\sqrt3 = 4R", font_size=50), MathTex(r"a = \frac{4R}{\sqrt3}", font_size=60, color=GOLD)).arrange(RIGHT, buff=0.6).scale(0.85).move_to(DOWN * 2.3 + RIGHT * 3.0)
        bbg = BackgroundRectangle(beq, color=BLACK, fill_opacity=0.75, buff=0.15)
        with self.say("bcc3") as t:
            self.play(Write(beq[0]), run_time=1.0)
            self.at(t, 0.45)
            self.play(Write(beq[1]), run_time=1.0)

        # ---- FCC: face ----------------------------------------------------------------------------------------------------
        a_f = 3.4
        fq = Square(a_f, stroke_color=WHITE, stroke_width=3).move_to(LEFT * 3.2 + DOWN * 0.35)
        R_f = np.sqrt(2) * a_f / 4
        fc = VGroup(*[Intersection(Circle(R_f).move_to(fq.get_corner(cn)), fq, fill_color=C_CORNER, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2) for cn in (DL, DR, UL, UR)])
        ff = Circle(R_f, fill_color=C_FACE, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2).move_to(fq)
        fdiag = Line(fq.get_corner(DL), fq.get_corner(UR), stroke_color=WHITE, stroke_width=5)
        fa = MathTex("a", font_size=40).next_to(fq, DOWN, buff=0.12)
        hf = self.ex_head("CASE 3", "FCC: touch along the face diagonal")
        with self.say("fcc1") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(FadeIn(hf), Create(fq), FadeIn(fa), run_time=0.8)
            self.at(t, 0.4)
            self.play(FadeIn(fc), run_time=0.6)
            self.play(FadeIn(ff), run_time=0.6)
            self.play(Create(fdiag), run_time=0.7)

        fun = (fq.get_corner(UR) - fq.get_corner(DL)) / np.linalg.norm(fq.get_corner(UR) - fq.get_corner(DL))
        f0 = fq.get_corner(DL)
        fm = VGroup()
        fsum = VGroup(MathTex(r"R + 2R + R = 4R", font_size=44, color=GOLD), MathTex(r"a\sqrt2 = 4R", font_size=50)).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.4 + UP * 1.75)
        with self.say("fcc2") as t:
            for k, (s0, s1, lab) in enumerate([(0, R_f, "R"), (R_f, 3 * R_f, "2R"), (3 * R_f, 4 * R_f, "R")]):
                ln = Line(f0 + fun * s0, f0 + fun * s1, stroke_color=GOLD if k != 1 else "#FF9F43", stroke_width=9)
                tx = MathTex(lab, font_size=36, color=GOLD).move_to(ln.get_center() + np.array([-fun[1], fun[0], 0]) * 0.32)
                fm.add(ln, tx)
                self.play(Create(ln), FadeIn(tx), run_time=0.6)
                self.wait(0.3)
            self.play(Write(fsum[0]), run_time=0.8)
            self.at(t, 0.7)
            self.play(Write(fsum[1]), run_time=0.8)

        fsol = VGroup(MathTex(r"a = \frac{4R}{\sqrt2}", font_size=50), MathTex(r"\frac{4}{\sqrt2} = \frac{4\sqrt2}{2} = 2\sqrt2", font_size=40, color=GREY_A),
                      MathTex(r"a = 2\sqrt2\,R", font_size=60, color=GOLD)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + DOWN * 0.9)
        with self.say("fcc3") as t:
            self.play(Write(fsol[0]), run_time=0.8)
            self.at(t, 0.4)
            self.play(FadeIn(fsol[1]), run_time=0.8)
            self.at(t, 0.7)
            self.play(Write(fsol[2]), run_time=0.8)

        # trap: gap along the edge in FCC
        gap = Line(fq.get_corner(DL) + RIGHT * R_f, fq.get_corner(DR) + LEFT * R_f, stroke_color="#EC7063", stroke_width=8)
        gapl = T("gap!", 30, "#EC7063", HEAVY).next_to(gap, DOWN, buff=0.12).shift(LEFT * 0.9)
        trap = VGroup(chip("EXAM TRAP", "#EC7063", 26, WHITE), T("BCC and FCC: atoms do NOT touch along the edge", 28, WHITE, BOLD),
                      MathTex(r"a = 2R \ \text{only for simple cubic}", font_size=44, color=GOLD)).arrange(DOWN, buff=0.35).move_to(RIGHT * 2.9 + DOWN * 0.2)
        fitw(trap, 7.4)
        with self.say("trap") as t:
            self.play(FadeOut(VGroup(fsum, fsol, hf)), run_time=0.5)
            self.play(fa.animate.shift(RIGHT * 1.0), run_time=0.3)
            self.play(Create(gap), FadeIn(gapl), run_time=0.8)
            self.play(FadeIn(trap[0]), FadeIn(trap[1]), run_time=0.8)
            self.at(t, 0.55)
            self.play(Write(trap[2]), run_time=1.0)

        # ---- worked examples ----------------------------------------------------------------------------------------------
        def example(head_l, head_t, rows, res_tex, keys, res_y=-2.2):
            h = self.ex_head(head_l, head_t, x0=-6.3, w=12.6)
            rws = []
            y = 1.55
            for k, (kind, content) in enumerate(rows):
                if kind == "step":
                    m = self.step_row(content[0], content[1], y, x0=-6.3, size=30, w=12.6)
                else:
                    m = MathTex(content, font_size=46)
                    m.move_to([-6.0 + m.width / 2, y, 0])
                rws.append(m)
                y -= 0.85
            res = self.result_box(res_tex, y=res_y, x=0, size=46)
            return h, rws, res

        h1, rw1, rs1 = example("EXAMPLE 1", "Copper (FCC), R = 0.128 nm: find a",
                               [("step", (1, "FCC → atoms touch along the face diagonal")), ("step", (2, "relation:  a = 2√2 R")),
                                ("step", (3, "substitute:")), ("math", r"a = 2\sqrt2 \times 0.128\ \text{nm} = 2.828 \times 0.128\ \text{nm}")],
                               r"a = 0.362\ \text{nm} \quad (\text{measured } 0.3615)", None)
        with self.say("ex1") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(rw1[0], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.75)
            self.play(FadeIn(rw1[1], shift=RIGHT * 0.2), run_time=0.6)
        with self.say("ex1b") as t:
            self.play(FadeIn(rw1[2]), run_time=0.5)
            self.play(Write(rw1[3]), run_time=1.4)
            self.at(t, 0.45)
            self.play(FadeIn(rs1, scale=1.15), run_time=0.8)

        h2, rw2, rs2 = example("EXAMPLE 2", "Iron (BCC), R = 0.124 nm: find a",
                               [("step", (1, "BCC → atoms touch along the body diagonal")), ("step", (2, "relation:  a = 4R / √3")),
                                ("step", (3, "substitute:")), ("math", r"a = \frac{4 \times 0.124}{\sqrt3} = \frac{0.496}{1.732}\ \text{nm}")],
                               r"a = 0.2864\ \text{nm} \quad (\text{measured } 0.2866)", None)
        with self.say("ex2") as t:
            self.play(FadeOut(VGroup(h1, *rw1, rs1)), run_time=0.5)
            self.play(FadeIn(h2), run_time=0.7)
            self.at(t, 0.35)
            self.play(FadeIn(rw2[0], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.7)
            self.play(FadeIn(rw2[1], shift=RIGHT * 0.2), run_time=0.6)
        with self.say("ex2b") as t:
            self.play(FadeIn(rw2[2]), run_time=0.5)
            self.play(Write(rw2[3]), run_time=1.4)
            self.at(t, 0.55)
            self.play(FadeIn(rs2, scale=1.15), run_time=0.8)

        h3, rw3, rs3 = example("EXAMPLE 3", "Aluminium (FCC), a = 0.405 nm: find R",
                               [("step", (1, "FCC → a = 2√2 R")), ("step", (2, "rearrange:  R = a / (2√2)")),
                                ("step", (3, "substitute:")), ("math", r"R = \frac{0.405}{2.828}\ \text{nm}")],
                               r"R = 0.143\ \text{nm}", None)
        with self.say("ex3") as t:
            self.play(FadeOut(VGroup(h2, *rw2, rs2)), run_time=0.5)
            self.play(FadeIn(h3), run_time=0.7)
            self.at(t, 0.55)
            self.play(FadeIn(rw3[0], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(rw3[1], shift=RIGHT * 0.2), run_time=0.6)
        with self.say("ex3b") as t:
            self.play(FadeIn(rw3[2]), Write(rw3[3]), run_time=1.2)
            self.at(t, 0.5)
            self.play(FadeIn(rs3, scale=1.15), run_time=0.8)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Tungsten is BCC with R = 0.137 nm.\nWhat is its lattice parameter a?").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.4)
        with self.say("try_q") as t:
            self.play(FadeOut(VGroup(h3, *rw3, rs3)), run_time=0.5)
            self.set_chapter(5, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(4.0)
        ans = VGroup(MathTex(r"\text{BCC} \Rightarrow a = \frac{4R}{\sqrt3}", font_size=44),
                     MathTex(r"a = \frac{4\times0.137}{1.732} = \frac{0.548}{1.732}", font_size=44),
                     MathTex(r"a \approx 0.316\ \text{nm} \quad (\text{measured } 0.3165)", font_size=46, color=GOLD)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.9)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            for k in range(3):
                self.at(t, 0.05 + 0.3 * k)
                self.play(Write(ans[k]), run_time=0.9)

        # ---- summary -----------------------------------------------------------------------------------------------------------
        st = self.table(["structure", "atoms touch along", "length", "relation"],
                        [["SC", "edge", "a", "a = 2R"], ["BCC", "body diagonal", "a√3", "a = 4R/√3"], ["FCC", "face diagonal", "a√2", "a = 2√2 R"]],
                        [2.2, 3.6, 2.0, 3.2], size=32).move_to(UP * 0.2)
        tip = T("always ask first: where do the atoms touch?", 30, GOLD, HEAVY).next_to(st, DOWN, buff=0.5)
        with self.say("summary") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(6, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for k, r in enumerate(st[2:]):
                self.at(t, 0.1 + 0.22 * k)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(tip), run_time=0.6)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 2C", "#5DADE2", 28), T("Coordination & packing factor", 56, WHITE, HEAVY),
                     MathTex(r"\text{APF} = \frac{n \cdot \tfrac43 \pi R^3}{a^3}", font_size=50, color=GOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

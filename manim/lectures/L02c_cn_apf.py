"""Metallurgy Lecture 02, Workshop 2C: coordination number and atomic packing factor (16:9, narrated).

    cd manim/lectures
    manim L02c_cn_apf.py L02cCnApf
"""
from met_workshop import *

N = {
    "intro": "Two numbers describe how tightly atoms are packed in a crystal: the coordination number, and the atomic "
             "packing factor. In this workshop, we'll find both for simple cubic, BCC and FCC, step by step. You'll see "
             "that it only takes the two results from the last workshops.",
    "map": "This is workshop two C. We've counted atoms in a cell, and related a to R. Now we put them together.",
    "cn_def": "First, the coordination number. It's the number of nearest neighbours of an atom: the atoms that touch it. "
              "In a pure metal, every atom has the same surroundings, so we can pick any atom and count.",
    "sc": "Simple cubic. Take any atom. Its nearest neighbours sit one cell edge away, along the three axes: one to the "
          "left and one to the right. One in front and one behind. One above and one below. Two, times three directions: "
          "six. The coordination number of simple cubic is six.",
    "bcc": "Body-centred cubic. Take the atom in the centre of the cell. It touches all eight corner atoms, along the body "
           "diagonals. Let's count: one, two, three, four, five, six, seven, eight. The coordination number of BCC is "
           "eight. And remember, every corner atom is itself the centre of another cell, so all atoms see the same thing.",
    "fcc": "Face-centred cubic is easiest to see using the close-packed layers from lecture two. Take one atom in a layer. "
           "In its own layer, it touches six neighbours around it.",
    "fcc2": "The layer above sits in the hollows: three of those atoms touch our atom. And the layer below gives three "
            "more. Six plus three plus three: twelve. The coordination number of FCC is twelve. HCP is built from the "
            "same layers, so it's also twelve.",
    "apf_def": "Now the atomic packing factor, or APF. It's the fraction of the cell's volume that's filled by atoms. The "
               "volume of the atoms in the cell, divided by the volume of the cell.",
    "apf_def2": "The cell holds n atoms, and each is a sphere of volume four thirds pi R cubed. The cell is a cube, so its "
                "volume is a cubed. That's the formula: APF equals n times four thirds pi R cubed, over a cubed.",
    "method": "Here's the method. Step one: n, the number of atoms per cell, from workshop two A. Step two: a in terms of R, "
              "from workshop two B. Step three: substitute into the formula. Step four: simplify. And watch: R always "
              "cancels out.",
    "sc1": "Example one: simple cubic. Step one: n equals one. Step two: atoms touch along the edge, so a equals two R. Then "
           "a cubed is two R, cubed: eight R cubed.",
    "sc2": "Step three: substitute. APF equals one times four thirds pi R cubed, over eight R cubed. Step four: R cubed "
           "cancels, top and bottom. We're left with four pi over twenty-four, which is pi over six. That's zero point "
           "five two. Only fifty-two percent of the space is filled.",
    "bcc1": "Example two: BCC. Step one: n equals two. Step two: a equals four R over root three. Now cube it carefully. "
            "Four cubed is sixty-four. R cubed stays R cubed. And root three cubed is root three times root three times "
            "root three: three root three. So a cubed equals sixty-four R cubed, over three root three.",
    "bcc2": "Step three: the atoms' volume is two times four thirds pi R cubed: eight thirds pi R cubed. Divide by a cubed, "
            "which means multiplying by three root three over sixty-four R cubed. Step four: R cubed cancels, and the "
            "three cancels. We get eight pi root three over sixty-four, which simplifies to pi root three over eight. "
            "That's zero point six eight.",
    "fcc1": "Example three: FCC. Step one: n equals four. Step two: a equals two root two R. Cube it: two cubed is eight. "
            "Root two cubed is two root two. So a cubed equals sixteen root two R cubed.",
    "fcc2b": "Step three: the atoms' volume is four times four thirds pi R cubed: sixteen thirds pi R cubed. Divide by "
             "sixteen root two R cubed. Step four: R cubed cancels, the sixteens cancel, and we get pi over three root "
             "two. That's zero point seven four. The densest possible packing of equal spheres.",
    "cancel": "Notice something important. R always cancelled. So the packing factor doesn't depend on which metal it is, "
              "only on the crystal structure. Every FCC metal, copper, aluminium or gold, has an APF of zero point seven "
              "four.",
    "tips": "Two quick exam checks. One: the APF must be less than one. If you get more than one, you've made a mistake, "
            "usually with n or with a. Two: the order is always simple cubic, then BCC, then FCC and HCP, which are equal.",
    "try_q": "Your turn. Pure iron is BCC at room temperature, and FCC at one thousand degrees Celsius. In each case, what "
             "is the coordination number, and what fraction of the space is empty? Pause the video.",
    "try_a": "At room temperature, BCC: coordination number eight, and the APF is zero point six eight, so thirty-two "
             "percent is empty. At one thousand degrees, FCC: coordination number twelve, APF zero point seven four, so "
             "twenty-six percent is empty. Those empty spaces matter: they're where small atoms like carbon can fit. "
             "We'll come back to that in the next lectures.",
    "summary": "Let's summarise. Coordination number: count the atoms touching one atom. Six for simple cubic, eight for "
               "BCC, twelve for FCC and HCP. Packing factor: n times four thirds pi R cubed, over a cubed. Use n and a "
               "from the last two workshops, and R cancels. Zero point five two, zero point six eight, and zero point "
               "seven four.",
    "next": "In workshop two D, we'll calculate the density of a metal from its crystal structure, with careful unit "
            "conversions, and solve problems backwards. This is The Science Lantern.",
}
CAPS = {
    "sc2": "APF = (1 × 4/3·πR³) / 8R³. R³ cancels: 4π/24 = π/6 ≈ 0.52.",
    "bcc1": "BCC: n = 2, a = 4R/√3. a³ = 4³R³/(√3)³ = 64R³ / (3√3).",
    "bcc2": "Atoms: 2 × 4/3·πR³ = 8/3·πR³. APF = (8πR³/3) × 3√3/(64R³) = 8π√3/64 = π√3/8 ≈ 0.68.",
    "fcc1": "FCC: n = 4, a = 2√2·R. a³ = 8 × 2√2 × R³ = 16√2·R³.",
    "fcc2b": "Atoms: 4 × 4/3·πR³ = 16/3·πR³. APF = (16πR³/3) / (16√2·R³) = π/(3√2) ≈ 0.74.",
    "try_a": "20 °C, BCC: CN 8, APF 0.68 → 32 % empty. 1000 °C, FCC: CN 12, APF 0.74 → 26 % empty. Small atoms like "
             "carbon fit in those gaps.",
}

TH, PH = -0.5, 0.42


class L02cCnApf(Workshop):
    NUM, LETTER = 2, "C"
    TITLE, SUBTITLE = "Coordination Number & Packing Factor", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 3",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016), ch. 3",
               "T.C. Hales, A proof of the Kepler conjecture, Annals of Mathematics 162, 1065 (2005): 0.74 is the densest packing"]

    def count_labels(self, pts, color=GOLD, size=24, push=0.38, center=None):
        g = VGroup()
        for k, p in enumerate(pts):
            d = p - (center if center is not None else ORIGIN)
            n = np.linalg.norm(d)
            d = d / n if n > 1e-3 else UP
            g.add(T(str(k + 1), size, color, HEAVY).move_to(p + push * d))
        return g

    def math_lines(self, texs, x0=0.4, top=1.9, buff=0.3, size=40, w=6.5):
        g = VGroup()
        y = top
        for tx in texs:
            m = MathTex(tx, font_size=size)
            fitw(m, w)
            m.move_to([x0 + m.width / 2, y - m.height / 2, 0])
            y -= m.height + buff
            g.add(m)
        return g

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][2], color=GOLD, scale_factor=1.04), run_time=1.0)

        # ---- coordination number ----------------------------------------------------------------------------------
        c0 = LEFT * 3.3 + DOWN * 0.1
        mid = ball(c0, 0.45, GOLD)
        ring = VGroup(*[ball(c0 + 1.0 * np.array([np.cos(a_), np.sin(a_), 0]), 0.45, C_CORNER) for a_ in np.linspace(0, TAU, 7)[:-1]])
        cn_t = VGroup(T("coordination number (CN)", 32, GOLD, HEAVY), T("= number of nearest neighbours", 28, WHITE, BOLD),
                      T("(the atoms that touch it)", 26, GREY_A)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.2 + UP * 0.3)
        with self.say("cn_def") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "Coordination number")
            self.play(FadeIn(mid, scale=0.5), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in ring], lag_ratio=0.15), FadeIn(cn_t[0]), run_time=1.4)
            self.at(t, 0.35)
            self.play(FadeIn(cn_t[1]), FadeIn(cn_t[2]), run_time=0.8)

        # SC: 6 neighbours along the axes
        S, CC = 1.35, LEFT * 3.3 + DOWN * 0.2
        P = lambda v: proj(np.array(v, float), TH, PH, S, CC)
        nb = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
        items = [(P(v)[1], ball(P(v)[0], 0.22 * S, C_CORNER), v) for v in nb] + [(P((0, 0, 0))[1], ball(P((0, 0, 0))[0], 0.26 * S, GOLD), None)]
        bonds = VGroup(*[Line(P((0, 0, 0))[0], P(v)[0], stroke_color=GOLD, stroke_width=4) for v in nb])
        jack = VGroup(bonds)
        order = []
        for d, b, v in sorted(items, key=lambda x: -x[0]):
            jack.add(b)
            if v is not None:
                order.append((nb.index(v), b))
        nlab = self.count_labels([P(v)[0] for v in nb], center=P((0, 0, 0))[0], push=0.42)
        sc_t = VGroup(self.ex_head("SC", "Simple cubic"),
                      T("left / right", 28, WHITE, BOLD), T("front / back", 28, WHITE, BOLD), T("up / down", 28, WHITE, BOLD),
                      MathTex(r"2 \times 3 = 6", font_size=52, color=GOLD))
        for k, m in enumerate(sc_t[1:]):
            m.move_to([0.8 + m.width / 2, 1.5 - 0.8 * k, 0])
        with self.say("sc") as t:
            self.play(FadeOut(VGroup(mid, ring, cn_t)), run_time=0.5)
            self.play(FadeIn(sc_t[0]), FadeIn(jack[1:]), run_time=0.8)
            self.play(Create(bonds), run_time=0.8)
            for k, pair in enumerate(((0, 1), (2, 3), (4, 5))):
                self.at(t, 0.22 + 0.15 * k)
                self.play(FadeIn(sc_t[1 + k]), FadeIn(nlab[pair[0]]), FadeIn(nlab[pair[1]]), run_time=0.6)
            self.at(t, 0.72)
            self.play(Write(sc_t[4]), run_time=0.8)

        # BCC: centre atom with 8 corners
        S2, C2 = 2.5, LEFT * 3.3 + DOWN * 0.25
        def bcc_bonds():
            g = VGroup()
            for v in CORNERS:
                g.add(Line(screen(CENTRE[0], TH, PH, S2, C2), screen(v, TH, PH, S2, C2), stroke_color=GOLD, stroke_width=3))
            return g
        bc = cell([(v, C_CORNER, 0.1) for v in CORNERS] + [(CENTRE[0], C_INSIDE, 0.14)], TH, PH, S2, C2)
        bb = bcc_bonds()
        blab = self.count_labels([screen(v, TH, PH, S2, C2) for v in CORNERS], center=C2, push=0.35)
        bcc_t = VGroup(self.ex_head("BCC", "Body-centred cubic"), T("centre atom touches all 8 corners", 28, WHITE, BOLD),
                       MathTex(r"\text{CN} = 8", font_size=56, color=GOLD))
        bcc_t[1].move_to([0.4 + bcc_t[1].width / 2, 1.3, 0])
        bcc_t[2].move_to([0.4 + bcc_t[2].width / 2, 0.1, 0])
        with self.say("bcc") as t:
            self.play(FadeOut(VGroup(jack, nlab, sc_t)), run_time=0.5)
            self.play(FadeIn(bc), FadeIn(bcc_t[0]), run_time=0.8)
            self.play(Create(bb), FadeIn(bcc_t[1]), run_time=1.0)
            self.at(t, 0.3)
            for k in range(8):
                self.play(FadeIn(blab[k], scale=1.5), run_time=0.3)
                self.wait(0.2)
            self.play(Write(bcc_t[2]), run_time=0.8)

        # FCC via close-packed layers
        d = 0.95
        c3 = LEFT * 3.3 + DOWN * 0.1
        centre = ball(c3, d / 2 * 0.95, GOLD)
        six = VGroup(*[ball(c3 + d * np.array([np.cos(a_), np.sin(a_), 0]), d / 2 * 0.95, C_CORNER) for a_ in np.linspace(0, TAU, 7)[:-1]])
        rest = VGroup(*[Circle(d / 2 * 0.95, fill_color=C_CORNER, fill_opacity=0.3, stroke_color=GREY_D, stroke_width=1).move_to(
            c3 + d * np.array([i + 0.5 * j, j * np.sqrt(3) / 2, 0])) for j in range(-3, 4) for i in range(-4, 5)
            if 1.4 < np.hypot(i + 0.5 * j, j * np.sqrt(3) / 2) < 2.7])
        up3 = VGroup(*[Circle(d / 2 * 0.95, fill_opacity=0, stroke_color=GOLD, stroke_width=6).move_to(
            c3 + d / np.sqrt(3) * np.array([np.cos(a_), np.sin(a_), 0])) for a_ in (PI / 6, 5 * PI / 6, 3 * PI / 2)])
        dn3 = VGroup(*[DashedVMobject(Circle(d / 2 * 0.95, stroke_color="#5DADE2", stroke_width=6), num_dashes=18).move_to(
            c3 + d / np.sqrt(3) * np.array([np.cos(a_), np.sin(a_), 0])) for a_ in (PI / 2, 7 * PI / 6, 11 * PI / 6)])
        f_t = VGroup(self.ex_head("FCC", "Face-centred cubic: use the layers"),
                     VGroup(Dot(radius=0.13, color=C_CORNER), T("same layer: 6", 30, WHITE, BOLD)).arrange(RIGHT, buff=0.2),
                     VGroup(Circle(0.13, stroke_color=GOLD, stroke_width=4), T("layer above: 3", 30, GOLD, BOLD)).arrange(RIGHT, buff=0.2),
                     VGroup(DashedVMobject(Circle(0.13, stroke_color="#5DADE2", stroke_width=4), num_dashes=8), T("layer below: 3", 30, "#5DADE2", BOLD)).arrange(RIGHT, buff=0.2),
                     MathTex(r"\text{CN} = 6 + 3 + 3 = 12", font_size=50, color=GOLD),
                     T("HCP: same layers → also 12", 26, GREY_A, BOLD))
        for k, m in enumerate(f_t[1:]):
            m.move_to([0.6 + m.width / 2, 1.5 - 0.8 * k, 0])
        with self.say("fcc") as t:
            self.play(FadeOut(VGroup(bc, bb, blab, bcc_t)), run_time=0.5)
            self.play(FadeIn(f_t[0]), FadeIn(rest), FadeIn(centre, scale=0.5), run_time=0.8)
            self.at(t, 0.55)
            self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in six], lag_ratio=0.15), FadeIn(f_t[1]), run_time=1.4)
        with self.say("fcc2") as t:
            self.play(LaggedStart(*[Create(c_) for c_ in up3], lag_ratio=0.3), FadeIn(f_t[2]), run_time=1.4)
            self.at(t, 0.3)
            self.play(LaggedStart(*[Create(c_) for c_ in dn3], lag_ratio=0.3), FadeIn(f_t[3]), run_time=1.4)
            self.at(t, 0.5)
            self.play(Write(f_t[4]), run_time=1.0)
            self.at(t, 0.8)
            self.play(FadeIn(f_t[5]), run_time=0.6)

        # ---- APF definition ----------------------------------------------------------------------------------------------
        hcell = cell([(v, C_CORNER, np.sqrt(2) / 4) for v in CORNERS] + [(f, C_FACE, np.sqrt(2) / 4) for f in FACES], TH, PH, 2.4, LEFT * 3.4 + DOWN * 0.2)
        apf1 = MathTex(r"\text{APF} = \frac{\text{volume of atoms in the cell}}{\text{volume of the cell}}", font_size=40).move_to(RIGHT * 3.1 + UP * 1.3)
        apf2 = MathTex(r"\text{APF} = \frac{n \cdot \tfrac43 \pi R^3}{a^3}", font_size=64, color=GOLD).move_to(RIGHT * 3.1 + DOWN * 0.6)
        notes = VGroup(MathTex(r"n = \text{atoms per cell}", font_size=34), MathTex(r"\tfrac43\pi R^3 = \text{volume of one sphere}", font_size=34),
                       MathTex(r"a^3 = \text{volume of the cube}", font_size=34)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 3.1 + DOWN * 2.2)
        with self.say("apf_def") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(2, "Atomic packing factor")
            self.play(FadeIn(hcell), run_time=0.8)
            self.at(t, 0.3)
            self.play(Write(apf1), run_time=1.6)
        with self.say("apf_def2") as t:
            for k in range(3):
                self.at(t, 0.05 + 0.25 * k)
                self.play(FadeIn(notes[k], shift=RIGHT * 0.2), run_time=0.6)
            self.at(t, 0.75)
            self.play(Write(apf2), run_time=1.2)

        mc = self.method_card(["n: atoms per cell (workshop 2A)", "a in terms of R (workshop 2B)", "substitute into the formula",
                               "simplify: R cancels!"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, r in enumerate(mc[1][1]):
                self.at(t, 0.1 + 0.2 * k)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- worked examples ----------------------------------------------------------------------------------------------
        def ex_cell(kind):
            r = {"sc": 0.5, "bcc": np.sqrt(3) / 4, "fcc": np.sqrt(2) / 4}[kind]
            sites = [(v, C_CORNER, r) for v in CORNERS]
            if kind == "bcc":
                sites += [(CENTRE[0], C_INSIDE, r)]
            if kind == "fcc":
                sites += [(f, C_FACE, r) for f in FACES]
            return cell(sites, TH, PH, 1.55, LEFT * 5.0 + DOWN * 0.7)

        formula = apf2.copy().scale(0.6).move_to(LEFT * 5.0 + UP * 1.6)

        def run_example(key1, key2, kind, head, l1, l2, res, cap_frac1, cap_frac2):
            cl = ex_cell(kind)
            h = self.ex_head(head[0], head[1], x0=-2.3, w=9.0)
            ab = self.math_lines(l1 + l2, x0=-2.6, top=2.0, size=38, w=8.8)
            a, b = VGroup(*ab[:len(l1)]), VGroup(*ab[len(l1):])
            r_ = self.result_box(res, size=40)
            r_.next_to(ab[-1], RIGHT, buff=0.5)
            if r_.get_right()[0] > 6.85:
                r_.shift(LEFT * (r_.get_right()[0] - 6.85))
            with self.say(key1) as t:
                self.play(FadeIn(cl), FadeIn(h), FadeIn(formula), run_time=0.8)
                for k, m in enumerate(a):
                    self.at(t, cap_frac1[k])
                    self.play(Write(m), run_time=0.9)
            with self.say(key2) as t:
                for k, m in enumerate(b):
                    self.at(t, cap_frac2[k])
                    self.play(Write(m), run_time=0.9)
                self.play(FadeIn(r_, scale=1.15), run_time=0.7)
            return VGroup(cl, h, a, b, r_)

        self.play(FadeOut(mc), run_time=0.5)
        self.set_chapter(3, "Worked examples")
        g1 = run_example("sc1", "sc2", "sc", ("EXAMPLE 1", "Simple cubic"),
                         [r"\text{1. } n = 1", r"\text{2. } a = 2R \ \Rightarrow\ a^3 = 8R^3"],
                         [r"\text{3. } \text{APF} = \frac{1 \cdot \tfrac43\pi R^3}{8R^3}", r"\text{4. } = \frac{4\pi}{24} = \frac{\pi}{6}"],
                         r"\text{APF}_{SC} = \pi/6 \approx 0.52", [0.12, 0.45], [0.05, 0.4])
        self.play(FadeOut(VGroup(g1[0], g1[1], g1[2], g1[3], g1[4])), run_time=0.5)
        g2 = run_example("bcc1", "bcc2", "bcc", ("EXAMPLE 2", "Body-centred cubic (BCC)"),
                         [r"\text{1. } n = 2", r"\text{2. } a = \frac{4R}{\sqrt3} \ \Rightarrow\ a^3 = \frac{64R^3}{3\sqrt3}"],
                         [r"\text{3. } \text{APF} = \frac{2\cdot\tfrac43\pi R^3}{64R^3/(3\sqrt3)}", r"= \frac{8\pi R^3}{3}\cdot\frac{3\sqrt3}{64R^3}",
                          r"\text{4. } = \frac{8\sqrt3\,\pi}{64} = \frac{\sqrt3\,\pi}{8}"],
                         r"\text{APF}_{BCC} = \sqrt3\pi/8 \approx 0.68", [0.08, 0.3], [0.05, 0.3, 0.6])
        self.play(FadeOut(VGroup(g2[0], g2[1], g2[2], g2[3], g2[4])), run_time=0.5)
        g3 = run_example("fcc1", "fcc2b", "fcc", ("EXAMPLE 3", "Face-centred cubic (FCC)"),
                         [r"\text{1. } n = 4", r"\text{2. } a = 2\sqrt2 R \ \Rightarrow\ a^3 = 16\sqrt2\,R^3"],
                         [r"\text{3. } \text{APF} = \frac{4\cdot\tfrac43\pi R^3}{16\sqrt2\,R^3} = \frac{16\pi R^3/3}{16\sqrt2\,R^3}",
                          r"\text{4. } = \frac{\pi}{3\sqrt2}"],
                         r"\text{APF}_{FCC} = \pi/(3\sqrt2) \approx 0.74", [0.1, 0.3], [0.05, 0.55])

        # ---- R cancels + tips ------------------------------------------------------------------------------------------------
        mets = VGroup(*[chip(m_, "#2E86C1", 30, WHITE) for m_ in ("Cu", "Al", "Ni", "Au", "Ag")]).arrange(RIGHT, buff=0.25).move_to(DOWN * 0.3)
        can = VGroup(T("R cancels every time", 40, GOLD, HEAVY), T("APF depends only on the structure, not on the metal", 30, WHITE, BOLD)).arrange(DOWN, buff=0.3).move_to(UP * 1.5)
        all74 = T("every FCC metal: APF = 0.74", 32, GOLD, BOLD).move_to(DOWN * 1.5)
        with self.say("cancel") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(4, "Key points")
            self.play(FadeIn(can[0], scale=1.2), run_time=0.7)
            self.play(FadeIn(can[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(LaggedStart(*[FadeIn(m_, scale=0.6) for m_ in mets], lag_ratio=0.15), FadeIn(all74), run_time=1.2)

        tips = VGroup(chip("EXAM CHECKS", "#EC7063", 26, WHITE), T("1.  APF is always less than 1", 32, WHITE, BOLD),
                      T("2.  order:  SC (0.52)  <  BCC (0.68)  <  FCC = HCP (0.74)", 32, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(UP * 0.2)
        with self.say("tips") as t:
            self.play(FadeOut(VGroup(mets, can, all74)), run_time=0.5)
            self.play(FadeIn(tips[0]), FadeIn(tips[1], shift=RIGHT * 0.2), run_time=0.8)
            self.at(t, 0.5)
            self.play(FadeIn(tips[2], shift=RIGHT * 0.2), run_time=0.8)

        # ---- your turn ----------------------------------------------------------------------------------------------------------
        yt = self.your_turn("Pure iron: BCC at 20 °C, FCC at 1000 °C.\nFor each: coordination number? What fraction of space is empty?").move_to(UP * 1.7)
        pb = self.pause_badge().move_to(DOWN * 0.3)
        with self.say("try_q") as t:
            self.play(FadeOut(tips), run_time=0.5)
            self.set_chapter(5, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(4.0)
        ans = self.table(["iron at", "structure", "CN", "APF", "empty"], [["20 °C", "BCC", "8", "0.68", "32 %"], ["1000 °C", "FCC", "12", "0.74", "26 %"]],
                         [2.4, 2.4, 1.6, 1.8, 2.0], size=32).move_to(DOWN * 0.7)
        carb = T("the gaps are where small atoms like carbon fit (coming up in later lectures)", 24, GOLD, BOLD).move_to(DOWN * 2.45)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), Create(ans[1]), run_time=0.6)
            self.at(t, 0.05)
            self.play(FadeIn(ans[2], shift=RIGHT * 0.2), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(ans[3], shift=RIGHT * 0.2), run_time=0.7)
            self.at(t, 0.72)
            self.play(FadeIn(carb), run_time=0.7)

        # ---- summary -----------------------------------------------------------------------------------------------------------
        st = self.table(["structure", "n", "a", "CN", "APF"],
                        [["SC", "1", "2R", "6", "0.52"], ["BCC", "2", "4R/√3", "8", "0.68"], ["FCC", "4", "2√2 R", "12", "0.74"], ["HCP", "6", "—", "12", "0.74"]],
                        [2.4, 1.4, 2.6, 1.6, 2.0], size=32).move_to(UP * 0.5)
        fm = MathTex(r"\text{APF} = \frac{n\cdot\tfrac43\pi R^3}{a^3}", font_size=44, color=GOLD).next_to(st, DOWN, buff=0.35)
        with self.say("summary") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(6, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in st[2:]], lag_ratio=0.35), run_time=rt(t.duration * 0.4, 1.5))
            self.at(t, 0.55)
            self.play(Write(fm), run_time=1.0)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 2D", "#5DADE2", 28), T("Density calculations", 60, WHITE, HEAVY),
                     MathTex(r"\rho = \frac{n\,A}{V_C\,N_A}", font_size=56, color=GOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()


"""Metallurgy & Materials Science, Lecture 02: Crystal Structures (16:9, narrated).

    cd manim/lectures
    manim L02_crystals.py L02Crystals
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-02_crystal-structures_EN_16x9.mp4 \
        --clips media/videos/L02_crystals/1080p30/L02Crystals.mp4 --srt media/videos/L02_crystals/1080p30/L02Crystals.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
from met_kit import *

STEEL = "#AEB6BF"
ATOM_C = "#85929E"     # corner atoms
ATOM_I = "#F5B041"     # body / face atoms
LAYER_A, LAYER_B, LAYER_C = "#AEB6BF", "#F5B041", "#5DADE2"

N = {
    "intro": "Take a piece of iron wire, and heat it until it glows. As it warms up it expands, as you'd expect. But at nine "
             "hundred and twelve degrees Celsius, something strange happens: the wire suddenly gets shorter, even though "
             "it's still getting hotter. Nothing melted. Nothing reacted. The iron atoms simply rearranged themselves into a "
             "different crystal structure. Welcome to lecture two: crystal structures.",
    "roadmap": "Last time, we saw how atoms bond. Today, we see how they stack. This is the bridge between single atoms and "
               "everything that follows: defects, diffusion, strength and heat treatment all happen inside these crystals.",
    "objectives": "By the end of this lecture, you should be able to describe the three crystal structures most metals adopt: "
                  "body-centred cubic, face-centred cubic and hexagonal close-packed. Count the atoms in a unit cell, and find "
                  "its coordination number and packing factor. Calculate the density of a metal from its crystal structure. "
                  "And name simple crystal directions and planes.",
    "order": "First, what is a crystal? In a crystalline solid, atoms sit in a pattern that repeats regularly in all three "
             "directions, over millions of atoms. In an amorphous solid, like window glass, there is order between "
             "neighbours, but no long-range repeating pattern. Almost all metals are crystalline. Cool them from the liquid, "
             "and the atoms snap into a lattice.",
    "cell": "To describe a crystal, we don't need every atom. We pick the smallest repeating block, the unit cell, and "
            "copy it in every direction to fill space, like bricks in a wall. For the structures in this lecture, the unit "
            "cell is a cube with edge length a, called the lattice parameter. It's tiny: for most metals, about three tenths "
            "of a nanometre.",
    "spheres": "We'll treat atoms as hard spheres of radius R, touching their nearest neighbours. For clarity, we'll often "
               "shrink them to small balls, so we can see inside the cell. But remember: in reality, they touch.",
    "sc": "The simplest arrangement is simple cubic: one atom at each corner of the cube. Each atom has six nearest "
          "neighbours: we call that the coordination number. But simple cubic packs space poorly, and almost no metal "
          "uses it. Polonium is the famous exception.",
    "share": "How many atoms belong to one cell? A corner atom is shared by eight cells that meet at that corner, so only "
             "one eighth of it is inside this one. Eight corners times one eighth gives exactly one atom per simple cubic cell.",
    "bcc": "Now add one more atom, in the very centre of the cube. This is body-centred cubic, or BCC. Iron at room "
           "temperature, chromium, tungsten, molybdenum and vanadium all crystallise this way.",
    "bcc2": "The centre atom touches all eight corner atoms, so the coordination number is eight. And the atoms touch "
            "along the body diagonal of the cube. That diagonal is a root three long, and it spans four radii. So a equals "
            "four R over root three. Counting atoms: eight corners times one eighth, plus one in the centre: two atoms per cell.",
    "apf": "How well do the spheres fill space? The atomic packing factor is the volume of the atoms in the cell, divided by "
           "the volume of the cell. For BCC it comes out to zero point six eight: sixty-eight percent of space is filled "
           "with atoms. For simple cubic, only fifty-two percent.",
    "fcc": "Next, face-centred cubic, or FCC. Keep the corner atoms, remove the centre one, and place an atom in the "
           "middle of each of the six faces. Aluminium, copper, nickel, silver, gold, and iron above nine hundred and "
           "twelve degrees, are all FCC.",
    "fcc2": "Here the atoms touch along the face diagonal. It is a root two long, and spans four radii, so a equals two "
            "root two R. Atoms per cell: eight corners times one eighth, plus six faces times one half: four atoms.",
    "fcc3": "Each atom has twelve nearest neighbours. Take this face atom: four corners of its own face, four face centres "
            "in this cell, and four more in the cell next door. Twelve is the maximum possible for equal spheres, and the "
            "packing factor reaches zero point seven four. No arrangement of equal spheres packs denser.",
    "stack": "There's a second way to reach that same density, and to see it, let's build crystals layer by layer. The "
             "densest possible layer is a triangular one, like oranges on a market stall. Call it layer A. The next layer, "
             "B, sits in half of the hollows of layer A.",
    "stack2": "For the third layer, there are two choices. Put it directly above layer A, and repeat: A B A B. That gives "
              "the hexagonal close-packed structure. Or put it in the other set of hollows, a new position C, and repeat: "
              "A B C A B C. That's exactly face-centred cubic, seen along its body diagonal.",
    "hcp": "Here is the hexagonal close-packed cell, or HCP. Hexagonal layers at top and bottom, with three atoms tucked in "
           "between. Like FCC, it has twelve nearest neighbours and a packing factor of zero point seven four. For ideal "
           "spheres, the height over width ratio, c over a, is one point six three three. Magnesium, titanium, zinc and "
           "cobalt are HCP.",
    "table": "Let's compare. Simple cubic: one atom per cell, six neighbours, fifty-two percent packing. BCC: two atoms, "
             "eight neighbours, sixty-eight percent. FCC: four atoms, twelve neighbours, seventy-four percent. And HCP: "
             "six atoms in the hexagonal prism, twelve neighbours, seventy-four percent.",
    "density": "With the unit cell, we can predict density, without ever weighing the metal. Density equals the mass of the "
               "atoms in the cell, divided by the cell volume: n times the atomic mass, over a cubed times Avogadro's number. "
               "Copper is FCC, so n is four, with a lattice parameter of zero point three six one five nanometres.",
    "density2": "Plug in the numbers: four times sixty-three point five five grams per mole, divided by the cell volume and "
                "Avogadro's number. The result is eight point nine three grams per cubic centimetre. The measured value is "
                "eight point nine six. Our model of hard spheres in a cube is within half a percent.",
    "poly": "Now, back to that iron wire. Some metals change crystal structure with temperature: this is called "
            "polymorphism, or allotropy. Pure iron is BCC up to nine hundred and twelve degrees: alpha iron, or ferrite. "
            "Then it becomes FCC: gamma iron, or austenite. At one thousand three hundred and ninety-four degrees it "
            "returns to BCC, delta iron, and it melts at one thousand five hundred and thirty-eight.",
    "poly2": "Because FCC packs atoms more densely than BCC, the switch to austenite at nine hundred and twelve degrees "
             "makes the iron contract, by about one percent in volume. That's the jump our wire showed. And this change "
             "of structure is the secret behind the heat treatment of steel, which we'll meet in lectures eight and nine.",
    "miller": "To talk about directions and planes in a crystal, we use Miller indices. A direction is written in square "
              "brackets, as the smallest whole-number coordinates of a vector from the origin. Along an edge, one zero zero. "
              "Along a face diagonal, one one zero. Along the body diagonal, one one one.",
    "miller2": "For a plane, take where it cuts the three axes, in units of a. Take the reciprocals, clear any fractions, "
               "and write them in round brackets. A cube face cuts x at one, and never meets y or z. Reciprocals: one, zero, "
               "zero. The plane one zero zero. This diagonal plane cuts x and y at one: one one zero. And this one cuts all "
               "three axes at one: the one one one plane.",
    "miller3": "Why care? Because metals deform by atomic planes sliding over each other, and they slide most easily on the "
               "most densely packed planes, along the most densely packed directions. In FCC, those are the one one one "
               "planes, the close-packed layers we stacked a moment ago. We'll use this when we study dislocations and "
               "strength.",
    "grains": "One more thing. A real piece of metal is rarely one single crystal. As the liquid solidifies, crystals start "
              "growing at many points at once, each with its own orientation. Where they meet, they form grain boundaries. "
              "So most metals are polycrystals: millions of tiny grains. Under a microscope, after polishing and etching, "
              "you can see them.",
    "grains2": "Sometimes engineers remove grain boundaries completely. The turbine blades in jet engines are often cast as "
               "a single crystal of nickel superalloy, because at high temperature, grain boundaries are where creep and "
               "damage begin.",
    "why": "So why does the crystal structure matter so much? FCC metals, like copper, aluminium and gold, stay ductile even "
           "at very low temperatures. Many BCC metals, including ordinary steels, become brittle when cold: in the Second "
           "World War, some welded Liberty ships cracked in two in icy water. And HCP metals, like magnesium, have fewer "
           "easy slip planes, so they are harder to form at room temperature.",
    "check_q": "Time to check yourself. Chromium is BCC, with an atomic radius of zero point one two five nanometres and an "
               "atomic mass of fifty-two grams per mole. What is its lattice parameter, and its density? Pause the video, "
               "and try it.",
    "check_a": "For BCC, a equals four R over root three: zero point two eight nine nanometres. Then the density: two atoms "
               "times fifty-two, divided by a cubed times Avogadro's number. That's about seven point one eight grams per "
               "cubic centimetre. The measured value is seven point one nine.",
    "summary": "Let's summarise. Metals are crystalline, built from a repeating unit cell. Most adopt one of three "
               "structures: BCC, with eight neighbours and sixty-eight percent packing; FCC and HCP, with twelve "
               "neighbours and seventy-four percent, which differ only in how close-packed layers stack. From the unit "
               "cell we can calculate density, and Miller indices let us name directions and planes. Some metals, like "
               "iron, change structure with temperature.",
    "next": "But real crystals are never perfect. In lecture three, we'll look at defects: vacancies, dislocations and grain "
            "boundaries, and discover why imperfections are what make metals useful. This is The Science Lantern.",
}
CAPS = {
    "intro": "Heat an iron wire until it glows: it expands. But at 912 °C, it suddenly gets shorter while still heating up. "
             "Nothing melted or reacted: the atoms rearranged into a different crystal structure. Lecture two: crystal structures.",
    "bcc2": "The centre atom touches all 8 corners: coordination number 8. Atoms touch along the body diagonal: a√3 = 4R, "
            "so a = 4R/√3. Atoms per cell: 8 × 1/8 + 1 = 2.",
    "fcc2": "Atoms touch along the face diagonal: a√2 = 4R, so a = 2√2·R. Atoms per cell: 8 × 1/8 + 6 × 1/2 = 4.",
    "density": "From the unit cell we can predict density: ρ = nA / (a³·N_A). Copper is FCC: n = 4, a = 0.3615 nm.",
    "density2": "ρ = 4 × 63.55 g/mol ÷ (a³ × N_A) = 8.93 g/cm³. Measured: 8.96 g/cm³. Within half a percent.",
    "poly": "Polymorphism: some metals change structure with temperature. Iron is BCC (α, ferrite) up to 912 °C, FCC (γ, "
            "austenite) up to 1,394 °C, BCC again (δ) up to its melting point, 1,538 °C.",
    "miller": "Miller indices name directions and planes. A direction [uvw] is the smallest whole-number vector: "
              "[100] along an edge, [110] along a face diagonal, [111] along the body diagonal.",
    "miller2": "For a plane: intercepts in units of a, take reciprocals, clear fractions. Cube face: 1, ∞, ∞ → (100). "
               "Diagonal plane: 1, 1, ∞ → (110). Cutting all three axes at 1: (111).",
    "check_q": "Check yourself. Chromium is BCC, R = 0.125 nm, A = 52.00 g/mol. What is its lattice parameter, and its "
               "density? Pause the video, and try it.",
    "check_a": "BCC: a = 4R/√3 = 0.289 nm. ρ = 2 × 52.00 / (a³·N_A) ≈ 7.18 g/cm³. Measured: 7.19 g/cm³.",
}


# ---- 3D helpers (orthographic projection, depth-sorted) -------------------------------------------------------
def proj(p, th, ph, s, c):
    """p in model coords (x, y, z), z up. Returns (screen point, depth); larger depth = further away."""
    x, y, z = p
    xr = x * np.cos(th) - y * np.sin(th)
    yr = x * np.sin(th) + y * np.cos(th)
    sx = xr
    sy = z * np.cos(ph) + yr * np.sin(ph)
    d = yr * np.cos(ph) - z * np.sin(ph)
    return np.array(c, float) + s * np.array([sx, sy, 0.0]), d


def ball(pt, r, color):
    b = Circle(r, fill_color=color, fill_opacity=1, stroke_color=interpolate_color(ManimColor(color), BLACK, 0.55), stroke_width=1.5).move_to(pt)
    hl = Circle(r * 0.32, fill_color=WHITE, fill_opacity=0.45, stroke_width=0).move_to(pt + np.array([-0.33 * r, 0.33 * r, 0]))
    return VGroup(b, hl)


CUBE_E = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
CUBE_V = [np.array([i, j, k], float) for k in (0, 1) for j in (0, 1) for i in (0, 1)]   # index = i + 2j + 4k
HARD = {"sc": 0.5, "bcc": np.sqrt(3) / 4, "fcc": np.sqrt(2) / 4}


def sites(kind):
    corners = [(v, "c") for v in CUBE_V]
    if kind == "sc":
        return corners
    if kind == "bcc":
        return corners + [(np.array([0.5, 0.5, 0.5]), "i")]
    faces = [np.array(f, float) for f in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5))]
    return corners + [(f, "i") for f in faces]


def cube_cell(kind, th, ph, s=2.6, c=ORIGIN, hard=0.0, small=0.1, edge_col=GREY_B, extra=None):
    """Unit cell drawing. hard: 0 = small balls, 1 = touching hard spheres."""
    g = VGroup()
    P = {}
    for idx, v in enumerate(CUBE_V):
        P[idx] = proj(v - 0.5, th, ph, s, c)
    for a_, b_ in CUBE_E:
        back = (P[a_][1] + P[b_][1]) / 2 > 0.15
        g.add(Line(P[a_][0], P[b_][0], stroke_color=edge_col, stroke_width=2 if back else 3, stroke_opacity=0.45 if back else 0.95))
    if extra is not None:
        g.add(extra(lambda p: proj(np.array(p, float) - 0.5, th, ph, s, c)[0]))
    R = small + (HARD[kind] - small) * hard
    atoms = []
    for v, t in sites(kind):
        pt, d = proj(v - 0.5, th, ph, s, c)
        atoms.append((d, ball(pt, R * s, ATOM_C if t == "c" else ATOM_I)))
    for d, b in sorted(atoms, key=lambda x: -x[0]):
        g.add(b)
    return g


def hcp_cell(th, ph, s=1.45, c=ORIGIN, small=0.16, hard=0.0):
    ch = 1.633
    g = VGroup()
    hexv = [np.array([np.cos(k * PI / 3), np.sin(k * PI / 3), 0]) for k in range(6)]
    P = lambda v: proj(np.array(v, float) - np.array([0, 0, ch / 2]), th, ph, s, c)
    for z in (0, ch):
        for k in range(6):
            p1, d1 = P(hexv[k] + [0, 0, z])
            p2, d2 = P(hexv[(k + 1) % 6] + [0, 0, z])
            back = (d1 + d2) / 2 > 0.2
            g.add(Line(p1, p2, stroke_color=GREY_B, stroke_width=2 if back else 3, stroke_opacity=0.45 if back else 0.95))
    for k in range(6):
        p1, d1 = P(hexv[k])
        p2, d2 = P(hexv[k] + [0, 0, ch])
        back = d1 > 0.2
        g.add(Line(p1, p2, stroke_color=GREY_B, stroke_width=2 if back else 3, stroke_opacity=0.45 if back else 0.95))
    pts = []
    for z in (0, ch):
        pts += [(hexv[k] + [0, 0, z], "c") for k in range(6)] + [(np.array([0, 0, z]), "c")]
    for k in range(3):
        a_ = PI / 6 + k * 2 * PI / 3
        pts.append((np.array([np.cos(a_) / np.sqrt(3), np.sin(a_) / np.sqrt(3), ch / 2]), "i"))
    R = small + (0.5 - small) * hard
    atoms = []
    for v, t in pts:
        pt, d = P(v)
        atoms.append((d, ball(pt, R * s, ATOM_C if t == "c" else ATOM_I)))
    for d, b in sorted(atoms, key=lambda x: -x[0]):
        g.add(b)
    return g


def tri_layer(d, offset, color, box_w, box_h, center, filled=True, opacity=1.0):
    g = VGroup()
    c = np.array(center, float)
    for j in range(-8, 9):
        for i in range(-12, 13):
            p = np.array([(i + 0.5 * j) * d, j * d * np.sqrt(3) / 2, 0]) + np.array(offset)
            if abs(p[0]) > box_w / 2 - d * 0.45 or abs(p[1]) > box_h / 2 - d * 0.45:
                continue
            if filled:
                g.add(Circle(d / 2 * 0.97, fill_color=color, fill_opacity=opacity, stroke_color=BLACK, stroke_width=1.5).move_to(c + p))
            else:
                g.add(Circle(d / 2 * 0.62, fill_opacity=0, stroke_color=color, stroke_width=5).move_to(c + p))
    return g


class L02Crystals(MetLecture):
    NUM, TITLE, SUBTITLE = 2, "Crystal Structures", "how atoms stack in metals"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018)",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016)",
               "R.E. Reed-Hill & R. Abbaschian, Physical Metallurgy Principles, 3rd ed., PWS (1994)",
               "Lattice parameters & densities: CRC Handbook of Chemistry and Physics, 97th ed. (2016)",
               "Iron allotropes: ASM Handbook Vol. 3, Alloy Phase Diagrams (2016)"]

    def construct(self):
        self.setup_lecture()

        # ---- intro: the shrinking iron wire --------------------------------------------------------------------
        ax = Axes(x_range=[0, 1100, 200], y_range=[0, 10, 2], x_length=7.6, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 3}).move_to(DOWN * 0.3)
        xl = T("temperature (°C)", 24, GREY_A).next_to(ax.x_axis, DOWN, buff=0.25)
        yl = T("wire length", 24, GREY_A).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.25)
        curve = VMobject(stroke_color=GOLD, stroke_width=6).set_points_as_corners(
            [ax.c2p(20, 1.0), ax.c2p(912, 7.6), ax.c2p(915, 5.4), ax.c2p(1080, 6.8)])
        mark = DashedLine(ax.c2p(912, 0), ax.c2p(912, 9.5), color=RED_M, stroke_width=3)
        ml = T("912 °C", 26, RED_M, BOLD).next_to(mark, UP, buff=0.1)
        shrink = T("shorter!", 28, RED_M, HEAVY).next_to(ax.c2p(960, 5.6), RIGHT, buff=0.15)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
            self.play(Create(curve), run_time=rt(t.duration * 0.35), rate_func=linear)
            self.play(Create(mark), FadeIn(ml), FadeIn(shrink, scale=1.3), run_time=0.8)
            self.wait(rt(t.duration * 0.62 - t.duration * 0.35 - 1.6, 0))
            self.play(FadeOut(VGroup(ax, xl, yl, curve, mark, ml, shrink)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.5))
            self.play(Indicate(rm[1][1], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["describe the BCC, FCC and HCP structures",
                              "count atoms per cell, coordination number and packing factor",
                              "calculate the density of a metal from its unit cell",
                              "name crystal directions and planes (Miller indices)"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. crystalline vs amorphous --------------------------------------------------------------------------
        rng = np.random.default_rng(3)
        cry = VGroup(*[ball(LEFT * 3.4 + np.array([(i - 3) * 0.5, (j - 2.5) * 0.5, 0]), 0.21, ATOM_C) for i in range(7) for j in range(6)])
        amo_pts = []
        tries = 0
        while len(amo_pts) < 24 and tries < 20000:
            tries += 1
            p = np.array([rng.uniform(-1.6, 1.6), rng.uniform(-1.35, 1.35), 0])
            if all(np.linalg.norm(p - q) > 0.46 for q in amo_pts):
                amo_pts.append(p)
        amo = VGroup(*[ball(RIGHT * 3.4 + p, 0.21, "#76D7C4") for p in amo_pts])
        lc = T("crystalline: metals", 28, GOLD, BOLD).next_to(cry, DOWN, buff=0.4)
        la = T("amorphous: window glass", 28, "#76D7C4", BOLD).next_to(amo, DOWN, buff=0.4).set_y(lc.get_y())
        grid = VGroup(*[DashedLine(LEFT * 3.4 + np.array([-1.8, (j - 2.5) * 0.5, 0]), LEFT * 3.4 + np.array([1.8, (j - 2.5) * 0.5, 0]),
                                   color=GOLD, stroke_width=1.5, dash_length=0.08) for j in range(6)])
        with self.say("order") as t:
            self.play(FadeOut(ob), run_time=0.4)
            self.set_chapter(1, "What is a crystal?")
            self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in cry], lag_ratio=0.02), FadeIn(lc), run_time=1.6)
            self.play(Create(grid), run_time=1.0)
            self.wait(rt(t.duration * 0.35 - 2.6, 0))
            self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in amo], lag_ratio=0.02), FadeIn(la), run_time=1.6)

        # ---- 2. unit cell -------------------------------------------------------------------------------------------------
        wall = VGroup()
        for j in range(3):
            for i in range(4):
                sq = Square(1.1, stroke_color=GREY_B, stroke_width=2).move_to(LEFT * 3.6 + np.array([(i - 1.5) * 1.1, (j - 1) * 1.1, 0]))
                wall.add(sq)
        wall_atoms = VGroup(*[ball(LEFT * 3.6 + np.array([(i - 2) * 1.1, (j - 1.5) * 1.1, 0]), 0.14, ATOM_C) for i in range(5) for j in range(4)])
        one = wall[5].copy().set_stroke(GOLD, 6)
        th = ValueTracker(-0.6)
        cell = always_redraw(lambda: cube_cell("sc", th.get_value(), 0.42, s=2.4, c=RIGHT * 3.4 + DOWN * 0.1, small=0.1))
        a_lab = MathTex("a", font_size=48, color=GOLD).move_to(RIGHT * 3.4 + DOWN * 2.0)
        a_val = T("a ≈ 0.3 nm for most metals", 26, GOLD, BOLD).move_to(DOWN * 2.45)
        with self.say("cell") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(2, "The unit cell")
            self.play(Create(wall), FadeIn(wall_atoms), run_time=1.2)
            self.play(Create(one), run_time=0.6)
            big = Square(2.4, stroke_color=GOLD).move_to(RIGHT * 3.4 + DOWN * 0.1)
            self.play(TransformFromCopy(one, big), run_time=0.9)
            self.remove(big)
            self.add(cell)
            self.play(th.animate.set_value(0.0), run_time=rt(t.duration * 0.35, 1))
            self.play(FadeIn(a_lab), FadeIn(a_val), run_time=0.6)

        hard = ValueTracker(0.0)
        cell.clear_updaters()
        self.remove(cell)
        cell = always_redraw(lambda: cube_cell("sc", th.get_value(), 0.42, s=2.4, c=RIGHT * 3.4 + DOWN * 0.1, small=0.1, hard=hard.get_value()))
        self.add(cell)
        with self.say("spheres") as t:
            self.play(FadeOut(VGroup(a_lab, a_val)), run_time=0.4)
            self.play(hard.animate.set_value(1.0), run_time=rt(t.duration * 0.3, 1))
            self.wait(rt(t.duration * 0.2, 0))
            self.play(hard.animate.set_value(0.0), run_time=rt(t.duration * 0.25, 1))

        # ---- 3. simple cubic ---------------------------------------------------------------------------------------------
        cell.clear_updaters()
        self.remove(cell)
        th.set_value(-0.5)
        C1 = LEFT * 3.0 + DOWN * 0.15
        sc = always_redraw(lambda: cube_cell("sc", th.get_value(), 0.42, s=2.6, c=C1))
        sc_t = T("Simple cubic (SC)", 34, WHITE, HEAVY).move_to(RIGHT * 3.0 + UP * 1.9)
        sc_cn = VGroup(T("coordination number", 26, GREY_A), T("6", 56, GOLD, HEAVY)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.0 + UP * 0.5)
        sc_ex = T("only metal: polonium", 26, GREY_A).move_to(RIGHT * 3.0 + DOWN * 0.8)
        with self.say("sc") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(3, "Cubic structures")
            self.add(sc)
            self.play(FadeIn(sc_t), th.animate.set_value(-0.2), run_time=1.2)
            self.play(FadeIn(sc_cn, shift=UP * 0.2), run_time=0.6)
            self.wait(rt(t.duration * 0.4 - 1.8, 0))
            self.play(FadeIn(sc_ex), th.animate.set_value(0.2), run_time=rt(t.duration * 0.3, 1))

        # sharing: corner atom split into 8 cells (2D sketch: 4 squares meeting at a point, 'x2 layers')
        sq4 = VGroup(*[Square(1.6, stroke_color=GREY_B, stroke_width=3).move_to(RIGHT * 3.0 + DOWN * 0.95 + np.array([dx * 0.8, dy * 0.8, 0]))
                       for dx in (-1, 1) for dy in (-1, 1)])
        corner = ball(RIGHT * 3.0 + DOWN * 0.95, 0.42, ATOM_C)
        wedge = Sector(radius=0.42, angle=PI / 2, start_angle=0, fill_color=GOLD, fill_opacity=0.9, stroke_width=0).move_arc_center_to(RIGHT * 3.0 + DOWN * 0.95)
        eq = MathTex(r"8 \times \tfrac{1}{8} = 1 \text{ atom / cell}", font_size=42).move_to(RIGHT * 3.0 + DOWN * 2.45)
        s8 = T("shared by 8 cells (4 here, 4 behind)", 22, GREY_A).next_to(sq4, UP, buff=0.15)
        with self.say("share") as t:
            self.play(FadeOut(VGroup(sc_cn, sc_ex)), run_time=0.4)
            self.play(Create(sq4), FadeIn(corner), FadeIn(s8), run_time=0.9)
            self.play(FadeIn(wedge), run_time=0.6)
            self.wait(rt(t.duration * 0.45 - 1.9, 0))
            self.play(Write(eq), run_time=1.2)

        # ---- BCC ---------------------------------------------------------------------------------------------------------------
        bcc = always_redraw(lambda: cube_cell("bcc", th.get_value(), 0.42, s=2.6, c=C1))
        bcc_t = T("Body-centred cubic (BCC)", 34, WHITE, HEAVY).move_to(RIGHT * 3.0 + UP * 1.9)
        bcc_ex = VGroup(*[chip(e, "#2E86C1", 24, WHITE) for e in ("α-Fe", "Cr", "W", "Mo", "V")]).arrange(RIGHT, buff=0.18).move_to(RIGHT * 3.0 + UP * 0.9)
        with self.say("bcc") as t:
            self.play(FadeOut(VGroup(sq4, corner, wedge, eq, s8, sc_t)), run_time=0.4)
            sc.clear_updaters()
            self.remove(sc)
            self.add(bcc)
            self.play(FadeIn(bcc_t), th.animate.set_value(-0.35), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(c_, scale=0.8) for c_ in bcc_ex], lag_ratio=0.2), run_time=rt(t.duration * 0.4, 1))

        def bcc_extra(P):
            g = VGroup()
            for v in CUBE_V:
                g.add(Line(P([0.5, 0.5, 0.5]), P(v), stroke_color=GOLD, stroke_width=2.5, stroke_opacity=0.8))
            return g

        bcc.clear_updaters()
        self.remove(bcc)
        th.set_value(-0.35)
        bccx = always_redraw(lambda: cube_cell("bcc", th.get_value(), 0.42, s=2.6, c=C1, extra=bcc_extra))
        cn8 = VGroup(T("coordination number", 26, GREY_A), T("8", 56, GOLD, HEAVY)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.0 + DOWN * 0.1)
        rel = MathTex(r"a\sqrt{3} = 4R \;\Rightarrow\; a = \frac{4R}{\sqrt{3}}", font_size=44).move_to(RIGHT * 3.0 + DOWN * 1.2)
        nb = MathTex(r"n = 8\times\tfrac18 + 1 = 2", font_size=44, color=GOLD).move_to(RIGHT * 3.0 + DOWN * 2.3)
        with self.say("bcc2") as t:
            self.add(bccx)
            self.play(FadeIn(cn8), run_time=0.6)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(Write(rel), run_time=1.4)
            self.wait(rt(t.duration * 0.35, 0))
            self.play(Write(nb), run_time=1.2)

        bccx.clear_updaters()
        self.remove(bccx)
        hard.set_value(0.0)
        bcch = always_redraw(lambda: cube_cell("bcc", th.get_value(), 0.42, s=2.6, c=C1, hard=hard.get_value()))
        self.add(bcch)
        apf = MathTex(r"\text{APF} = \frac{\text{volume of atoms}}{\text{volume of cell}}", font_size=40).move_to(RIGHT * 3.0 + UP * 0.6)
        apf_v = VGroup(T("BCC  0.68", 40, GOLD, HEAVY), T("SC  0.52", 30, GREY_A, BOLD)).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.0 + DOWN * 1.2)
        with self.say("apf") as t:
            self.play(FadeOut(VGroup(bcc_ex, cn8, rel, nb)), run_time=0.4)
            self.play(hard.animate.set_value(1.0), Write(apf), run_time=1.4)
            self.play(FadeIn(apf_v[0], scale=1.2), run_time=0.6)
            self.wait(rt(t.duration * 0.45 - 2.4, 0))
            self.play(FadeIn(apf_v[1]), run_time=0.5)

        # ---- FCC ---------------------------------------------------------------------------------------------------------------
        bcch.clear_updaters()
        self.remove(bcch)
        hard.set_value(0.0)
        fcc = always_redraw(lambda: cube_cell("fcc", th.get_value(), 0.42, s=2.6, c=C1, hard=hard.get_value()))
        fcc_t = T("Face-centred cubic (FCC)", 34, WHITE, HEAVY).move_to(RIGHT * 3.0 + UP * 1.9)
        fcc_ex = VGroup(*[chip(e, "#2E86C1", 24, WHITE) for e in ("Al", "Cu", "Ni", "Ag", "Au", "γ-Fe")]).arrange(RIGHT, buff=0.16).move_to(RIGHT * 3.0 + UP * 0.9)
        with self.say("fcc") as t:
            self.play(FadeOut(VGroup(apf, apf_v, bcc_t)), run_time=0.4)
            self.add(fcc)
            self.play(FadeIn(fcc_t), th.animate.set_value(-0.6), run_time=1.4)
            self.play(LaggedStart(*[FadeIn(c_, scale=0.8) for c_ in fcc_ex], lag_ratio=0.2), run_time=rt(t.duration * 0.4, 1))

        def face_diag(P):
            return VGroup(Line(P([0, 0, 0]), P([1, 0, 1]), stroke_color=GOLD, stroke_width=5))

        fcc.clear_updaters()
        self.remove(fcc)
        th.set_value(-0.6)
        fccd = always_redraw(lambda: cube_cell("fcc", th.get_value(), 0.42, s=2.6, c=C1, extra=face_diag))
        self.add(fccd)
        rel2 = MathTex(r"a\sqrt{2} = 4R \;\Rightarrow\; a = 2\sqrt{2}\,R", font_size=44).move_to(RIGHT * 3.0 + DOWN * 0.4)
        nf = MathTex(r"n = 8\times\tfrac18 + 6\times\tfrac12 = 4", font_size=44, color=GOLD).move_to(RIGHT * 3.0 + DOWN * 1.6)
        with self.say("fcc2") as t:
            self.play(Indicate(fcc_t, color=GOLD, scale_factor=1.03), run_time=0.6)
            self.play(Write(rel2), run_time=1.4)
            self.wait(rt(t.duration * 0.4 - 2.0, 0))
            self.play(Write(nf), run_time=1.4)

        def fcc_nb(P):
            g = VGroup()
            src = [1, 0.5, 0.5]
            for q in ([1, 0, 0], [1, 1, 0], [1, 0, 1], [1, 1, 1], [0.5, 0, 0.5], [0.5, 1, 0.5], [0.5, 0.5, 0], [0.5, 0.5, 1]):
                g.add(Line(P(src), P(q), stroke_color=GOLD, stroke_width=3, stroke_opacity=0.9))
            return g

        fccd.clear_updaters()
        self.remove(fccd)
        fccn = always_redraw(lambda: cube_cell("fcc", th.get_value(), 0.42, s=2.6, c=C1, extra=fcc_nb))
        cn12 = VGroup(T("4 corners + 4 faces + 4 next door =", 26, GREY_A), T("12", 56, GOLD, HEAVY)).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.0 + DOWN * 0.4)
        apf74 = T("APF = 0.74  (the maximum)", 34, GOLD, HEAVY).move_to(RIGHT * 3.0 + DOWN * 1.6)
        with self.say("fcc3") as t:
            self.play(FadeOut(VGroup(rel2, nf, fcc_ex)), run_time=0.4)
            self.add(fccn)
            self.play(th.animate.set_value(-0.95), FadeIn(cn12[0]), run_time=1.4)
            self.play(FadeIn(cn12[1], scale=1.3), run_time=0.6)
            self.wait(rt(t.duration * 0.5 - 2.4, 0))
            fccn.clear_updaters()
            self.remove(fccn)
            self.add(fcc)
            fcc.add_updater(lambda m: m.become(cube_cell("fcc", th.get_value(), 0.42, s=2.6, c=C1, hard=hard.get_value())))
            self.play(hard.animate.set_value(1.0), FadeIn(apf74), run_time=1.4)

        # ---- 4. stacking close-packed layers ------------------------------------------------------------------------------
        fcc.clear_updaters()
        d = 0.62
        BOXW, BOXH = 6.4, 4.4
        cen = DOWN * 0.15
        A = tri_layer(d, (0, 0, 0), LAYER_A, BOXW, BOXH, cen)
        B = tri_layer(d, (d / 2, d * np.sqrt(3) / 6, 0), LAYER_B, BOXW, BOXH, cen, opacity=0.92)
        la_ = chip("A", LAYER_A, 28).move_to(RIGHT * 5.0 + UP * 1.2)
        lb_ = chip("B", LAYER_B, 28).move_to(RIGHT * 5.0 + UP * 0.3)
        with self.say("stack") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(4, "Stacking layers")
            self.play(LaggedStart(*[FadeIn(c_, scale=0.6) for c_ in A], lag_ratio=0.01), FadeIn(la_), run_time=1.6)
            self.wait(rt(t.duration * 0.55 - 2.1, 0))
            self.play(LaggedStart(*[FadeIn(c_, shift=DOWN * 0.15) for c_ in B], lag_ratio=0.01), FadeIn(lb_), run_time=1.6)

        base = VGroup(A, B)
        L = base.copy().scale(0.62, about_point=cen).shift(LEFT * 3.4 + DOWN * 0.35 - cen)
        Rr = base.copy().scale(0.62, about_point=cen).shift(RIGHT * 3.4 + DOWN * 0.35 - cen)
        Lc, Rc = LEFT * 3.4 + DOWN * 0.35, RIGHT * 3.4 + DOWN * 0.35
        dl = d * 0.62
        A3 = tri_layer(dl, (0, 0, 0), WHITE, BOXW * 0.62, BOXH * 0.62, Lc, filled=False)
        C3 = tri_layer(dl, (dl, dl * np.sqrt(3) / 3, 0), LAYER_C, BOXW * 0.62, BOXH * 0.62, Rc, filled=False)
        tl = VGroup(T("3rd layer above A", 26, WHITE, BOLD), T("A B A B …  →  HCP", 34, GOLD, HEAVY)).arrange(DOWN, buff=0.15).next_to(L, UP, buff=0.25)
        tr_ = VGroup(T("3rd layer in new spot C", 26, LAYER_C, BOLD), T("A B C A B C …  →  FCC", 34, GOLD, HEAVY)).arrange(DOWN, buff=0.15).next_to(Rr, UP, buff=0.25)
        with self.say("stack2") as t:
            self.play(FadeOut(VGroup(la_, lb_)), ReplacementTransform(base, L), FadeIn(Rr), run_time=1.0)
            self.play(LaggedStart(*[Create(c_) for c_ in A3], lag_ratio=0.01), FadeIn(tl[0]), run_time=1.4)
            self.play(FadeIn(tl[1]), run_time=0.5)
            self.wait(rt(t.duration * 0.45 - 2.9, 0))
            self.play(LaggedStart(*[Create(c_) for c_ in C3], lag_ratio=0.01), FadeIn(tr_[0]), run_time=1.4)
            self.play(FadeIn(tr_[1]), run_time=0.5)

        # ---- HCP cell -------------------------------------------------------------------------------------------------------------
        th.set_value(-0.3)
        hard.set_value(0.0)
        hc = always_redraw(lambda: hcp_cell(th.get_value(), 0.38, s=1.5, c=LEFT * 3.0 + DOWN * 0.2, hard=hard.get_value()))
        hcp_t = T("Hexagonal close-packed (HCP)", 34, WHITE, HEAVY).move_to(RIGHT * 3.0 + UP * 1.9)
        hcp_f = VGroup(T("coordination number 12", 28, WHITE, BOLD), T("APF = 0.74", 28, GOLD, BOLD),
                       MathTex(r"c/a = 1.633 \ \text{(ideal)}", font_size=40)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.0 + UP * 0.3)
        hcp_ex = VGroup(*[chip(e, "#2E86C1", 24, WHITE) for e in ("Mg", "Ti", "Zn", "Co")]).arrange(RIGHT, buff=0.18).move_to(RIGHT * 3.0 + DOWN * 1.6)
        with self.say("hcp") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.add(hc)
            self.play(FadeIn(hcp_t), th.animate.set_value(0.1), run_time=1.4)
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in hcp_f], lag_ratio=0.5), th.animate.set_value(0.4), run_time=rt(t.duration * 0.45, 1.5))
            self.play(LaggedStart(*[FadeIn(c_, scale=0.8) for c_ in hcp_ex], lag_ratio=0.2), hard.animate.set_value(1.0), run_time=rt(t.duration * 0.25, 1))

        # ---- comparison table ------------------------------------------------------------------------------------------------------
        hc.clear_updaters()
        tb = self.table(["structure", "atoms / cell", "coordination", "packing (APF)", "examples"],
                        [["SC", "1", "6", "0.52", "Po"],
                         ["BCC", "2", "8", "0.68", "α-Fe, Cr, W, Mo"],
                         ["FCC", "4", "12", "0.74", "Al, Cu, Ni, Au, γ-Fe"],
                         ["HCP", "6", "12", "0.74", "Mg, Ti, Zn, Co"]], [2.0, 2.3, 2.3, 2.5, 3.6], size=28).move_to(DOWN * 0.1)
        with self.say("table") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(5, "Comparing structures")
            self.play(FadeIn(tb[0]), Create(tb[1]), run_time=0.6)
            for r in tb[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.18, 0.4))

        # ---- 5. density -------------------------------------------------------------------------------------------------------------
        th.set_value(-0.5)
        cu = cube_cell("fcc", -0.5, 0.42, s=2.0, c=LEFT * 4.3 + DOWN * 0.3, hard=1.0)
        cu_l = T("copper (FCC)", 28, GOLD, BOLD).next_to(cu, DOWN, buff=0.3)
        f1 = MathTex(r"\rho = \frac{n\,A}{a^3\,N_A}", font_size=64).move_to(RIGHT * 1.6 + UP * 1.4)
        vals = VGroup(MathTex(r"n = 4", font_size=40), MathTex(r"A = 63.55\ \text{g/mol}", font_size=40),
                      MathTex(r"a = 0.3615\ \text{nm} = 3.615\times10^{-8}\ \text{cm}", font_size=40),
                      MathTex(r"N_A = 6.022\times10^{23}\ \text{mol}^{-1}", font_size=40)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(RIGHT * 1.9 + DOWN * 0.7)
        with self.say("density") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(6, "Density from the cell")
            self.play(FadeIn(cu), FadeIn(cu_l), run_time=0.8)
            self.play(Write(f1), run_time=1.4)
            self.wait(rt(t.duration * 0.55 - 2.7, 0))
            self.play(LaggedStart(*[FadeIn(v, shift=RIGHT * 0.2) for v in vals], lag_ratio=0.35), run_time=rt(t.duration * 0.3, 1))

        calc = MathTex(r"\rho = \frac{4 \times 63.55}{(3.615\times10^{-8})^3 \times 6.022\times10^{23}}", font_size=44).move_to(RIGHT * 1.7 + UP * 0.6)
        res = MathTex(r"\rho \approx 8.93\ \text{g/cm}^3", font_size=60, color=GOLD).move_to(RIGHT * 1.7 + DOWN * 0.9)
        meas = T("measured: 8.96 g/cm³  (within 0.5 %)", 30, GREEN_M, BOLD).move_to(RIGHT * 1.7 + DOWN * 2.0)
        with self.say("density2") as t:
            self.play(FadeOut(vals), f1.animate.scale(0.7).move_to(RIGHT * 1.7 + UP * 2.0), run_time=0.6)
            self.play(Write(calc), run_time=1.8)
            self.wait(rt(t.duration * 0.35 - 2.4, 0))
            self.play(FadeIn(res, scale=1.2), run_time=0.8)
            self.wait(rt(t.duration * 0.2, 0))
            self.play(FadeIn(meas, shift=UP * 0.2), run_time=0.6)

        # ---- 6. polymorphism: iron ------------------------------------------------------------------------------------------------
        x0, x1 = -6.0, 6.0
        def tx(T_):
            return x0 + (x1 - x0) * T_ / 1700
        y = 0.4
        segs = [(0, 912, "#2E86C1", "α-Fe  BCC", "ferrite"), (912, 1394, "#C0392B", "γ-Fe  FCC", "austenite"),
                (1394, 1538, "#2E86C1", "δ-Fe  BCC", ""), (1538, 1700, "#E67E22", "liquid", "")]
        bar = VGroup()
        labs = VGroup()
        for a_, b_, col, name, sub in segs:
            r = Rectangle(width=tx(b_) - tx(a_), height=0.7, fill_color=col, fill_opacity=0.85, stroke_width=0).move_to([(tx(a_) + tx(b_)) / 2, y, 0])
            bar.add(r)
            nm = fitw(T(name, 24 if b_ - a_ > 300 else 18, WHITE, HEAVY), r.width - 0.1).move_to(r)
            labs.add(nm)
        ticks = VGroup()
        for T_, dx in ((912, 0), (1394, -0.45), (1538, 0.45)):
            ticks.add(VGroup(Line([tx(T_), y - 0.45, 0], [tx(T_), y + 0.45, 0], stroke_color=WHITE, stroke_width=3),
                             T(f"{T_:,} °C", 22, WHITE, BOLD).move_to([tx(T_) + dx, y - 0.75, 0])))
        ttl = T("Pure iron changes crystal structure as it heats", 32, WHITE, HEAVY).move_to(UP * 2.55)
        sub1 = T("ferrite", 24, GREY_A).next_to(bar[0], UP, buff=0.15)
        sub2 = T("austenite", 24, GREY_A).next_to(bar[1], UP, buff=0.15)
        ic1 = cube_cell("bcc", -0.4, 0.42, s=1.2, c=[tx(456), -2.0, 0])
        ic2 = cube_cell("fcc", -0.4, 0.42, s=1.2, c=[tx(1153), -2.0, 0])
        with self.say("poly") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(7, "Polymorphism")
            self.play(FadeIn(ttl), run_time=0.6)
            tt = t.duration
            self.play(GrowFromEdge(bar[0], LEFT), FadeIn(labs[0]), FadeIn(sub1), FadeIn(ic1), run_time=1.0)
            self.wait(rt(tt * 0.3 - 1.6, 0))
            self.play(GrowFromEdge(bar[1], LEFT), FadeIn(labs[1]), FadeIn(sub2), FadeIn(ticks[0]), FadeIn(ic2), run_time=1.0)
            self.wait(rt(tt * 0.2 - 1.0, 0))
            self.play(GrowFromEdge(bar[2], LEFT), FadeIn(labs[2]), FadeIn(ticks[1]), run_time=0.8)
            self.play(GrowFromEdge(bar[3], LEFT), FadeIn(labs[3]), FadeIn(ticks[2]), run_time=0.8)

        dens = VGroup(T("BCC: 68 % packed", 26, "#5DADE2", BOLD), T("→", 30, WHITE, HEAVY), T("FCC: 74 % packed", 26, "#E74C3C", BOLD),
                      T("=  ~1 % smaller volume", 26, GOLD, HEAVY)).arrange(RIGHT, buff=0.25).move_to(UP * 1.75)
        ar_ = Arrow(UP * 1.5 + RIGHT * tx(912), [tx(912), y + 0.45, 0], buff=0.05, color=GOLD, stroke_width=6)
        with self.say("poly2") as t:
            self.play(FadeIn(dens, shift=DOWN * 0.2), GrowArrow(ar_), run_time=1.0)
            self.play(Indicate(ticks[0], color=GOLD), run_time=1.0)

        # ---- 7. Miller indices --------------------------------------------------------------------------------------------------
        TH, PH, S, CC = 0.55, 0.38, 2.7, LEFT * 3.1 + DOWN * 0.25
        Pm = lambda p: proj(np.array(p, float) - 0.5, TH, PH, S, CC)[0]
        box = cube_cell("sc", TH, PH, s=S, c=CC, small=0.01)
        box = VGroup(*[m for m in box if isinstance(m, Line)])
        axes3 = VGroup(Arrow(Pm([0, 0, 0]), Pm([1.35, 0, 0]), buff=0, color=RED_M, stroke_width=4),
                       Arrow(Pm([0, 0, 0]), Pm([0, 1.45, 0]), buff=0, color=GREEN_M, stroke_width=4),
                       Arrow(Pm([0, 0, 0]), Pm([0, 0, 1.3]), buff=0, color=BLUE_M, stroke_width=4))
        axl = VGroup(MathTex("x", color=RED_M).next_to(axes3[0].get_end(), DOWN, buff=0.1),
                     MathTex("y", color=GREEN_M).next_to(axes3[1].get_end(), RIGHT, buff=0.1),
                     MathTex("z", color=BLUE_M).next_to(axes3[2].get_end(), LEFT, buff=0.1))
        dirs = [([1, 0, 0], "[100]"), ([1, 1, 0], "[110]"), ([1, 1, 1], "[111]")]
        dar = VGroup(*[Arrow(Pm([0, 0, 0]), Pm(v), buff=0, color=GOLD, stroke_width=7, max_tip_length_to_length_ratio=0.12) for v, _ in dirs])
        dlab = VGroup(*[MathTex(n, font_size=44, color=GOLD) for _, n in dirs]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.0 + UP * 0.3)
        dtxt = VGroup(T("edge", 26, GREY_A), T("face diagonal", 26, GREY_A), T("body diagonal", 26, GREY_A))
        for l_, tt_ in zip(dlab, dtxt):
            tt_.next_to(l_, RIGHT, buff=0.4)
        with self.say("miller") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(8, "Miller indices")
            self.play(Create(box), LaggedStart(*[GrowArrow(a_) for a_ in axes3], lag_ratio=0.2), FadeIn(axl), run_time=1.4)
            self.wait(rt(t.duration * 0.42 - 1.9, 0))
            for k in range(3):
                self.play(GrowArrow(dar[k]), FadeIn(dlab[k]), FadeIn(dtxt[k]), run_time=0.8)
                self.wait(rt(t.duration * 0.12 - 0.8, 0))

        planes = [([[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 0, 1]], "(100)", r"1,\ \infty,\ \infty \;\to\; 1,0,0"),
                  ([[1, 0, 0], [0, 1, 0], [0, 1, 1], [1, 0, 1]], "(110)", r"1,\ 1,\ \infty \;\to\; 1,1,0"),
                  ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], "(111)", r"1,\ 1,\ 1 \;\to\; 1,1,1")]
        pls = VGroup(*[Polygon(*[Pm(v) for v in vs], fill_color=GOLD, fill_opacity=0.45, stroke_color=GOLD, stroke_width=4) for vs, _, _ in planes])
        rule = VGroup(T("intercepts", 26, WHITE, BOLD), T("→ reciprocals", 26, WHITE, BOLD), T("→ (hkl)", 26, GOLD, BOLD)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.0 + UP * 1.9)
        prow = VGroup()
        for _, n, m in planes:
            prow.add(VGroup(MathTex(m, font_size=36), MathTex(n, font_size=44, color=GOLD)).arrange(RIGHT, buff=0.5))
        prow.arrange(DOWN, aligned_edge=RIGHT, buff=0.45).move_to(RIGHT * 3.0 + DOWN * 0.1)
        with self.say("miller2") as t:
            self.play(FadeOut(VGroup(dar, dlab, dtxt)), FadeIn(rule), run_time=0.6)
            self.wait(rt(t.duration * 0.22 - 0.6, 0))
            for k in range(3):
                self.play(FadeIn(pls[k]), FadeIn(prow[k], shift=RIGHT * 0.2), run_time=0.9)
                self.wait(rt(t.duration * 0.2 - 0.9, 0))
                if k < 2:
                    self.play(pls[k].animate.set_fill(opacity=0.08).set_stroke(opacity=0.3), run_time=0.3)

        # FCC with (111) plane highlighted
        def p111(P):
            return VGroup(Polygon(P([1, 0, 0]), P([0, 1, 0]), P([0, 0, 1]), fill_color=GOLD, fill_opacity=0.35, stroke_color=GOLD, stroke_width=4))

        f111 = cube_cell("fcc", TH, PH, s=S, c=CC, extra=p111)
        hi = VGroup(*[ball(Pm(v), 0.1 * S * 1.25, GOLD) for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5])])
        slip = VGroup(T("Metals slip on their densest planes", 30, WHITE, HEAVY),
                      T("FCC: {111} planes, <110> directions", 28, GOLD, BOLD),
                      T("= the close-packed layers we stacked", 26, GREY_A)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.0 + UP * 0.2)
        with self.say("miller3") as t:
            self.play(FadeOut(VGroup(rule, prow, pls, axes3, axl, box)), FadeIn(f111), run_time=0.8)
            self.play(FadeIn(slip[0]), run_time=0.6)
            self.wait(rt(t.duration * 0.3 - 1.4, 0))
            self.play(FadeIn(slip[1]), LaggedStart(*[FadeIn(h, scale=1.4) for h in hi], lag_ratio=0.15), run_time=1.2)
            self.play(FadeIn(slip[2]), run_time=0.6)

        # ---- 8. grains --------------------------------------------------------------------------------------------------------------
        P1, P2, P3, P4 = (-4.5, 2.2), (-1.2, 2.2), (1.8, 2.2), (4.5, 2.2)
        Q1, Q2, Q3, Q4, Q5 = (-4.5, 0.1), (-1.8, 0.4), (0.6, -0.2), (2.6, 0.6), (4.5, 0.0)
        R1, R2, R3, R4 = (-4.5, -2.2), (-2.4, -2.2), (1.4, -2.2), (4.5, -2.2)
        grains = [[P1, P2, Q2, Q1], [P2, P3, Q4, Q3, Q2], [P3, P4, Q5, Q4], [Q1, Q2, R2, R1], [Q2, Q3, R3, R2], [Q3, Q4, Q5, R4, R3]]
        angles = [0.1, 0.62, -0.35, 0.9, -0.15, 0.4]
        cols = ["#5DADE2", "#F5B041", "#58D68D", "#AF7AC5", "#EC7063", "#48C9B0"]

        def inside(p, poly):
            n = len(poly)
            s_ = None
            for k in range(n):
                a_, b_ = np.array(poly[k]), np.array(poly[(k + 1) % n])
                cr = (b_[0] - a_[0]) * (p[1] - a_[1]) - (b_[1] - a_[1]) * (p[0] - a_[0])
                if abs(cr) < 1e-9:
                    continue
                sg = cr > 0
                if s_ is None:
                    s_ = sg
                elif s_ != sg:
                    return False
            return True

        def shrink_poly(poly, f=0.12):
            c_ = np.mean(np.array(poly), axis=0)
            return [tuple(np.array(p) + (c_ - np.array(p)) / np.linalg.norm(c_ - np.array(p)) * f) for p in poly]

        gdots = VGroup()
        sp = 0.26
        for poly, ang, col in zip(grains, angles, cols):
            g_ = VGroup()
            c_ = np.mean(np.array(poly), axis=0)
            inner = shrink_poly(poly, 0.1)
            for i in range(-30, 31):
                for j in range(-30, 31):
                    v = np.array([i * sp, j * sp])
                    v = np.array([v[0] * np.cos(ang) - v[1] * np.sin(ang), v[0] * np.sin(ang) + v[1] * np.cos(ang)]) + c_
                    if inside(v, inner):
                        g_.add(Dot([v[0], v[1] - 0.1, 0], radius=0.07, color=col))
            gdots.add(g_)
        gb = VGroup(*[Polygon(*[[p[0], p[1] - 0.1, 0] for p in poly], stroke_color=WHITE, stroke_width=3, fill_opacity=0) for poly in grains])
        gl = T("grain boundaries", 28, WHITE, BOLD).move_to(DOWN * 2.62 + RIGHT * 0.2)
        with self.say("grains") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(9, "Grains")
            self.play(LaggedStart(*[FadeIn(g_, scale=0.6) for g_ in gdots], lag_ratio=0.35), run_time=rt(t.duration * 0.45, 2))
            self.play(Create(gb), FadeIn(gl), run_time=1.4)

        blade = VGroup(Polygon([-0.6, -1.9, 0], [0.6, -1.9, 0], [0.45, 1.5, 0], [0.1, 1.9, 0], [-0.35, 1.5, 0],
                               fill_color="#D5D8DC", fill_opacity=1, stroke_color=WHITE, stroke_width=3),
                       Rectangle(width=1.7, height=0.5, fill_color="#AEB6BF", fill_opacity=1, stroke_width=0).move_to([0, -2.1, 0]))
        blade.move_to(RIGHT * 3.6 + DOWN * 0.2)
        btxt = VGroup(T("Jet-engine turbine blade", 30, WHITE, HEAVY), T("one single crystal", 28, GOLD, BOLD),
                      T("nickel superalloy, no grain boundaries", 24, GREY_A), T("→ resists creep at high temperature", 24, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(LEFT * 2.4 + DOWN * 0.1)
        with self.say("grains2") as t:
            self.play(FadeOut(VGroup(gdots, gb, gl)), run_time=0.5)
            self.play(DrawBorderThenFill(blade), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in btxt], lag_ratio=0.4), run_time=rt(t.duration * 0.5, 1.5))

        # ---- 9. why it matters -----------------------------------------------------------------------------------------------------
        cols3 = VGroup()
        for name, col, lines in (("FCC", "#C0392B", ["ductile, even when very cold", "Cu, Al, Au, austenitic stainless"]),
                                 ("BCC", "#2E86C1", ["can turn brittle when cold", "ordinary (ferritic) steels"]),
                                 ("HCP", "#7D6608", ["few easy slip planes", "harder to form: Mg, Zn"])):
            cd = card(3.9, 3.6, col)
            hd = chip(name, col, 34, WHITE).move_to(cd.get_top() + DOWN * 0.55)
            body = VGroup(*[fitw(T(l_, 24, WHITE if k == 0 else GREY_A, BOLD if k == 0 else NORMAL), 3.5) for k, l_ in enumerate(lines)]).arrange(DOWN, buff=0.3)
            body.move_to(cd.get_center() + DOWN * 0.3)
            cols3.add(VGroup(cd, hd, body))
        cols3.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.15)
        ship = T("Liberty ships, WWII: some welded hulls cracked in two in icy water", 24, GOLD, BOLD).next_to(cols3, DOWN, buff=0.25)
        with self.say("why") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(10, "Why it matters")
            self.play(FadeIn(cols3[0], shift=UP * 0.2), run_time=0.7)
            self.wait(rt(t.duration * 0.2 - 0.7, 0))
            self.play(FadeIn(cols3[1], shift=UP * 0.2), run_time=0.7)
            self.play(FadeIn(ship), run_time=0.6)
            self.wait(rt(t.duration * 0.35 - 1.3, 0))
            self.play(FadeIn(cols3[2], shift=UP * 0.2), run_time=0.7)

        # ---- check yourself -------------------------------------------------------------------------------------------------------
        q = self.check_card("Chromium is BCC.  R = 0.125 nm,  A = 52.00 g/mol.\nFind its lattice parameter a and its density.").to_edge(UP, buff=0.35).shift(RIGHT * 0.3)
        crc = cube_cell("bcc", -0.4, 0.42, s=1.9, c=LEFT * 4.4 + DOWN * 0.9, hard=1.0)
        hints = VGroup(MathTex(r"a = \frac{4R}{\sqrt3}", font_size=44), MathTex(r"\rho = \frac{nA}{a^3 N_A}", font_size=44)).arrange(RIGHT, buff=1.0).move_to(RIGHT * 1.6 + DOWN * 0.5)
        pb = self.pause_badge().move_to(RIGHT * 1.4 + DOWN * 2.0)
        with self.say("check_q") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(11, "Check yourself")
            self.play(FadeIn(q, shift=DOWN * 0.2), FadeIn(crc), run_time=0.8)
            self.play(FadeIn(hints), run_time=0.6)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)

        a1 = MathTex(r"a = \frac{4 \times 0.125}{\sqrt3} = 0.289\ \text{nm}", font_size=42, color=GOLD).move_to(RIGHT * 1.6 + DOWN * 0.3)
        a2 = MathTex(r"\rho = \frac{2 \times 52.00}{(2.887\times10^{-8})^3 \times 6.022\times10^{23}} \approx 7.18\ \text{g/cm}^3", font_size=36).move_to(RIGHT * 1.3 + DOWN * 1.5)
        a3 = T("measured: 7.19 g/cm³", 28, GREEN_M, BOLD).move_to(RIGHT * 1.6 + DOWN * 2.4)
        with self.say("check_a") as t:
            self.play(FadeOut(VGroup(pb, hints)), run_time=0.4)
            self.play(Write(a1), run_time=1.2)
            self.wait(rt(t.duration * 0.3 - 1.6, 0))
            self.play(Write(a2), run_time=1.6)
            self.wait(rt(t.duration * 0.25 - 1.0, 0))
            self.play(FadeIn(a3), run_time=0.6)

        # ---- summary ---------------------------------------------------------------------------------------------------------------
        st = self.table(["structure", "CN", "APF", "touch along", "examples"],
                        [["BCC", "8", "0.68", "body diagonal: a = 4R/√3", "α-Fe, Cr, W"],
                         ["FCC", "12", "0.74", "face diagonal: a = 2√2 R", "Al, Cu, Ni, γ-Fe"],
                         ["HCP", "12", "0.74", "ABAB stacking", "Mg, Ti, Zn"]], [1.9, 1.2, 1.4, 4.6, 3.3], size=26).move_to(UP * 0.55)
        extra = VGroup(MathTex(r"\rho = \frac{nA}{a^3 N_A}", font_size=40), T("Miller indices: [uvw] directions, (hkl) planes", 26, GREY_A)).arrange(RIGHT, buff=0.8).next_to(st, DOWN, buff=0.45)
        with self.say("summary") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(12, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.15, 0.4))
            self.play(FadeIn(extra), run_time=0.8)

        def defect_icons():
            g = VGroup()
            # vacancy
            v = VGroup(*[Dot([i * 0.35, j * 0.35, 0], radius=0.11, color=WHITE) for i in range(4) for j in range(3) if not (i == 2 and j == 1)])
            v.add(Circle(0.11, stroke_color=GOLD, stroke_width=3).move_to([0.7, 0.35, 0]))
            # dislocation (extra half plane)
            dsl = VGroup(*[Dot([i * 0.35, j * 0.35, 0], radius=0.11, color=WHITE) for i in range(4) for j in range(3)])
            dsl.add(*[Dot([0.525, 0.35 * j + 0.35 * 1.5, 0], radius=0.11, color=GOLD) for j in (0, 1)])
            dsl.add(MathTex(r"\perp", color=GOLD, font_size=40).move_to([0.525, 0.15, 0]))
            # grain boundary
            gbd = VGroup(*[Dot([i * 0.3, j * 0.3, 0], radius=0.09, color=WHITE) for i in range(2) for j in range(4)],
                         *[Dot(np.array([0.95, 0.2, 0]) + 0.3 * np.array([np.cos(0.5) * i - np.sin(0.5) * j, np.sin(0.5) * i + np.cos(0.5) * j, 0]), radius=0.09, color=GOLD) for i in range(2) for j in range(3)])
            for m_, n_ in ((v, "vacancies"), (dsl, "dislocations"), (gbd, "grain boundaries")):
                g.add(VGroup(m_, T(n_, 22, GREY_A, BOLD)).arrange(DOWN, buff=0.25))
            return g.arrange(RIGHT, buff=1.0)

        nc = self.next_card(defect_icons())
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

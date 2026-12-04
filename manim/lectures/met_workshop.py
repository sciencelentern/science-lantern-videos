"""Step-by-step 'workshop' sub-lectures for the Metallurgy series (worked examples, slower pace).

Each workshop: title -> idea with pictures -> a 4-step method -> several worked examples, one step per
screen -> 'your turn' exercise with a pause -> summary. Narration is slower than the main lectures.
"""
from met_kit import *
from kokoro_service import KokoroService

C_CORNER, C_FACE, C_INSIDE, C_EDGE = "#AEB6BF", "#F5B041", "#EC7063", "#58D68D"

WORKSHOPS = {
    2: [("A", "Counting atoms in a unit cell"), ("B", "Relating a and R"), ("C", "Coordination & packing factor"),
        ("D", "Density calculations"), ("E", "Miller indices step by step"), ("F", "Linear & planar density")],
    3: [("A", "Vacancy calculations"), ("B", "Composition: wt% and at%"), ("C", "Grain size & Burgers vector")],
    4: [("A", "Fick's first law & the Arrhenius law"), ("B", "Fick's second law & the erf table")],
    5: [("A", "Stress, strain, Hooke & Poisson"), ("B", "Reading a stress-strain curve")],
    6: [("A", "Schmid's law & resolved shear stress"), ("B", "Hall-Petch & cold work")],
    7: [("A", "Tie lines & the lever rule"), ("B", "Eutectic calculations")],
    8: [("A", "The lever rule in steels"), ("B", "Micrographs & steel names")],
    9: [("A", "Heat-treatment temperatures"), ("B", "Tempering & Ms calculations")],
    10: [("A", "Nucleation calculations"), ("B", "Avrami & TTT paths")],
    11: [("A", "Fracture toughness calculations"), ("B", "Fatigue & creep calculations")],
    12: [("A", "Cell potentials & galvanic series"), ("B", "Corrosion rates & Faraday's law")],
}


def proj(p, th, ph, s, c):
    """Orthographic view of model point p (z up). Returns (screen point, depth); larger depth = further away."""
    x, y, z = p
    xr = x * np.cos(th) - y * np.sin(th)
    yr = x * np.sin(th) + y * np.cos(th)
    return np.array(c, float) + s * np.array([xr, z * np.cos(ph) + yr * np.sin(ph), 0.0]), yr * np.cos(ph) - z * np.sin(ph)


def ball(pt, r, color):
    b = Circle(r, fill_color=color, fill_opacity=1, stroke_color=interpolate_color(ManimColor(color), BLACK, 0.55), stroke_width=1.5).move_to(pt)
    hl = Circle(r * 0.32, fill_color=WHITE, fill_opacity=0.45, stroke_width=0).move_to(pt + np.array([-0.33 * r, 0.33 * r, 0]))
    return VGroup(b, hl)


UNIT_V = [np.array([i, j, k], float) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
UNIT_E = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
CORNERS = [v.copy() for v in UNIT_V]
FACES = [np.array(f, float) for f in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5))]
EDGES = [(UNIT_V[a] + UNIT_V[b]) / 2 for a, b in UNIT_E]
CENTRE = [np.array([0.5, 0.5, 0.5])]


def cube_lines(o, th, ph, s, c, color=GREY_B, width=3, dim_back=True, center=(0.5, 0.5, 0.5)):
    """Wire cube with min corner o (model coords). center: model point mapped to screen point c."""
    o = np.array(o, float)
    cc = np.array(center, float)
    g = VGroup()
    for a_, b_ in UNIT_E:
        pa, da = proj(o + UNIT_V[a_] - cc, th, ph, s, c)
        pb, db = proj(o + UNIT_V[b_] - cc, th, ph, s, c)
        back = dim_back and (da + db) / 2 > 0.3
        g.add(Line(pa, pb, stroke_color=color, stroke_width=width * (0.7 if back else 1), stroke_opacity=0.45 if back else 0.95))
    return g


def cell(sites, th, ph, s=2.6, c=ORIGIN, edges=True, center=(0.5, 0.5, 0.5)):
    """sites: list of (fractional point, color, radius in cell units). Depth-sorted reduced-sphere cell."""
    cc = np.array(center, float)
    g = VGroup()
    if edges:
        g.add(cube_lines((0, 0, 0), th, ph, s, c, center=center))
    items = []
    for p, col, r in sites:
        pt, d = proj(np.array(p, float) - cc, th, ph, s, c)
        items.append((d, ball(pt, r * s, col)))
    for d, b in sorted(items, key=lambda x: -x[0]):
        g.add(b)
    return g


def screen(p, th, ph, s, c, center=(0.5, 0.5, 0.5)):
    return proj(np.array(p, float) - np.array(center, float), th, ph, s, c)[0]


class Workshop(MetLecture):
    LETTER = "A"
    SPEED = 0.92            # slower narration than the main lectures

    def setup_lecture(self):
        super().setup_lecture()
        self.set_speech_service(KokoroService(voice=self.VOICE, speed=self.SPEED))

    def title_card(self):
        kick = T(SERIES.upper(), 26, GREY_B, BOLD)
        num = VGroup(chip(f"LECTURE {self.NUM:02d}", GOLD, 26), chip(f"WORKSHOP {self.NUM}{self.LETTER}", "#5DADE2", 26)).arrange(RIGHT, buff=0.25)
        title = fitw(T(self.TITLE, 66, WHITE, HEAVY), 12.5)
        sub = T(self.SUBTITLE, 30, GOLD, BOLD)
        return VGroup(kick, num, title, sub).arrange(DOWN, buff=0.35).move_to(UP * 0.2)

    def workshop_map(self):
        rows = VGroup()
        for L, name in WORKSHOPS[self.NUM]:
            cur = L == self.LETTER
            bg = RoundedRectangle(width=7.6, height=0.62, corner_radius=0.12, fill_color=GOLD if cur else PANEL, fill_opacity=1,
                                  stroke_color=GOLD, stroke_width=2 if cur else 1)
            t = VGroup(T(f"{self.NUM}{L}", 26, BLACK if cur else GOLD, HEAVY), T(name, 26, BLACK if cur else WHITE, BOLD)).arrange(RIGHT, buff=0.35)
            t.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.3)
            rows.add(VGroup(bg, t))
        rows.arrange(DOWN, buff=0.14)
        head = T(f"Lecture {self.NUM:02d} workshops: step by step, with worked examples", 28, GOLD, HEAVY)
        return VGroup(head, rows).arrange(DOWN, buff=0.35).move_to(DOWN * 0.1)

    def at(self, tr, frac):
        """Wait until a fraction of the current voiceover has elapsed."""
        t = tr.start_t + tr.duration * frac - self.renderer.time
        if t > 0.05:
            self.wait(t)

    # ---- step board (right half) -----------------------------------------------------------------------
    def step_row(self, k, text, y, x0=0.4, size=26, color=WHITE, w=6.6):
        c_ = chip(f"STEP {k}", "#5DADE2", 20)
        t = T(text, size, color, BOLD)
        row = VGroup(c_, t).arrange(RIGHT, buff=0.25)
        fitw(row, w)
        return row.move_to([x0 + row.width / 2, y, 0])

    def ex_head(self, label, text, x0=0.4, y=2.55, w=6.6):
        g = VGroup(chip(label, GOLD, 22), T(text, 30, WHITE, HEAVY)).arrange(RIGHT, buff=0.25)
        fitw(g, w)
        return g.move_to([x0 + g.width / 2, y, 0])

    def result_box(self, tex, y=-2.2, x=3.6, size=46):
        m = MathTex(tex, font_size=size, color=GOLD)
        box = SurroundingRectangle(m, color=GOLD, buff=0.18, stroke_width=3, corner_radius=0.1)
        return VGroup(box, m).move_to([x, y, 0])

    def math_lines(self, texs, x0=0.4, top=1.9, buff=0.3, size=40, w=6.5, color=WHITE):
        """Left-aligned stack of MathTex lines, spaced by their real height."""
        g = VGroup()
        y = top
        for tx in texs:
            m = MathTex(tx, font_size=size, color=color)
            fitw(m, w)
            m.move_to([x0 + m.width / 2, y - m.height / 2, 0])
            y -= m.height + buff
            g.add(m)
        return g

    def given(self, rows, x0=-6.7, top=2.15, size=24):
        """'GIVEN' panel for the left column: rows of plain text."""
        g = VGroup(chip("GIVEN", "#58D68D", 20), *[T(r, size, WHITE, BOLD) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        fitw(g, 3.6)
        return g.move_to([x0 + g.width / 2, top - g.height / 2, 0])

    def method_card(self, steps, title="The method"):
        head = T(title, 28, GOLD, HEAVY)
        rows = VGroup(*[VGroup(chip(str(i + 1), "#5DADE2", 22), T(s_, 26, WHITE, BOLD)).arrange(RIGHT, buff=0.25) for i, s_ in enumerate(steps)])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        g = VGroup(head, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        bg = card(g.width + 0.7, g.height + 0.6, GOLD)
        return VGroup(bg, g.move_to(bg))

    def your_turn(self, text):
        head = chip("YOUR TURN", GOLD, 26)
        q = T(text, 28, WHITE, BOLD)
        fitw(q, 12.0)
        return VGroup(head, q).arrange(DOWN, buff=0.3)

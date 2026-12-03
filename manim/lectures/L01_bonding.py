"""Metallurgy & Materials Science, Lecture 01: Atoms & Bonding (16:9, narrated).

    cd manim/lectures
    manim L01_bonding.py L01Bonding
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-01_atoms-and-bonding_EN_16x9.mp4 \
        --clips media/videos/L01_bonding/1080p30/L01Bonding.mp4 --srt media/videos/L01_bonding/1080p30/L01Bonding.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
from met_kit import *

ION_P = "#A569BD"    # Na+
ION_N = "#48C9B0"    # Cl-
ELEC = "#5DADE2"
CORE = "#F5B041"

N = {
    "intro": "Why can you bend a paper clip back and forth, while a ceramic mug shatters when it falls? Why does a metal spoon "
             "shine, and carry heat and electricity so well? The answers start at the smallest scale: in how atoms hold on to "
             "each other. Welcome to lecture one of Metallurgy and Materials Science: atoms and bonding.",
    "roadmap": "This is the first of twelve lectures. We'll go from atoms, to crystals and defects, to how metals deform, get "
               "stronger, transform, and finally fail. Each lecture builds on the one before, and today's idea, the chemical "
               "bond, is the foundation for all of them.",
    "objectives": "By the end of this lecture, you should be able to describe the three primary bonds: ionic, covalent and "
                  "metallic. Read a bond energy curve. And use it to explain why some materials melt at higher temperatures, "
                  "are stiffer, or expand less when heated.",
    "classes": "Engineers group solid materials into a few families. Metals, like steel, aluminium and copper. Ceramics, like "
               "alumina, glass and concrete. Polymers, like polyethylene and nylon. And composites, which combine them, like "
               "carbon fibre in epoxy. Each family has a typical personality: metals are strong, ductile and conductive. "
               "Ceramics are hard and heat resistant, but brittle. Polymers are light and flexible, but soft. Much of that "
               "personality comes from the type of bonding.",
    "atom": "Start with one atom: a small, dense nucleus of protons and neutrons, surrounded by electrons arranged in shells. "
            "The inner electrons are held tightly. The outermost ones, the valence electrons, are the ones that take part in "
            "bonding. Sodium, for example, has eleven electrons: two, eight, and just one valence electron, loosely held.",
    "table": "In the periodic table, about four out of five elements are metals. They sit on the left and in the middle, and "
             "they give up their valence electrons easily. Non-metals, on the right, tend to accept or share electrons. "
             "This tendency to attract electrons is called electronegativity, and the difference between two atoms decides "
             "which kind of bond they form.",
    "curve": "Why do atoms bond at all? Bring two atoms together. Far apart, they barely interact. As they get closer, an "
             "attractive force pulls them in, and the energy goes down. But if they get too close, their electron clouds "
             "overlap, and a strong repulsion pushes them apart. Add the two together, and the net energy has a minimum.",
    "curve2": "That minimum sits at the equilibrium spacing, r zero, typically a few tenths of a nanometre. There, the "
              "attractive and repulsive forces exactly cancel. The depth of the well, E zero, is the bond energy: the energy "
              "needed to pull the atoms completely apart. Keep this curve in mind. We'll come back to it at the end.",
    "ionic": "Now, the three primary bonds. First, the ionic bond. Sodium gives its single valence electron to chlorine. "
             "Sodium becomes a positive ion, chlorine a negative ion, and the two attract each other by simple "
             "electrostatics: Coulomb's law.",
    "ionic2": "In solid sodium chloride, each ion is surrounded by ions of the opposite charge. The bond is strong and "
              "non-directional, but every ion must keep the right neighbours. Shift one plane of ions by a single spacing, "
              "and like charges suddenly face each other. They repel, and the crystal splits. That's why ionic solids are "
              "hard but brittle. And with no free electrons, they are electrical insulators.",
    "covalent": "Second, the covalent bond. Here, atoms share electrons rather than give them away. Each shared pair forms a "
                "bond between two specific atoms, so covalent bonds are directional. In silicon and in diamond, every atom "
                "bonds to four neighbours, at fixed angles of one hundred and nine point five degrees, building a rigid, "
                "three-dimensional network.",
    "covalent2": "Bending or breaking those bonds costs a lot of energy. So covalent solids, like diamond and silicon carbide, "
                 "are extremely hard, with very high melting points. But their bonds can't rearrange easily, so they are "
                 "brittle too.",
    "metallic": "Third, the metallic bond: the hero of this course. In a metal, each atom releases its valence electrons into a "
                "shared sea of electrons that belongs to the whole crystal. What's left are positive ion cores, sitting in a "
                "regular array, held together by the negative electron sea around them.",
    "metal_cond": "Those free electrons explain a lot. Apply a voltage, and they drift through the crystal: metals conduct "
                  "electricity, and, for the same reason, heat. Light hitting the surface is absorbed and re-emitted by the "
                  "free electrons, which is why metals reflect light and shine.",
    "metal_duct": "And here's the key for metallurgy. The metallic bond is non-directional. If one plane of atoms slides over "
                  "another, every ion core is still surrounded by the electron sea, so the bonds simply re-form. Nothing has "
                  "to repel. The metal deforms instead of breaking. That's ductility. In lecture three, we'll see exactly how "
                  "it happens, through dislocations.",
    "secondary": "Finally, there are much weaker secondary bonds: van der Waals forces and hydrogen bonds, caused by small, "
                 "uneven charge distributions. They are roughly ten to a hundred times weaker than primary bonds. They hold "
                 "polymer chains to each other, and water molecules together in ice. That's why many polymers soften at "
                 "modest temperatures: heating only has to overcome the weak bonds between chains, not the strong ones "
                 "along them.",
    "mixed": "Real materials often mix bond types. Most ceramics are partly ionic and partly covalent. Polymers are covalent "
             "along each chain, with secondary bonds between chains. Intermetallic compounds sit between metallic and ionic. "
             "But the three ideal types give us the right intuition.",
    "tm": "Now, back to the bond energy curve, because it predicts properties. A deeper well means more energy is needed to "
          "separate the atoms, so the deeper the well, the higher the melting point. Mercury, with a shallow well, is liquid at "
          "room temperature. Tungsten, with a very deep one, melts at over three thousand four hundred degrees Celsius.",
    "stiff": "Stiffness comes from the shape of the well near its bottom. Stretching a bond means climbing the walls of the "
             "well. A narrow, steep well resists that strongly, like a stiff spring, and gives a high elastic modulus. "
             "A wide, shallow well behaves like a soft spring, and gives a low one.",
    "alpha": "And thermal expansion comes from the asymmetry of the well. As the temperature rises, the atoms vibrate with "
             "more energy. Because the well is steeper on the inside than on the outside, the average spacing drifts outward, "
             "and the material expands. Deep, nearly symmetric wells expand less.",
    "data": "Look at real data for four metals: aluminium, copper, iron and tungsten. As the melting point rises, the elastic "
            "modulus rises with it, from about seventy to over four hundred gigapascals, and the thermal expansion "
            "coefficient falls, from about twenty-three to four and a half parts per million per kelvin. One curve, three "
            "properties.",
    "check_q": "Time to check yourself. Using this table: which metal would you choose for a lamp filament that glows at "
               "about two and a half thousand degrees Celsius? And which one expands the most when heated? Pause the video, "
               "and think.",
    "check_a": "For the filament, tungsten: it's the only one still solid at that temperature. And the one that expands most "
               "is aluminium. A one metre aluminium bar heated by one hundred kelvin grows by about two point three "
               "millimetres. A tungsten bar, by less than half a millimetre.",
    "summary": "Let's summarise. Ionic bonds: electrons transferred, non-directional, hard, brittle and insulating. Covalent "
               "bonds: electrons shared, directional, very hard, high melting and brittle. Metallic bonds: electrons "
               "delocalised, non-directional, ductile, conductive and shiny. Secondary bonds are weak, but they control many "
               "polymer properties. And the bond energy curve links bonding to melting point, stiffness and thermal expansion.",
    "next": "Atoms don't just bond in pairs: they stack into crystals. In lecture two, we'll build the crystal structures that "
            "most metals adopt, body-centred cubic, face-centred cubic and hexagonal close-packed, and see why that choice "
            "matters so much. This is The Science Lantern.",
}
CAPS = {
    "curve2": "That minimum sits at the equilibrium spacing r₀, a few tenths of a nm. There, attraction and repulsion cancel. "
              "The depth of the well, E₀, is the bond energy: the energy needed to pull the atoms apart. Keep this curve in mind.",
    "covalent": "Second, the covalent bond: atoms share electrons. Each shared pair links two specific atoms, so covalent bonds "
                "are directional. In silicon and diamond, every atom bonds to four neighbours at 109.5°, a rigid 3D network.",
    "tm": "Back to the bond energy curve: it predicts properties. A deeper well means more energy to separate the atoms, so "
          "a higher melting point. Mercury, with a shallow well, is liquid at room temperature. Tungsten melts above 3,400 °C.",
    "data": "Real data for aluminium, copper, iron and tungsten. As the melting point rises, the elastic modulus rises from "
            "~70 to over 400 GPa, and the thermal expansion coefficient falls from ~23 to 4.5 ppm/K. One curve, three properties.",
    "check_q": "Check yourself. Using this table: which metal would you choose for a lamp filament glowing at ~2,500 °C? "
               "And which one expands the most when heated? Pause the video, and think.",
    "check_a": "Filament: tungsten, the only one still solid at that temperature. Most expansion: aluminium. A 1 m aluminium bar "
               "heated by 100 K grows by ~2.3 mm. A tungsten bar, by less than 0.5 mm.",
}


# ---- drawings -------------------------------------------------------------------------------------------------
def bohr(Z_label, shells, center, radii=(0.42, 0.78, 1.14), nuc_r=0.24, highlight_last=True, e_r=0.07):
    c = np.array(center, float)
    g = VGroup()
    nuc = VGroup(Circle(nuc_r, fill_color=RED_M, fill_opacity=1, stroke_width=0).move_to(c), T(Z_label, 18, WHITE, HEAVY).move_to(c))
    rings = VGroup(*[Circle(radii[i], stroke_color=GREY_C, stroke_width=2).move_to(c) for i in range(len(shells))])
    es = VGroup()
    for i, n in enumerate(shells):
        for k in range(n):
            a = TAU * k / n + 0.35 * i
            col = GOLD if (highlight_last and i == len(shells) - 1) else ELEC
            es.add(Dot(c + radii[i] * np.array([np.cos(a), np.sin(a), 0]), radius=e_r, color=col))
    g.add(rings, nuc, es)
    g.rings, g.nuc, g.es = rings, nuc, es
    return g


def ion(r, color, sign, center=ORIGIN, size=26):
    c = Circle(r, fill_color=color, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(center)
    return VGroup(c, T(sign, size, BLACK, HEAVY).move_to(center))


def lj(r, depth=1.0, r0=1.0):
    return depth * ((r0 / r) ** 12 - 2 * (r0 / r) ** 6)


def spring(start, end, coils=8, amp=0.18, color=WHITE, width=4):
    s, e = np.array(start, float), np.array(end, float)
    d = e - s
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0], 0])
    pts = [s, s + u * 0.15 * L]
    for k in range(coils * 2):
        f = 0.15 + 0.7 * (k + 0.5) / (coils * 2)
        pts.append(s + u * f * L + n * amp * (1 if k % 2 == 0 else -1))
    pts += [s + u * 0.85 * L, e]
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)


PT = [
    ["H", None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, "He"],
    ["Li", "Be", None, None, None, None, None, None, None, None, None, None, "B", "C", "N", "O", "F", "Ne"],
    ["Na", "Mg", None, None, None, None, None, None, None, None, None, None, "Al", "Si", "P", "S", "Cl", "Ar"],
    "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split(),
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe".split(),
    "Cs Ba La Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn".split(),
    "Fr Ra Ac Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split(),
]
NONMETAL = set("H He C N O F Ne P S Cl Ar Se Br Kr I Xe Rn".split())
METALLOID = set("B Si Ge As Sb Te At".split())
SUPERHEAVY = set("Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split())
C_METAL, C_SEMI, C_NON, C_SH = "#2E86C1", "#7D6608", "#B03A2E", "#2C3340"


def periodic_table(w=0.64, h=0.52, center=ORIGIN):
    cells = VGroup()
    cells.by = {}
    for p, row in enumerate(PT):
        for gidx, sym in enumerate(row):
            if sym is None:
                continue
            col = C_NON if sym in NONMETAL else C_SEMI if sym in METALLOID else C_SH if sym in SUPERHEAVY else C_METAL
            r = Rectangle(width=w * 0.94, height=h * 0.92, fill_color=col, fill_opacity=0.85, stroke_width=0).move_to([gidx * w, -p * h, 0])
            t = T(sym, 17, WHITE, BOLD).move_to(r)
            cell = VGroup(r, t)
            cells.add(cell)
            cells.by[sym] = cell
    cells.move_to(center)
    return cells


def honeycomb(center, a=0.55, nx=6, ny=4, color=GREY_A):
    c = np.array(center, float)
    atoms, bonds = VGroup(), VGroup()
    pts = []
    for j in range(ny):
        for i in range(nx):
            x = i * a * np.sqrt(3) + (j % 2) * a * np.sqrt(3) / 2
            y = j * 1.5 * a
            pts.append(np.array([x, y, 0]))
            pts.append(np.array([x, y + a, 0]))
    pts = np.array(pts)
    pts -= pts.mean(axis=0)
    pts += c
    for i in range(len(pts)):
        for k in range(i + 1, len(pts)):
            if abs(np.linalg.norm(pts[i] - pts[k]) - a) < 1e-3:
                bonds.add(Line(pts[i], pts[k], stroke_color=color, stroke_width=4))
    for p in pts:
        atoms.add(Dot(p, radius=0.12, color=WHITE))
    return VGroup(bonds, atoms)


class L01Bonding(MetLecture):
    NUM, TITLE, SUBTITLE = 1, "Atoms & Bonding", "why metals behave like metals"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018)",
               "M.F. Ashby & D.R.H. Jones, Engineering Materials 1, 5th ed., Butterworth-Heinemann (2019)",
               "D.R. Askeland & W.J. Wright, The Science and Engineering of Materials, 7th ed., Cengage (2016)",
               "Property data: CRC Handbook of Chemistry and Physics, 97th ed. (2016); ASM Handbook Vol. 2 (1990)"]

    def construct(self):
        self.setup_lecture()

        # ---- intro: bend vs shatter -------------------------------------------------------------------------
        bar = RoundedRectangle(width=4.0, height=0.32, corner_radius=0.16, fill_color="#AEB6BF", fill_opacity=1, stroke_width=0).move_to(LEFT * 3.4 + UP * 0.6)
        bent = Arc(radius=1.6, start_angle=PI * 0.15, angle=PI * 0.7, stroke_color="#AEB6BF", stroke_width=22).move_to(LEFT * 3.4 + UP * 0.9)
        plate = RoundedRectangle(width=4.0, height=0.5, corner_radius=0.08, fill_color="#F0E6D2", fill_opacity=1, stroke_width=0).move_to(RIGHT * 3.4 + UP * 0.6)
        pieces = VGroup(*[Polygon(*pts, fill_color="#F0E6D2", fill_opacity=1, stroke_width=0) for pts in (
            [[1.4, 0.85, 0], [2.6, 0.85, 0], [2.4, 0.35, 0], [1.4, 0.35, 0]],
            [[2.6, 0.85, 0], [3.7, 0.85, 0], [3.9, 0.35, 0], [2.4, 0.35, 0]],
            [[3.7, 0.85, 0], [5.4, 0.85, 0], [5.4, 0.35, 0], [3.9, 0.35, 0]])])
        l_metal = T("metal: bends", 30, GOLD, BOLD).move_to(LEFT * 3.4 + DOWN * 1.2)
        l_cer = T("ceramic: shatters", 30, RED_M, BOLD).move_to(RIGHT * 3.4 + DOWN * 1.2)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(FadeIn(bar), FadeIn(plate), run_time=0.6)
            self.play(Transform(bar, bent), FadeIn(l_metal), run_time=1.4)
            self.play(FadeOut(plate), FadeIn(pieces), run_time=0.2)
            self.play(pieces[0].animate.shift(LEFT * 0.4 + DOWN * 0.5).rotate(0.3), pieces[2].animate.shift(RIGHT * 0.4 + DOWN * 0.6).rotate(-0.4),
                      pieces[1].animate.shift(DOWN * 0.9).rotate(0.2), FadeIn(l_cer), run_time=0.8)
            self.wait(rt(t.duration * 0.55 - 3.0, 0))
            self.play(FadeOut(VGroup(bar, pieces, l_metal, l_cer)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.5))
            self.play(Indicate(rm[1][0], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["describe ionic, covalent and metallic bonds",
                              "read a bond energy curve",
                              "link bonding to melting point, stiffness and thermal expansion"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. material classes ----------------------------------------------------------------------------------
        def icon_metal(c):
            g = VGroup(RoundedRectangle(width=1.7, height=1.2, corner_radius=0.1, fill_color=ELEC, fill_opacity=0.25, stroke_width=0).move_to(c))
            for i in range(4):
                for j in range(3):
                    g.add(Circle(0.13, fill_color=CORE, fill_opacity=1, stroke_width=0).move_to(c + np.array([-0.6 + 0.4 * i, -0.35 + 0.35 * j, 0])))
            return g

        def icon_ceramic(c):
            g = VGroup()
            for i in range(4):
                for j in range(3):
                    big = (i + j) % 2 == 0
                    g.add(Circle(0.17 if big else 0.1, fill_color=ION_N if big else ION_P, fill_opacity=1, stroke_width=0).move_to(c + np.array([-0.6 + 0.4 * i, -0.35 + 0.35 * j, 0])))
            return g

        def icon_polymer(c):
            g = VGroup()
            for k in range(3):
                g.add(FunctionGraph(lambda x, k=k: 0.12 * np.sin(5 * x + k), x_range=[-0.85, 0.85], color=GREEN_M, stroke_width=5).move_to(c + UP * (0.35 * (k - 1))))
            return g

        def icon_comp(c):
            g = VGroup(RoundedRectangle(width=1.7, height=1.2, corner_radius=0.1, fill_color="#7E5109", fill_opacity=0.6, stroke_width=0).move_to(c))
            for k in range(5):
                g.add(Line(c + np.array([-0.8, -0.45 + 0.225 * k, 0]), c + np.array([0.8, -0.45 + 0.225 * k, 0]), stroke_color="#212F3D", stroke_width=6))
            return g

        fams = [("Metals", GOLD, icon_metal, ["steel, Al, Cu", "strong, ductile", "conduct electricity"]),
                ("Ceramics", ION_N, icon_ceramic, ["alumina, glass", "hard, heat resistant", "brittle"]),
                ("Polymers", GREEN_M, icon_polymer, ["polyethylene, nylon", "light, flexible", "soft"]),
                ("Composites", "#E59866", icon_comp, ["carbon fibre / epoxy", "combine families", "tailored"])]
        cards = VGroup()
        for i, (name, col, icon, traits) in enumerate(fams):
            cx = -4.95 + 3.3 * i
            cd = card(3.05, 4.5, col).move_to([cx, 0.05, 0])
            ic = icon(np.array([cx, 1.35, 0]))
            nm = T(name, 32, col, HEAVY).move_to([cx, 0.25, 0])
            tr = VGroup(*[fitw(T(s, 22, GREY_A), 2.75) for s in traits]).arrange(DOWN, buff=0.18).move_to([cx, -1.15, 0])
            cards.add(VGroup(cd, ic, nm, tr))
        with self.say("classes") as t:
            self.play(FadeOut(ob), run_time=0.5)
            self.set_chapter(1, "Materials & atoms")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.5), run_time=rt(t.duration * 0.55))
            self.wait(rt(t.duration * 0.3, 0))
            self.play(*[c[0].animate.set_stroke(GOLD, 6) for c in cards], run_time=0.8)

        # ---- atom ---------------------------------------------------------------------------------------------------------
        na = bohr("11+", [2, 8, 1], LEFT * 4.0 + DOWN * 0.05, radii=(0.6, 1.25, 1.95), nuc_r=0.36)
        val = na.es[-1]
        val_l = T("valence electron", 26, GOLD, BOLD).next_to(val, RIGHT, buff=0.3)
        info = VGroup(T("Sodium (Na)", 40, WHITE, HEAVY), T("11 electrons:  2 · 8 · 1", 30, GREY_A, BOLD),
                      T("inner shells: tightly held", 26, ELEC), T("outer electron: loosely held,", 26, GOLD),
                      T("takes part in bonding", 26, GOLD), T("(simplified shell picture)", 20, GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        info.shift(RIGHT * (1.4 - info.get_left()[0]))
        with self.say("atom") as t:
            self.play(FadeOut(cards), run_time=0.5)
            self.play(GrowFromCenter(na.nuc), Create(na.rings), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(e, scale=0.5) for e in na.es[:-1]], lag_ratio=0.08), FadeIn(info[0]), FadeIn(info[2]), run_time=1.6)
            self.wait(rt(t.duration * 0.35 - 3.0, 0))
            self.play(FadeIn(val, scale=0.5), FadeIn(val_l), FadeIn(info[3]), FadeIn(info[4]), run_time=0.9)
            self.play(Indicate(val, color=GOLD, scale_factor=2.0), FadeIn(info[1]), FadeIn(info[5]), run_time=1.2)

        pt = periodic_table(center=UP * 0.75)
        lg = VGroup(*[VGroup(Square(0.3, fill_color=c, fill_opacity=0.9, stroke_width=0), T(n, 22, WHITE, BOLD)).arrange(RIGHT, buff=0.15)
                      for c, n in ((C_METAL, "metals"), (C_SEMI, "metalloids"), (C_NON, "non-metals"))]).arrange(RIGHT, buff=0.6)
        en = Arrow(LEFT * 3.0, RIGHT * 3.0, buff=0, color=GOLD, stroke_width=5)
        en_l = T("electronegativity increases", 24, GOLD, BOLD).next_to(en, UP, buff=0.1)
        low = VGroup(en_l, en).next_to(pt, DOWN, buff=0.25)
        lg.next_to(low, DOWN, buff=0.2)
        with self.say("table") as t:
            self.play(FadeOut(VGroup(na, val_l, info)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c) for c in pt], lag_ratio=0.005), run_time=1.6)
            self.play(FadeIn(lg), run_time=0.5)
            self.wait(rt(t.duration * 0.45 - 2.6, 0))
            self.play(GrowArrow(en), FadeIn(en_l), run_time=0.8)
            self.play(*[Indicate(pt.by[s], color=WHITE, scale_factor=1.4) for s in ("Na", "Cl")], run_time=1.2)

        # ---- 2. bond energy curve ----------------------------------------------------------------------------------
        ax = Axes(x_range=[0.6, 3.0, 0.5], y_range=[-2.2, 2.2, 1], x_length=6.6, y_length=5.2, tips=True,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to(LEFT * 2.9 + DOWN * 0.05)
        xl = T("distance r", 22, GREY_B).next_to(ax.x_axis.get_end(), UP, buff=0.15).shift(LEFT * 0.5)
        yl = T("energy", 22, GREY_B).next_to(ax.y_axis, UP, buff=0.05)
        attr = ax.plot(lambda r: -2 / r ** 6, x_range=[0.98, 3.0, 0.01], color=BLUE_M, stroke_width=4)
        rep = ax.plot(lambda r: 1 / r ** 12, x_range=[0.95, 3.0, 0.01], color=RED_M, stroke_width=4)
        net = ax.plot(lj, x_range=[0.86, 3.0, 0.01], color=GOLD, stroke_width=6)
        la = T("attraction", 24, BLUE_M, BOLD).next_to(ax.c2p(1.12, -1.9), RIGHT, buff=0.2)
        lr = T("repulsion", 24, RED_M, BOLD).next_to(ax.c2p(1.02, 0.8), RIGHT, buff=0.2)
        ln = T("net energy", 24, GOLD, BOLD).next_to(ax.c2p(1.9, 0.05), UP, buff=0.1)
        rr = ValueTracker(2.8)
        A0 = np.array([2.4, 1.6, 0])
        atoms = always_redraw(lambda: VGroup(Circle(0.32, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(A0),
                                             Circle(0.32, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(A0 + RIGHT * 1.45 * rr.get_value())))
        dot = always_redraw(lambda: Dot(ax.c2p(rr.get_value(), lj(rr.get_value())), radius=0.1, color=WHITE))
        with self.say("curve") as t:
            self.play(FadeOut(VGroup(pt, lg, low)), run_time=0.5)
            self.set_chapter(2, "Why atoms bond")
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(atoms), run_time=0.8)
            self.play(Create(attr), FadeIn(la), run_time=rt(t.duration * 0.2))
            self.play(Create(rep), FadeIn(lr), run_time=rt(t.duration * 0.2))
            self.play(Create(net), FadeIn(ln), run_time=1.0)
            self.add(dot)
            self.play(rr.animate.set_value(0.9), run_time=rt(t.duration * 0.25), rate_func=smooth)

        r0l = DashedLine(ax.c2p(1.0, 0), ax.c2p(1.0, -1.0), color=WHITE, dash_length=0.08)
        r0t = MathTex("r_0", font_size=40).next_to(ax.c2p(1.0, 0), UP, buff=0.1)
        e0a = DoubleArrow(ax.c2p(1.35, 0), ax.c2p(1.35, -1.0), buff=0, color=GOLD, stroke_width=4, tip_length=0.2)
        e0t = VGroup(MathTex("E_0", font_size=40, color=GOLD), T("= bond energy", 24, GOLD, BOLD)).arrange(RIGHT, buff=0.15).next_to(e0a, RIGHT, buff=0.15).shift(DOWN * 0.25)
        f0 = T("at r₀: attraction = repulsion\nnet force = 0", 26, WHITE, BOLD).move_to(RIGHT * 3.9 + DOWN * 0.3)
        sc = T("r₀ ≈ 0.2 – 0.4 nm", 26, GREY_A, BOLD).next_to(f0, DOWN, buff=0.3)
        with self.say("curve2") as t:
            self.play(rr.animate.set_value(1.0), run_time=1.0)
            self.play(Create(r0l), FadeIn(r0t), FadeIn(f0), FadeIn(sc), run_time=1.0)
            self.wait(rt(t.duration * 0.35 - 2.0, 0))
            self.play(GrowFromCenter(e0a), FadeIn(e0t), run_time=1.0)
            self.play(rr.animate.set_value(2.9), run_time=rt(t.duration * 0.25), rate_func=rush_into)
            self.play(rr.animate.set_value(1.0), run_time=1.0)
        atoms.clear_updaters(); dot.clear_updaters()

        # ---- 3. ionic ----------------------------------------------------------------------------------------------------------
        na2 = bohr("Na", [2, 8, 1], LEFT * 3.2 + UP * 0.4)
        cl = bohr("Cl", [2, 8, 7], RIGHT * 1.0 + UP * 0.4, highlight_last=False)
        target = cl.get_center() + 1.14 * np.array([np.cos(PI * 0.95), np.sin(PI * 0.95), 0])
        nap = ion(0.42, ION_P, "Na⁺", LEFT * 3.2 + UP * 0.4, 24)
        clm = ion(0.75, ION_N, "Cl⁻", RIGHT * 1.0 + UP * 0.4, 26)
        coul = MathTex(r"F \propto \frac{q_1\,q_2}{r^2}", font_size=54).move_to(RIGHT * 4.9 + UP * 0.4)
        coul_l = T("Coulomb's law", 24, GREY_A, BOLD).next_to(coul, DOWN, buff=0.2)
        att = DoubleArrow(nap.get_right(), clm.get_left(), buff=0.1, color=WHITE, stroke_width=4)
        with self.say("ionic") as t:
            self.play(FadeOut(VGroup(ax, xl, yl, attr, rep, net, la, lr, ln, atoms, dot, r0l, r0t, e0a, e0t, f0, sc)), run_time=0.6)
            self.set_chapter(3, "Ionic bonding")
            self.play(FadeIn(na2), FadeIn(cl), run_time=0.8)
            self.play(na2.es[-1].animate.move_to(target), path_arc=-0.8, run_time=rt(t.duration * 0.2))
            self.play(FadeOut(na2), FadeOut(cl), FadeIn(nap), FadeIn(clm), run_time=0.8)
            self.play(GrowFromCenter(att), Write(coul), FadeIn(coul_l), run_time=1.2)

        a = 0.8
        lat = VGroup()
        for j in range(4):
            for i in range(8):
                plus = (i + j) % 2 == 0
                lat.add(ion(0.22 if plus else 0.36, ION_P if plus else ION_N, "+" if plus else "−", [-4.2 + i * a, -1.2 + j * a, 0], 22))
        top = VGroup(*[lat[j * 8 + i] for j in (2, 3) for i in range(8)])
        clash = VGroup(*[Line(lat[8 + i].get_center() + UP * 0.25, lat[8 + i].get_center() + UP * 0.55, stroke_color=RED_M, stroke_width=6) for i in range(1, 8)])
        with self.say("ionic2") as t:
            self.play(FadeOut(VGroup(nap, clm, att, coul, coul_l)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(x, scale=0.6) for x in lat], lag_ratio=0.02), run_time=1.6)
            self.wait(rt(t.duration * 0.3 - 2.1, 0))
            self.play(top.animate.shift(RIGHT * a), run_time=1.0)
            self.play(Create(clash), run_time=0.5)
            self.play(top.animate.shift(UP * 0.8).rotate(0.06), FadeOut(clash), run_time=0.7)
            self.play(FadeIn(stamp("BRITTLE", RED_M).move_to(RIGHT * 4.6 + UP * 1.3)), run_time=0.4)
            self.play(FadeIn(T("no free electrons\n→ insulator", 26, GREY_A, BOLD).move_to(RIGHT * 4.6 + DOWN * 0.7)), run_time=0.6)

        # ---- 4. covalent -------------------------------------------------------------------------------------------------------
        cc = LEFT * 3.4 + DOWN * 0.1
        dirs = [np.array([np.cos(a_), np.sin(a_), 0]) for a_ in (PI / 2, PI / 2 + 1.91, PI / 2 - 1.91, -PI / 2 + 0.0)]
        dirs[3] = np.array([0.35, -0.94, 0])
        dirs = [np.array([0, 1, 0]), np.array([-0.94, -0.33, 0]), np.array([0.94, -0.33, 0]), np.array([0.18, -0.25, 0]) / 0.31]
        ctr = Circle(0.38, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(cc)
        nb = VGroup()
        for k, d in enumerate(dirs):
            L = 1.9 if k < 3 else 1.1
            p = cc + d * L
            nb.add(VGroup(Line(cc + d * 0.38, p - d * 0.3, stroke_color=WHITE, stroke_width=5, stroke_opacity=1 if k < 3 else 0.5),
                          Circle(0.3 if k < 3 else 0.24, fill_color=GREY_B, fill_opacity=1 if k < 3 else 0.6, stroke_width=0).move_to(p),
                          VGroup(Dot(cc + d * (L / 2) + np.array([-d[1], d[0], 0]) * 0.12, radius=0.06, color=GOLD),
                                 Dot(cc + d * (L / 2) - np.array([-d[1], d[0], 0]) * 0.12, radius=0.06, color=GOLD))))
        ang = Arc(radius=0.75, start_angle=PI / 2, angle=np.arctan2(-0.33, -0.94) - PI / 2 + TAU * 0, arc_center=cc, color=GOLD)
        ang = Arc(radius=0.75, start_angle=PI / 2, angle=(np.arctan2(-0.33, -0.94) % TAU) - PI / 2, arc_center=cc, color=GOLD)
        ang_l = T("109.5°", 26, GOLD, BOLD).move_to(cc + np.array([-0.95, 0.75, 0]))
        pair_l = T("shared electron pair", 22, GOLD, BOLD).next_to(nb[0][2], RIGHT, buff=0.3)
        hc = honeycomb(RIGHT * 3.3 + UP * 0.2)
        hc_l = T("rigid 3D network (2D sketch)", 22, GREY_A).next_to(hc, DOWN, buff=0.25)
        with self.say("covalent") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(4, "Covalent bonding")
            self.play(FadeIn(ctr), LaggedStart(*[FadeIn(n_) for n_ in nb], lag_ratio=0.3), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(pair_l), run_time=0.6)
            self.play(Create(ang), FadeIn(ang_l), run_time=0.8)
            self.play(Create(hc[0]), FadeIn(hc[1]), FadeIn(hc_l), run_time=rt(t.duration * 0.25))

        ex = VGroup(chip("diamond", GREY_A, 22), chip("silicon carbide", GREY_A, 22), chip("silicon", GREY_A, 22)).arrange(RIGHT, buff=0.3).move_to(LEFT * 1.3 + DOWN * 2.3)
        with self.say("covalent2") as t:
            self.play(FadeIn(ex), run_time=0.6)
            self.play(FadeIn(stamp("HARD", GREEN_M).move_to(RIGHT * 1.6 + UP * 2.4)), run_time=0.4)
            self.wait(rt(t.duration * 0.45, 0))
            self.play(FadeIn(stamp("BRITTLE", RED_M).move_to(RIGHT * 5.0 + UP * 2.4)), run_time=0.4)

        # ---- 5. metallic ---------------------------------------------------------------------------------------------------------
        mc = DOWN * 0.15
        sea = RoundedRectangle(width=8.2, height=3.7, corner_radius=0.3, fill_color=ELEC, fill_opacity=0.18, stroke_color=ELEC, stroke_width=2).move_to(mc)
        cores = VGroup()
        for j in range(4):
            for i in range(9):
                cores.add(ion(0.25, CORE, "+", mc + np.array([-3.6 + 0.9 * i, -1.35 + 0.9 * j, 0]), 22))
        rng = np.random.default_rng(3)
        es = VGroup(*[Dot(mc + np.array([rng.uniform(-3.9, 3.9), rng.uniform(-1.7, 1.7), 0]), radius=0.06, color=WHITE) for _ in range(60)])
        for d in es:
            d.v = rng.normal(0, 1, 2)
        drift = ValueTracker(0)

        def move(m, dt):
            for d in m:
                d.v += rng.normal(0, 3.0, 2) * dt
                d.v *= 0.97
                p = d.get_center() + np.array([d.v[0] + drift.get_value(), d.v[1], 0]) * dt * 1.2
                x0, y0 = mc[0], mc[1]
                if p[0] > x0 + 4.0:
                    p[0] -= 8.0
                if p[0] < x0 - 4.0:
                    p[0] += 8.0
                if abs(p[1] - y0) > 1.75:
                    d.v[1] *= -1
                    p[1] = np.clip(p[1], y0 - 1.75, y0 + 1.75)
                d.move_to(p)

        es.add_updater(move)
        l_core = T("positive ion cores", 24, CORE, BOLD).move_to(LEFT * 3.6 + UP * 2.45)
        l_sea = T("sea of shared electrons (−)", 24, ELEC, BOLD).move_to(RIGHT * 2.2 + UP * 2.45)
        with self.say("metallic") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(5, "Metallic bonding")
            self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cores], lag_ratio=0.02), FadeIn(l_core), run_time=1.6)
            self.wait(rt(t.duration * 0.25 - 1.6, 0))
            self.add(es)
            self.play(FadeIn(sea), FadeIn(es), FadeIn(l_sea), run_time=1.2)

        minus = VGroup(Rectangle(width=0.25, height=3.9, fill_color=BLUE_M, fill_opacity=1, stroke_width=0).move_to(mc + LEFT * 4.35), T("−", 40, WHITE, HEAVY).move_to(mc + LEFT * 4.35 + UP * 2.3))
        plus = VGroup(Rectangle(width=0.25, height=3.9, fill_color=RED_M, fill_opacity=1, stroke_width=0).move_to(mc + RIGHT * 4.35), T("+", 40, WHITE, HEAVY).move_to(mc + RIGHT * 4.35 + UP * 2.3))
        cur = T("electrons drift → current", 24, WHITE, BOLD).move_to(mc + DOWN * 2.3)
        win = ParametricFunction(lambda u: np.array([-6.2 + u * 0.75, 2.9 - u * 0.75, 0]) + 0.12 * np.sin(u * 14) * np.array([0.7, 0.7, 0]), t_range=[0, 2.0], color="#F7DC6F", stroke_width=4)
        wout = ParametricFunction(lambda u: np.array([-4.7 + u * 0.75, 1.4 + u * 0.75, 0]) + 0.12 * np.sin(u * 14) * np.array([-0.7, 0.7, 0]), t_range=[0, 1.5], color="#F7DC6F", stroke_width=4)
        shine = T("light reflected → shine", 24, "#F7DC6F", BOLD).move_to(LEFT * 3.9 + DOWN * 2.3)
        with self.say("metal_cond") as t:
            self.play(FadeOut(l_core), FadeOut(l_sea), FadeIn(minus), FadeIn(plus), run_time=0.6)
            self.play(drift.animate.set_value(2.2), FadeIn(cur), run_time=rt(t.duration * 0.45))
            self.play(drift.animate.set_value(0), FadeOut(minus), FadeOut(plus), FadeOut(cur), run_time=0.8)
            self.play(Create(win), run_time=0.7)
            self.play(Create(wout), FadeIn(shine), run_time=0.7)

        top_c = VGroup(*[cores[j * 9 + i] for j in (2, 3) for i in range(9)])
        with self.say("metal_duct") as t:
            self.play(FadeOut(VGroup(win, wout, shine)), run_time=0.4)
            self.wait(rt(t.duration * 0.25, 0))
            self.play(top_c.animate.shift(RIGHT * 0.9), run_time=1.5)
            self.play(Indicate(sea, color=ELEC, scale_factor=1.0), run_time=0.8)
            self.play(FadeIn(stamp("DUCTILE", GREEN_M).move_to(RIGHT * 5.0 + UP * 2.4)), run_time=0.4)
            self.wait(rt(t.duration * 0.3, 0))
            self.play(FadeIn(T("lecture 3: dislocations", 26, GOLD, BOLD).move_to(DOWN * 2.45)), run_time=0.6)
        es.clear_updaters()

        # ---- secondary bonds -------------------------------------------------------------------------------------------------------
        def chain(y, n=10, x0=-5.6, dx=0.5, col=GREEN_M):
            pts = [np.array([x0 + k * dx, y + (0.18 if k % 2 else -0.18), 0]) for k in range(n)]
            return VGroup(VMobject(stroke_color=col, stroke_width=6).set_points_as_corners(pts), *[Dot(p, radius=0.1, color=GREY_A) for p in pts]), pts

        c1, p1 = chain(1.2)
        c2, p2 = chain(-0.2)
        weak = VGroup(*[DashedLine(p1[k] + DOWN * 0.12, p2[k] + UP * 0.12, color=GREY_B, dash_length=0.08) for k in range(0, 10, 2)])
        l1 = T("strong covalent bonds along each chain", 26, GREEN_M, BOLD).next_to(c1, UP, buff=0.3).align_to(c1, LEFT)
        l2 = T("weak secondary bonds between chains", 26, GREY_A, BOLD).next_to(c2, DOWN, buff=0.3).align_to(c2, LEFT)

        def water(c, rot=0):
            c = np.array(c, float)
            o = Circle(0.32, fill_color=RED_M, fill_opacity=1, stroke_width=0).move_to(c)
            hs = VGroup(*[Circle(0.17, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(c + 0.5 * np.array([np.cos(rot + s), np.sin(rot + s), 0])) for s in (0.91, -0.91)])
            return VGroup(o, hs)

        w1, w2 = water(RIGHT * 2.3 + UP * 0.6, 0), water(RIGHT * 4.3 + UP * 0.25, PI)
        hb = DashedLine(w1[1][0].get_center() + RIGHT * 0.15, w2[0].get_center() + LEFT * 0.3, color=ELEC, dash_length=0.08, stroke_width=4)
        hb_l = T("hydrogen bond", 24, ELEC, BOLD).move_to(RIGHT * 3.3 + DOWN * 0.7)
        weak_l = T("~10–100× weaker than primary bonds", 26, GOLD, BOLD).move_to(DOWN * 2.2)
        with self.say("secondary") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(6, "Secondary bonds")
            self.play(FadeIn(c1), FadeIn(c2), FadeIn(l1), run_time=1.0)
            self.play(Create(weak), FadeIn(l2), run_time=1.0)
            self.play(FadeIn(w1), FadeIn(w2), run_time=0.6)
            self.play(Create(hb), FadeIn(hb_l), run_time=0.8)
            self.play(FadeIn(weak_l), run_time=0.6)
            self.wait(rt(t.duration * 0.35, 0))
            self.play(VGroup(c2, l2).animate.shift(DOWN * 0.35), weak.animate.set_opacity(0.15), run_time=1.2)

        # bonding triangle
        tri_p = {"ionic": np.array([-3.6, -2.0, 0]), "covalent": np.array([3.6, -2.0, 0]), "metallic": np.array([0, 2.4, 0])}
        tri = Polygon(*tri_p.values(), stroke_color=GREY_B, stroke_width=3, fill_color=PANEL, fill_opacity=0.6)
        corner = VGroup(T("IONIC", 28, ION_N, HEAVY).next_to(tri_p["ionic"], LEFT, buff=0.15), T("COVALENT", 28, GREY_A, HEAVY).next_to(tri_p["covalent"], RIGHT, buff=0.15),
                        T("METALLIC", 28, CORE, HEAVY).next_to(tri_p["metallic"], UP, buff=0.15))

        def at(wi, wc, wm):
            return wi * tri_p["ionic"] + wc * tri_p["covalent"] + wm * tri_p["metallic"]

        mats = VGroup(*[VGroup(Dot(at(*w), radius=0.09, color=WHITE), T(n, 22, WHITE, BOLD).next_to(at(*w), d, buff=0.1))
                        for n, w, d in (("NaCl", (0.9, 0.08, 0.02), UP), ("MgO", (0.75, 0.22, 0.03), UP), ("Al₂O₃", (0.55, 0.42, 0.03), UP),
                                        ("SiC", (0.22, 0.75, 0.03), UP), ("diamond", (0.0, 0.97, 0.03), UL), ("Cu, Fe", (0.02, 0.05, 0.93), RIGHT),
                                        ("intermetallics", (0.3, 0.12, 0.58), RIGHT), ("Si", (0.0, 0.72, 0.28), RIGHT))])
        with self.say("mixed") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(Create(tri), FadeIn(corner), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(m, scale=0.7) for m in mats], lag_ratio=0.25), run_time=rt(t.duration * 0.6))

        # ---- 6. bond -> properties --------------------------------------------------------------------------------------------------
        axw = Axes(x_range=[0.7, 2.6, 0.5], y_range=[-1.15, 0.6, 0.5], x_length=5.6, y_length=4.4, tips=False,
                   axis_config={"color": GREY_B, "include_ticks": False}).move_to(LEFT * 3.4 + DOWN * 0.1)
        deep = axw.plot(lambda r: lj(r, 1.0), x_range=[0.93, 2.6, 0.01], color=GOLD, stroke_width=5)
        shallow = axw.plot(lambda r: lj(r, 0.08 * 1.0, 1.08), x_range=[0.98, 2.6, 0.01], color=ELEC, stroke_width=5)
        dl = T("deep well: W", 24, GOLD, BOLD).next_to(axw.c2p(1.0, -1.0), RIGHT, buff=0.35)
        sl = T("shallow well: Hg", 24, ELEC, BOLD).next_to(axw.c2p(1.6, -0.08), UP, buff=0.3)
        axs = Axes(x_range=[0, 900, 200], y_range=[-200, 3600, 1000], x_length=5.4, y_length=4.4, tips=False,
                   axis_config={"color": GREY_B, "font_size": 20}, x_axis_config={"numbers_to_include": [0, 400, 800]},
                   y_axis_config={"numbers_to_include": [0, 1000, 2000, 3000]}).move_to(RIGHT * 3.6 + DOWN * 0.1)
        sx = T("bond energy (kJ/mol)", 20, GREY_B).next_to(axs, DOWN, buff=0.12)
        sy = T("melting point (°C)", 20, GREY_B).rotate(PI / 2).next_to(axs, LEFT, buff=0.1)
        data = [("Hg", 68, -39), ("Al", 324, 660), ("Fe", 406, 1538), ("W", 849, 3422)]
        pts = VGroup(*[VGroup(Dot(axs.c2p(e, t_), radius=0.1, color=GOLD), T(n, 22, WHITE, BOLD).next_to(axs.c2p(e, t_), UL, buff=0.08)) for n, e, t_ in data])
        trend = DashedLine(axs.c2p(40, -150), axs.c2p(880, 3500), color=GREY_C, dash_length=0.1)
        with self.say("tm") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(7, "Bonds → properties")
            self.play(Create(axw), Create(deep), FadeIn(dl), run_time=1.2)
            self.play(Create(shallow), FadeIn(sl), run_time=1.0)
            self.wait(rt(t.duration * 0.25 - 2.2, 0))
            self.play(Create(axs), FadeIn(sx), FadeIn(sy), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in pts], lag_ratio=0.4), Create(trend), run_time=rt(t.duration * 0.35))

        axk = Axes(x_range=[0.7, 2.2, 0.5], y_range=[-1.15, 0.6, 0.5], x_length=4.6, y_length=4.0, tips=False,
                   axis_config={"color": GREY_B, "include_ticks": False})
        axk2 = axk.copy()
        VGroup(axk, axk2).arrange(RIGHT, buff=1.6).move_to(LEFT * 0.4 + DOWN * 0.3)
        narrow = axk.plot(lambda r: lj(r, 1.0), x_range=[0.93, 2.2, 0.01], color=GOLD, stroke_width=5)
        wide = axk2.plot(lambda r: 0.45 * ((1 / r) ** 4 - 2 * (1 / r) ** 2), x_range=[0.75, 2.2, 0.01], color=ELEC, stroke_width=5)
        sp1 = spring(axk.c2p(0.95, 0.45), axk.c2p(1.6, 0.45), coils=6, amp=0.12, color=GOLD, width=7)
        sp2 = spring(axk2.c2p(0.9, 0.45), axk2.c2p(1.9, 0.45), coils=6, amp=0.28, color=ELEC, width=3)
        k1 = T("narrow well: stiff spring\nhigh modulus E", 24, GOLD, BOLD).next_to(axk, DOWN, buff=0.2)
        k2 = T("wide well: soft spring\nlow modulus E", 24, ELEC, BOLD).next_to(axk2, DOWN, buff=0.2)
        for k_ in (k1, k2):
            if k_.get_bottom()[1] < -2.85:
                k_.shift(UP * (-2.85 - k_.get_bottom()[1]))
        with self.say("stiff") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(Create(axk), Create(narrow), Create(axk2), Create(wide), run_time=1.2)
            self.wait(rt(t.duration * 0.3 - 1.2, 0))
            self.play(Create(sp1), FadeIn(k1), run_time=0.8)
            self.play(Create(sp2), FadeIn(k2), run_time=0.8)
            self.play(sp1.animate.stretch(1.05, 0), sp2.animate.stretch(1.25, 0), run_time=0.8, rate_func=there_and_back)

        axa = Axes(x_range=[0.8, 2.0, 0.5], y_range=[-1.1, 0.2, 0.5], x_length=7.0, y_length=4.6, tips=False,
                   axis_config={"color": GREY_B, "include_ticks": False}).move_to(LEFT * 1.8 + DOWN * 0.15)
        well = axa.plot(lambda r: lj(r), x_range=[0.92, 2.0, 0.01], color=GOLD, stroke_width=5)

        def bounds(E):
            from scipy.optimize import brentq
            lo = brentq(lambda r: lj(r) - E, 0.85, 1.0)
            hi = brentq(lambda r: lj(r) - E, 1.0, 5.0)
            return lo, hi

        lv = VGroup()
        mids = VGroup()
        for E, lab_ in ((-0.85, "T₁"), (-0.6, "T₂"), (-0.35, "T₃")):
            lo, hi = bounds(E)
            hi = min(hi, 2.0)
            lv.add(VGroup(Line(axa.c2p(lo, E), axa.c2p(hi, E), stroke_color=WHITE, stroke_width=3), T(lab_, 22, GREY_A, BOLD).next_to(axa.c2p(lo, E), LEFT, buff=0.15)))
            mids.add(Dot(axa.c2p((lo + hi) / 2, E), radius=0.09, color=RED_M))
        mline = Line(mids[0].get_center(), mids[2].get_center(), stroke_color=RED_M, stroke_width=4)
        ml = T("● mean spacing grows\n   with temperature", 26, RED_M, BOLD).move_to(RIGHT * 4.4 + UP * 0.9)
        arr = Arrow(ml.get_bottom() + DOWN * 0.1, mids[2].get_center() + RIGHT * 0.2, buff=0.1, color=RED_M, stroke_width=4)
        asym = T("steep inside, gentle outside\n→ thermal expansion", 26, GOLD, BOLD).move_to(RIGHT * 4.5 + DOWN * 1.2)
        with self.say("alpha") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(Create(axa), Create(well), run_time=1.0)
            for k_ in range(3):
                self.play(Create(lv[k_]), FadeIn(mids[k_], scale=0.5), run_time=0.7)
            self.play(Create(mline), FadeIn(ml), run_time=1.0)
            self.wait(rt(t.duration * 0.25, 0))
            self.play(FadeIn(asym), run_time=0.6)

        hdr = ["metal", "melting point", "elastic modulus E", "expansion α"]
        rows = [["aluminium (Al)", "660 °C", "70 GPa", "23 ×10⁻⁶ /K"], ["copper (Cu)", "1085 °C", "120 GPa", "17 ×10⁻⁶ /K"],
                ["iron (Fe)", "1538 °C", "210 GPa", "12 ×10⁻⁶ /K"], ["tungsten (W)", "3422 °C", "410 GPa", "4.5 ×10⁻⁶ /K"]]
        tbl = self.table(hdr, rows, [3.2, 2.9, 3.2, 2.9], size=28).move_to(UP * 0.55)
        trends = VGroup(Arrow(UP * 0.6, DOWN * 0.6, buff=0, color=GREEN_M, stroke_width=6).next_to(tbl, DOWN, buff=0.1).set_x(tbl[0][1].get_x()),
                        Arrow(UP * 0.6, DOWN * 0.6, buff=0, color=GREEN_M, stroke_width=6).next_to(tbl, DOWN, buff=0.1).set_x(tbl[0][2].get_x()),
                        Arrow(UP * 0.6, DOWN * 0.6, buff=0, color=RED_M, stroke_width=6).next_to(tbl, DOWN, buff=0.1).set_x(tbl[0][3].get_x()))
        tr_l = VGroup(T("rises", 24, GREEN_M, BOLD), T("rises", 24, GREEN_M, BOLD), T("falls", 24, RED_M, BOLD))
        for a_, l_ in zip(trends, tr_l):
            l_.next_to(a_, RIGHT, buff=0.1)
        with self.say("data") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.play(FadeIn(tbl[0]), Create(tbl[1]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in tbl[2:]], lag_ratio=0.4), run_time=rt(t.duration * 0.4))
            self.play(LaggedStart(*[GrowArrow(a_) for a_ in trends], lag_ratio=0.3), FadeIn(tr_l), run_time=1.2)

        # ---- check yourself -----------------------------------------------------------------------------------------------------
        q = self.check_card("Which metal for a lamp filament at ~2,500 °C?\nWhich one expands the most when heated?").to_edge(UP, buff=0.35).shift(RIGHT * 0.6)
        pb = self.pause_badge().move_to(DOWN * 2.45)
        with self.say("check_q") as t:
            self.play(FadeOut(VGroup(trends, tr_l)), tbl.animate.scale(0.85).move_to(DOWN * 0.35), run_time=0.6)
            self.set_chapter(8, "Check yourself")
            self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)

        w_row, al_row = tbl[5], tbl[2]
        hl_w = SurroundingRectangle(w_row, color=GOLD, buff=0.12, stroke_width=4)
        hl_a = SurroundingRectangle(al_row, color=ELEC, buff=0.12, stroke_width=4)
        calc = MathTex(r"\Delta L = \alpha L \Delta T = 23\times10^{-6}\cdot 1\,\text{m}\cdot 100\,\text{K} \approx 2.3\ \text{mm}", font_size=38).move_to(DOWN * 2.45)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), Create(hl_w), w_row.animate.set_color(GOLD), run_time=0.8)
            self.wait(rt(t.duration * 0.3 - 0.8, 0))
            self.play(Create(hl_a), al_row.animate.set_color(ELEC), run_time=0.8)
            self.play(Write(calc), run_time=1.6)

        # ---- summary ------------------------------------------------------------------------------------------------------------------
        sh = ["bond", "electrons", "directional?", "typical behaviour", "example"]
        sr = [["ionic", "transferred", "no", "hard, brittle, insulating", "NaCl, MgO"],
              ["covalent", "shared", "yes", "very hard, high Tm, brittle", "diamond, Si"],
              ["metallic", "delocalised sea", "no", "ductile, conductive, shiny", "Fe, Cu, Al"],
              ["secondary", "dipoles", "weak", "low Tm, between chains", "polymers, ice"]]
        st = self.table(sh, sr, [2.0, 2.4, 2.0, 4.3, 2.4], size=24).move_to(DOWN * 0.05)
        with self.say("summary") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)
            self.set_chapter(9, "Summary")
            self.play(FadeIn(st[0]), Create(st[1]), run_time=0.6)
            for r in st[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.17, 0.4))

        def cube_icon(c, kind):
            s = 0.8
            sq = Square(s, stroke_color=GOLD, stroke_width=3).move_to(c)
            back = sq.copy().shift(np.array([0.3, 0.3, 0])).set_stroke(opacity=0.5)
            edges = VGroup(*[Line(sq.get_vertices()[k], back.get_vertices()[k], stroke_color=GOLD, stroke_width=2, stroke_opacity=0.6) for k in range(4)])
            g = VGroup(back, edges, sq)
            corners = list(sq.get_vertices()) + list(back.get_vertices())
            g.add(*[Dot(p, radius=0.08, color=WHITE) for p in corners])
            if kind == "bcc":
                g.add(Dot(c + np.array([0.15, 0.15, 0]), radius=0.11, color=GOLD))
            if kind == "fcc":
                g.add(*[Dot(c + d, radius=0.08, color=GOLD) for d in (ORIGIN, np.array([0.3, 0.3, 0]), np.array([0.15, 0.55, 0]), np.array([0.15, -0.25, 0]))])
            return g

        icons = VGroup(*[VGroup(cube_icon(ORIGIN, k), T(n, 22, GREY_A, BOLD)).arrange(DOWN, buff=0.2) for k, n in (("bcc", "BCC"), ("fcc", "FCC"), ("sc", "HCP"))]).arrange(RIGHT, buff=0.9)
        nc = self.next_card(icons)
        hcp = icons[2][0]
        hcp.become(VGroup(RegularPolygon(6, stroke_color=GOLD, stroke_width=3).scale(0.5).move_to(hcp.get_center() + DOWN * 0.2),
                          RegularPolygon(6, stroke_color=GOLD, stroke_width=3, stroke_opacity=0.5).scale(0.5).move_to(hcp.get_center() + UP * 0.4),
                          *[Dot(hcp.get_center() + DOWN * 0.2 + 0.5 * np.array([np.cos(a_), np.sin(a_), 0]), radius=0.07, color=WHITE) for a_ in np.linspace(0, TAU, 7)[:-1]]))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

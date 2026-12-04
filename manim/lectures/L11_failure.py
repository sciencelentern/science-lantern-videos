"""Metallurgy & Materials Science, Lecture 11: Failure (16:9, narrated).

    cd manim/lectures
    manim L11_failure.py L11Failure
    python ../tools/finish_video.py ../../videos/lectures/metallurgy-11_failure_EN_16x9.mp4 \
        --clips media/videos/L11_failure/1080p30/L11Failure.mp4 \
        --srt media/videos/L11_failure/1080p30/L11Failure.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17

Facts and numbers (Callister ch. 8; checked with Python):
  SS Schenectady, a new T2 tanker, cracked almost in two at its fitting-out dock in Portland, Oregon, January 1943
  stress at a crack tip: sigma_m = 2 sigma_0 sqrt(a / rho_t);  a = 1 mm, rho_t = 1 um -> Kt = 63
  K = Y sigma sqrt(pi a);  plane-strain fracture toughness KIc (typical, MPa sqrt m, Callister Table 8.1):
      soda-lime glass 0.7-0.8, PMMA 0.7-1.6, alumina 2.7-5.0, Al 7075-T651 24, steel 4340 (tempered 260 C) 50, Ti-6Al-4V 44-66
  design: sigma_c = KIc / (Y sqrt(pi a));  a_c = (1/pi) (KIc / (Y sigma))^2;  4340, sigma = 1000 MPa, Y = 1 -> a_c = 0.80 mm
  BCC steels show a ductile-to-brittle transition; FCC metals (Al, Cu, austenitic stainless) do not
  fatigue: sigma_m = (max + min)/2, sigma_r = max - min, sigma_a = sigma_r/2, R = min/max; steels: endurance limit ~ 35-60 % of TS
  creep: significant above ~0.4 Tm;  steady-state rate = K2 sigma^n exp(-Qc / RT);  Larson-Miller P = T (C + log tr), C ~ 20
"""
from met_kit import *

BG = "#0E1117"
STEEL, BRIT, HOT = "#AEB6BF", "#5DADE2", "#EC7063"

N = {
    "intro": "January nineteen forty-three. A brand-new tanker, the Schenectady, sits calmly at its dock in Oregon. No "
             "storm, no torpedo. Then, with a bang heard a mile away, the hull cracks almost in two. The steel had "
             "become brittle in the cold, and the welds held small cracks. Welcome to lecture eleven: failure.",
    "roadmap": "We've learned how to make metals strong. Now: how they break, and how engineers stop them breaking.",
    "objectives": "By the end, you'll be able to: tell ductile from brittle fracture; explain why cracks concentrate "
                  "stress; use fracture toughness to find a critical stress or crack size; explain the ductile-to-brittle "
                  "transition; describe fatigue and the S-N curve; and describe creep at high temperature.",
    "dvb": "There are two ways to break. Ductile fracture comes with warning: the metal stretches, a neck forms, tiny voids "
           "grow and join, and it finishes in a cup and cone. Lots of energy is absorbed.",
    "dvb2": "Brittle fracture gives no warning. The crack runs fast, with almost no plastic deformation, and leaves a flat, "
            "shiny surface. Glass breaks this way, and so can steel, in the wrong conditions. Brittle is the dangerous one.",
    "sc": "Why do materials break far below their theoretical strength? Because of flaws. A tiny crack, or a sharp corner, "
          "concentrates the stress at its tip. The stress lines crowd around it.",
    "sc2": "For a crack of length a with tip radius rho, the tip stress is two sigma naught times the square root of a over "
           "rho. A one millimetre crack with a one micrometre tip radius multiplies the stress by about sixty-three. "
           "Sharp and long is the worst combination.",
    "kc": "Engineers capture this with the stress intensity factor, K equals Y sigma root pi a. Y depends on the geometry, "
          "often close to one. When K reaches a critical value, the fracture toughness K I c, the crack runs. K I c is a "
          "material property.",
    "kc2": "And the range is enormous. Glass: under one. Alumina: about four. Aluminium alloy: about twenty-four. A tough "
           "steel: fifty. Titanium alloy: around fifty-five, in mega pascal root metres. Metals are tough because "
           "they deform at the crack tip, and blunt it.",
    "kc3": "This gives two design formulas. The critical stress for a known crack, and the critical crack size for a known "
           "stress. For example: forty-three forty steel, K I c fifty, at one thousand mega pascals, with Y equal to one: "
           "the critical crack is zero point eight millimetres. Inspection must find cracks smaller than that.",
    "dbtt": "How tough is a material in a sudden impact? The Charpy test swings a heavy pendulum into a notched bar, and "
            "measures the energy absorbed. Repeat at many temperatures and you get a curve.",
    "dbtt2": "For ordinary B C C steels, the energy drops sharply below a transition temperature: ductile above, brittle "
             "below. That is what happened to the Schenectady. F C C metals, like aluminium, copper and austenitic "
             "stainless steel, have no transition: they stay tough in the cold. That's why they're used for cryogenic "
             "tanks.",
    "fat": "Now a quieter killer: fatigue. A stress that goes up and down, millions of times, can break a part at a stress "
           "well below its yield strength. We describe the cycle by its mean stress, its range, its amplitude, and the "
           "ratio R of minimum to maximum.",
    "fat2": "The S-N curve plots stress amplitude against the number of cycles to failure. Most steels have an endurance "
            "limit: below it, they survive for ever, typically thirty-five to sixty percent of the tensile strength. "
            "Aluminium has no such limit, so we quote a fatigue strength at ten million cycles.",
    "fat3": "Fatigue cracks start at the surface, often at a scratch or sharp corner, then grow a little every cycle, "
            "leaving beach marks you can see by eye, and microscopic striations. To fight it: polish the surface, round "
            "the corners, and shot-peen to leave compressive stress at the surface.",
    "creep": "Last: creep. Above about four tenths of the melting temperature, in kelvin, a metal under constant load slowly "
             "stretches with time. The curve has three stages: primary, where the rate falls; secondary, a steady rate; "
             "and tertiary, where it speeds up until rupture.",
    "creep2": "The steady rate rises with stress to a power n, and exponentially with temperature. To predict long lives "
              "from short tests, engineers use the Larson-Miller parameter: T times C plus log of the rupture time, with C "
              "about twenty. Jet engine turbine blades are single crystals of nickel superalloy, for exactly this reason.",
    "check_q": "Check yourself. Aircraft windows always have rounded corners, never sharp ones. Why? Pause and think.",
    "check_a": "A sharp corner has a tiny tip radius, so it concentrates stress. Every flight pressurises the cabin: a load "
               "cycle. At a sharp corner, that cycle starts fatigue cracks far sooner. Rounding the corner raises the tip "
               "radius, and lowers the peak stress.",
    "summary": "Let's summarise. Ductile fracture warns you; brittle fracture doesn't. Cracks concentrate stress. Fracture "
               "toughness K I c sets the critical stress and crack size. B C C steels turn brittle in the cold. Cyclic "
               "loads cause fatigue below yield. And hot, loaded metals creep.",
    "next": "Next, two step-by-step workshops: fracture toughness calculations, and fatigue and creep calculations. Then "
            "the final lecture: corrosion. This is The Science Lantern.",
}
CAPS = {
    "sc2": "σm = 2σ0 √(a/ρt).   a = 1 mm, ρt = 1 µm  →  σm/σ0 ≈ 63.",
    "kc": "K = Yσ√(πa).  Fracture occurs when K reaches KIc.",
    "kc2": "Typical KIc (MPa√m): glass ≈ 0.75, alumina ≈ 4, Al 7075 ≈ 24, 4340 steel ≈ 50, Ti-6Al-4V ≈ 55.",
    "kc3": "ac = (1/π)(KIc/Yσ)² = (1/π)(50/1000)² m ≈ 0.80 mm.",
    "fat": "σm = (σmax + σmin)/2,  σr = σmax − σmin,  σa = σr/2,  R = σmin/σmax.",
    "creep2": "Steady creep rate = K σⁿ exp(−Qc/RT).  Larson–Miller: P = T (C + log tr), C ≈ 20.",
}


def rod(neck=0.0, H=3.4, w=0.5, cx=0.0, cy=0.0, col=STEEL):
    ys = np.linspace(-H / 2, H / 2, 50)
    ws = w - neck * np.exp(-(ys / 0.45) ** 2)
    pts = [np.array([cx - x, cy + y, 0]) for x, y in zip(ws, ys)] + [np.array([cx + x, cy + y, 0]) for x, y in zip(ws[::-1], ys[::-1])]
    return Polygon(*pts, fill_color=col, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2)


def ductile_halves(H=3.4, w=0.5, cx=0.0, cy=0.0, gap=0.35):
    """cup (top) and cone (bottom) pieces, necked."""
    def side(y0, y1):
        ys = np.linspace(y0, y1, 26)
        return ys, w - 0.3 * np.exp(-(ys / 0.45) ** 2)
    ys, ws = side(-H / 2, -0.08)
    nb = ws[-1]
    lo = [np.array([cx - x, cy + y, 0]) for x, y in zip(ws, ys)] + [np.array([cx, cy + 0.12, 0])] + [np.array([cx + x, cy + y, 0]) for x, y in zip(ws[::-1], ys[::-1])]
    ys, ws = side(0.08, H / 2)
    upper = [np.array([cx - x, cy + y, 0]) for x, y in zip(ws, ys)] + [np.array([cx + x, cy + y, 0]) for x, y in zip(ws[::-1], ys[::-1])] + [np.array([cx, cy + 0.2, 0])]
    lp = Polygon(*lo, fill_color=STEEL, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2).shift(DOWN * gap / 2)
    upp = Polygon(*upper, fill_color=STEEL, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2).shift(UP * gap / 2)
    return VGroup(upp, lp)


def brittle_halves(H=3.4, w=0.5, cx=0.0, cy=0.0, gap=0.35):
    jag = [(-w, 0.02), (-0.25, -0.03), (0.0, 0.03), (0.25, -0.02), (w, 0.02)]
    lo = [np.array([cx - w, cy - H / 2, 0]), np.array([cx + w, cy - H / 2, 0])] + [np.array([cx + x, cy + y, 0]) for x, y in jag[::-1]]
    up = [np.array([cx + x, cy + y, 0]) for x, y in jag] + [np.array([cx + w, cy + H / 2, 0]), np.array([cx - w, cy + H / 2, 0])]
    return VGroup(Polygon(*up, fill_color=BRIT, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2).shift(UP * gap / 2),
                  Polygon(*lo, fill_color=BRIT, fill_opacity=0.85, stroke_color=WHITE, stroke_width=2).shift(DOWN * gap / 2))


class L11Failure(MetLecture):
    NUM, TITLE, SUBTITLE = 11, "Failure", "fracture, fatigue and creep"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 8",
               "T.L. Anderson, Fracture Mechanics: Fundamentals and Applications, 4th ed., CRC Press (2017)",
               "ASTM E399 (plane-strain fracture toughness) and ASTM E23 (Charpy impact test)",
               "Schenectady failure: Callister ch. 8 and US Coast Guard reports on WWII welded ships"]

    def at(self, tr, frac):
        dt = tr.start_t + tr.duration * frac - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def construct(self):
        self.setup_lecture()

        # ---- intro: the ship that cracked at its dock -------------------------------------------------------------------
        hull_pts = [(-5.2, 0.4), (-4.6, -0.8), (4.4, -0.8), (5.3, 0.4)]
        hull = Polygon(*[np.array([x, y, 0]) for x, y in hull_pts], fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3).shift(DOWN * 0.3)
        deck = VGroup(Rectangle(width=1.4, height=0.8, fill_color=GREY_C, fill_opacity=1, stroke_width=0).move_to(LEFT * 3.4 + UP * 0.5),
                      Rectangle(width=1.0, height=0.7, fill_color=GREY_C, fill_opacity=1, stroke_width=0).move_to(RIGHT * 3.7 + UP * 0.45))
        sea = Rectangle(width=14.5, height=1.6, fill_color="#1B4F72", fill_opacity=1, stroke_width=0).move_to(DOWN * 1.75)
        ship = VGroup(hull, deck)
        crack = VMobject(stroke_color=HOT, stroke_width=6).set_points_as_corners([np.array(p) for p in [(0.1, 0.1, 0), (-0.05, -0.2, 0), (0.12, -0.45, 0), (-0.02, -0.75, 0), (0.08, -1.1, 0)]])
        when = T("January 1943, at the dock", 30, GOLD, HEAVY).move_to(UP * 2.3)
        bang = T("CRACK!", 48, HOT, HEAVY).move_to(UP * 1.4)
        why = T("brittle steel in the cold + small weld cracks", 26, WHITE, HEAVY).move_to(UP * 2.3)
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(FadeIn(sea), FadeIn(ship, shift=RIGHT * 0.3), FadeIn(when), run_time=1.0)
            self.at(t, 0.38)
            self.play(Create(crack), FadeIn(bang, scale=1.6), run_time=0.5)
            self.play(Wiggle(ship, scale_value=1.02, rotation_angle=0.02), crack.animate.set_stroke(width=10), run_time=0.6)
            self.at(t, 0.62)
            self.play(FadeOut(when), FadeOut(bang), FadeIn(why), run_time=0.6)
            self.at(t, 0.85)
            self.play(FadeOut(VGroup(sea, ship, crack, why)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.6)

        rm = self.roadmap()
        with self.say("roadmap") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(rm[0]), LaggedStart(*[FadeIn(x, scale=0.9) for x in rm[1]], lag_ratio=0.08), run_time=rt(t.duration * 0.6))
            self.play(Indicate(rm[1][10], color=GOLD, scale_factor=1.08), run_time=1.0)

        ob = self.objectives(["tell ductile from brittle fracture",
                              "explain stress concentration at cracks",
                              "use KIc for critical stress and crack size",
                              "explain the ductile-to-brittle transition",
                              "describe fatigue, the S-N curve, and creep"])
        with self.say("objectives") as t:
            self.play(FadeOut(rm), run_time=0.5)
            self.play(FadeIn(ob[0]), run_time=0.5)
            for r in ob[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)

        # ---- 1. ductile vs brittle ----------------------------------------------------------------------------------------
        cD, cB = LEFT * 3.4 + UP * 0.1, RIGHT * 3.4 + UP * 0.1
        r0 = rod(0.0, cx=cD[0], cy=cD[1])
        r1 = rod(0.3, cx=cD[0], cy=cD[1])
        dh = ductile_halves(cx=cD[0], cy=cD[1])
        voids = VGroup(*[Circle(0.04, stroke_color=BLACK, stroke_width=2).move_to(cD + np.array([x, y, 0])) for x, y in [(-0.08, 0.03), (0.06, -0.04), (0.0, 0.06), (0.1, 0.05), (-0.1, -0.05)]])
        dl = VGroup(T("DUCTILE", 30, "#58D68D", HEAVY), T("necking, voids, cup and cone", 22, WHITE, BOLD), T("warning + high energy", 22, "#58D68D", BOLD)).arrange(DOWN, buff=0.12).next_to(r0, DOWN, buff=0.25)
        b0 = rod(0.0, cx=cB[0], cy=cB[1], col=BRIT)
        bh = brittle_halves(cx=cB[0], cy=cB[1])
        bl = VGroup(T("BRITTLE", 30, HOT, HEAVY), T("flat, shiny, fast crack", 22, WHITE, BOLD), T("no warning, low energy", 22, HOT, BOLD)).arrange(DOWN, buff=0.12).next_to(b0, DOWN, buff=0.25)
        arrowsD = VGroup(Arrow(cD + UP * 1.75, cD + UP * 2.4, buff=0, color=GOLD), Arrow(cD + DOWN * 1.75, cD + DOWN * 2.4, buff=0, color=GOLD))
        with self.say("dvb") as t:
            self.clear()
            self.set_chapter(1, "Ductile vs brittle")
            self.play(FadeIn(r0), run_time=0.5)
            self.at(t, 0.25)
            self.play(Transform(r0, r1), run_time=1.2)
            self.at(t, 0.45)
            self.play(FadeIn(voids), run_time=0.5)
            self.at(t, 0.65)
            self.play(FadeOut(voids), FadeOut(r0), FadeIn(dh), run_time=0.7)
            self.play(FadeIn(dl), run_time=0.6)
        with self.say("dvb2") as t:
            self.play(FadeIn(b0), run_time=0.5)
            self.at(t, 0.2)
            self.play(FadeOut(b0), FadeIn(bh), run_time=0.3)
            self.play(FadeIn(bl), run_time=0.6)
            self.at(t, 0.85)
            self.play(Indicate(bl[0], color=HOT), run_time=0.8)

        # ---- 2. stress concentration ----------------------------------------------------------------------------------
        pc = LEFT * 2.9 + UP * 0.1
        plate = Rectangle(width=4.6, height=4.0, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(pc)
        hole = Ellipse(width=1.8, height=0.22, fill_color=BG, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(pc)
        flow = VGroup()
        for x in np.linspace(-2.0, 2.0, 11):
            def f(y, x=x):
                d = 1.25 * np.exp(-(y / 0.55) ** 2) * np.exp(-(abs(x) - 0.9) ** 2 / 0.6) * (1 if abs(x) < 0.95 else 0.35)
                sgn = 1 if x >= 0 else -1
                return x + sgn * d if abs(x) < 0.95 else x - sgn * 0.0
            if abs(x) < 0.95:
                xx = 0.95 * (1 if x >= 0 else -1) + 0.08 * x
                pts = [pc + np.array([x + (xx - x) * np.exp(-(y / 0.6) ** 2), y, 0]) for y in np.linspace(-1.95, 1.95, 40)]
            else:
                pts = [pc + np.array([x - 0.12 * (1 if x > 0 else -1) * np.exp(-(y / 0.8) ** 2) * (2.0 - abs(x)), y, 0]) for y in np.linspace(-1.95, 1.95, 40)]
            flow.add(VMobject(stroke_color=GOLD, stroke_width=2.5, stroke_opacity=0.8).set_points_smoothly(pts))
        pull = VGroup(*[Arrow(pc + np.array([x, s * 2.0, 0]), pc + np.array([x, s * 2.55, 0]), buff=0, color=WHITE, stroke_width=4, max_tip_length_to_length_ratio=0.35)
                        for x in (-1.6, 0, 1.6) for s in (1, -1)])
        s0 = MathTex(r"\sigma_0", font_size=40).next_to(pull[0], LEFT, buff=0.1)
        tips = VGroup(Dot(pc + LEFT * 0.9, radius=0.11, color=HOT), Dot(pc + RIGHT * 0.9, radius=0.11, color=HOT))
        sml = MathTex(r"\sigma_m", font_size=40, color=HOT).next_to(tips[1], UR, buff=0.08)
        al = Brace(Line(pc + LEFT * 0.9, pc + RIGHT * 0.9), UP, buff=0.18, color=GREY_A)
        all_ = MathTex(r"2a", font_size=34, color=GREY_A).next_to(al, UP, buff=0.05)
        eqs = VGroup(MathTex(r"\sigma_m = 2\,\sigma_0\sqrt{\frac{a}{\rho_t}}", font_size=56, color=GOLD),
                     T("a = 1 mm,  ρt = 1 µm", 26, WHITE, BOLD),
                     MathTex(r"\frac{\sigma_m}{\sigma_0} = 2\sqrt{1000} \approx 63", font_size=46),
                     T("sharp + long = worst", 28, HOT, HEAVY)).arrange(DOWN, buff=0.38).move_to(RIGHT * 3.6 + UP * 0.1)
        with self.say("sc") as t:
            self.clear()
            self.set_chapter(2, "Stress concentration")
            self.play(FadeIn(plate), FadeIn(pull), FadeIn(s0), run_time=0.7)
            self.at(t, 0.3)
            self.play(FadeIn(hole), Create(al), FadeIn(all_), run_time=0.7)
            self.at(t, 0.5)
            self.play(LaggedStart(*[Create(l) for l in flow], lag_ratio=0.05), run_time=1.4)
            self.play(FadeIn(tips, scale=1.5), FadeIn(sml), run_time=0.5)
        with self.say("sc2") as t:
            self.play(Write(eqs[0]), run_time=1.1)
            self.at(t, 0.4)
            self.play(FadeIn(eqs[1]), run_time=0.5)
            self.play(Write(eqs[2]), run_time=1.0)
            self.at(t, 0.8)
            self.play(FadeIn(eqs[3]), run_time=0.5)

        # ---- 3. fracture toughness -----------------------------------------------------------------------------------------
        keq = VGroup(MathTex(r"K = Y\,\sigma\sqrt{\pi a}", font_size=64, color=GOLD),
                     T("crack runs when  K = KIc  (fracture toughness)", 26, WHITE, HEAVY),
                     T("Y: geometry factor, often ≈ 1", 22, GREY_A, BOLD)).arrange(DOWN, buff=0.35).move_to(UP * 0.6)
        with self.say("kc") as t:
            self.clear()
            self.set_chapter(3, "Fracture toughness")
            self.play(Write(keq[0]), run_time=1.2)
            self.at(t, 0.35)
            self.play(FadeIn(keq[2]), run_time=0.5)
            self.at(t, 0.55)
            self.play(FadeIn(keq[1]), run_time=0.6)

        data = [("soda-lime glass", 0.75, BRIT), ("alumina", 4.0, BRIT), ("Al 7075-T651", 24, STEEL), ("4340 steel", 50, STEEL), ("Ti-6Al-4V", 55, STEEL)]
        x0, sc = -2.3, 7.4 / 55
        bars = VGroup()
        for k, (nm, v, col) in enumerate(data):
            y = 1.3 - k * 0.72
            lab = T(nm, 24, WHITE, BOLD).next_to(np.array([x0, y, 0]), LEFT, buff=0.25)
            b = Rectangle(width=max(v * sc, 0.06), height=0.46, fill_color=col, fill_opacity=0.9, stroke_width=0)
            b.move_to(np.array([x0 + b.width / 2, y, 0]))
            val = T(f"{v:g}", 24, GOLD, HEAVY).next_to(b, RIGHT, buff=0.15)
            bars.add(VGroup(lab, b, val))
        unit = T("typical KIc,  MPa√m", 24, GREY_A, BOLD).move_to(UP * 2.1 + RIGHT * 0.5)
        why = T("metals deform at the crack tip and blunt it", 26, GOLD, HEAVY).move_to(DOWN * 2.3)
        with self.say("kc2") as t:
            self.play(FadeOut(keq), run_time=0.4)
            self.play(FadeIn(unit), run_time=0.4)
            for k, f in enumerate((0.03, 0.15, 0.27, 0.4, 0.52)):
                self.at(t, f)
                self.play(FadeIn(bars[k][0]), GrowFromEdge(bars[k][1], LEFT), FadeIn(bars[k][2]), run_time=0.6)
            self.at(t, 0.72)
            self.play(FadeIn(why), run_time=0.6)

        dz = VGroup(MathTex(r"\sigma_c = \frac{K_{Ic}}{Y\sqrt{\pi a}}", font_size=52, color=GOLD),
                    MathTex(r"a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2", font_size=52, color=GOLD)).arrange(RIGHT, buff=1.2).move_to(UP * 1.5)
        exx = VGroup(T("4340 steel:  KIc = 50 MPa√m,  σ = 1000 MPa,  Y = 1", 26, WHITE, BOLD),
                     MathTex(r"a_c = \frac{1}{\pi}\left(\frac{50}{1000}\right)^2\,\text{m} = 7.96\times10^{-4}\ \text{m} \approx 0.80\ \text{mm}", font_size=44),
                     T("→ inspection must find cracks smaller than 0.8 mm", 26, HOT, HEAVY)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.9)
        with self.say("kc3") as t:
            self.clear()
            self.play(Write(dz[0]), run_time=1.0)
            self.at(t, 0.2)
            self.play(Write(dz[1]), run_time=1.0)
            self.at(t, 0.35)
            self.play(FadeIn(exx[0]), run_time=0.6)
            self.at(t, 0.6)
            self.play(Write(exx[1]), run_time=1.3)
            self.at(t, 0.85)
            self.play(FadeIn(exx[2]), run_time=0.5)

        # ---- 4. impact and DBTT -------------------------------------------------------------------------------------
        piv = np.array([-4.2, 2.1, 0])
        arm = Line(piv, piv + np.array([1.6, -1.6, 0]), stroke_color=GREY_A, stroke_width=6)
        hammer = Square(0.55, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(arm.get_end())
        pend = VGroup(arm, hammer)
        bar = Rectangle(width=1.8, height=0.32, fill_color=STEEL, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(np.array([-4.2, -0.35, 0]))
        notch = Triangle(fill_color=BG, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI).move_to(bar.get_top() + DOWN * 0.06)
        anv = VGroup(*[Rectangle(width=0.25, height=0.5, fill_color=GREY_D, fill_opacity=1, stroke_width=0).next_to(bar, DOWN, buff=0).shift(RIGHT * s) for s in (-0.7, 0.7)])
        cl = T("Charpy test: energy absorbed", 22, GREY_A, BOLD).move_to(np.array([-4.2, -1.2, 0]))
        dax = Axes(x_range=[-100, 100, 50], y_range=[0, 1, 1], x_length=6.0, y_length=3.7, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(RIGHT * 2.6 + UP * 0.1)
        dxl = T("temperature", 22, GREY_A, BOLD).next_to(dax.x_axis, DOWN, buff=0.15)
        dyl = T("impact energy", 22, GREY_A, BOLD).next_to(dax.y_axis, UP, buff=0.12)
        bcc = dax.plot(lambda x: 0.08 + 0.72 / (1 + np.exp(-(x - 0) / 10)), x_range=[-100, 100], color=STEEL, stroke_width=6)
        fcc = dax.plot(lambda x: 0.92 - 0.0006 * (x + 100), x_range=[-100, 100], color="#58D68D", stroke_width=6)
        tr = DashedLine(dax.c2p(0, 0), dax.c2p(0, 0.9), stroke_color=GOLD, stroke_width=3)
        trl = T("DBTT", 24, GOLD, HEAVY).next_to(dax.c2p(0, 0), UP, buff=0.12).shift(LEFT * 0.55)
        bl_ = VGroup(T("brittle", 22, HOT, HEAVY).next_to(dax.c2p(-75, 0.08), UP, buff=0.12), T("ductile", 22, "#58D68D", HEAVY).next_to(dax.c2p(70, 0.8), DOWN, buff=0.15))
        cur = VGroup(T("BCC steel", 22, STEEL, HEAVY).next_to(dax.c2p(100, 0.8), RIGHT, buff=0.1), T("FCC: Al, Cu, austenitic", 20, "#58D68D", HEAVY).next_to(dax.c2p(-100, 0.92), UP, buff=0.1).shift(RIGHT * 1.5))
        with self.say("dbtt") as t:
            self.clear()
            self.set_chapter(4, "Impact and the DBTT")
            pend.rotate(-PI / 2 * 0.55, about_point=piv)
            self.play(FadeIn(bar), FadeIn(notch), FadeIn(anv), FadeIn(pend), run_time=0.6)
            self.play(Rotate(pend, angle=PI / 2 * 0.55, about_point=piv), run_time=0.6, rate_func=rate_functions.ease_in_quad)
            self.play(FadeIn(cl), run_time=0.4)
            self.at(t, 0.6)
            self.play(Create(dax), FadeIn(dxl), FadeIn(dyl), run_time=0.7)
        with self.say("dbtt2") as t:
            self.play(Create(bcc), FadeIn(cur[0]), run_time=1.2)
            self.at(t, 0.12)
            self.play(Create(tr), FadeIn(trl), FadeIn(bl_), run_time=0.7)
            self.at(t, 0.45)
            self.play(Indicate(bl_[0], color=HOT), run_time=0.7)
            self.at(t, 0.55)
            self.play(Create(fcc), FadeIn(cur[1]), run_time=1.0)

        # ---- 5. fatigue ----------------------------------------------------------------------------------------------------
        fax = Axes(x_range=[0, 4 * PI, PI], y_range=[-100, 300, 100], x_length=6.6, y_length=3.8, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 2.6 + UP * 0.1)
        fxl = T("time", 22, GREY_A, BOLD).next_to(fax.c2p(4 * PI, 0), DOWN, buff=0.15)
        fyl = T("stress", 22, GREY_A, BOLD).next_to(fax.y_axis, UP, buff=0.12)
        wave = fax.plot(lambda x: 100 + 150 * np.sin(x), x_range=[0, 4 * PI], color=GOLD, stroke_width=5)
        hl = lambda v, c: DashedLine(fax.c2p(0, v), fax.c2p(4 * PI, v), stroke_color=c, stroke_width=2)
        mx, mn, mm = hl(250, HOT), hl(-50, BRIT), hl(100, WHITE)
        lab = VGroup(MathTex(r"\sigma_{max}", font_size=34, color=HOT).next_to(fax.c2p(4 * PI, 250), RIGHT, buff=0.1),
                     MathTex(r"\sigma_{min}", font_size=34, color=BRIT).next_to(fax.c2p(4 * PI, -50), RIGHT, buff=0.1),
                     MathTex(r"\sigma_m", font_size=34).next_to(fax.c2p(4 * PI, 100), RIGHT, buff=0.1))
        amp = DoubleArrow(fax.c2p(PI / 2, 100), fax.c2p(PI / 2, 250), buff=0, color=WHITE, stroke_width=3, tip_length=0.15)
        ampl = MathTex(r"\sigma_a", font_size=34).next_to(amp, LEFT, buff=0.08)
        rng_ = DoubleArrow(fax.c2p(3 * PI / 2 + 2 * PI, -50), fax.c2p(3 * PI / 2 + 2 * PI, 250), buff=0, color=GREY_A, stroke_width=3, tip_length=0.15)
        rngl = MathTex(r"\sigma_r", font_size=34, color=GREY_A).next_to(rng_, LEFT, buff=0.08)
        feq = VGroup(MathTex(r"\sigma_m = \frac{\sigma_{max}+\sigma_{min}}{2}", font_size=40), MathTex(r"\sigma_r = \sigma_{max}-\sigma_{min}", font_size=40),
                     MathTex(r"\sigma_a = \frac{\sigma_r}{2}", font_size=40), MathTex(r"R = \frac{\sigma_{min}}{\sigma_{max}}", font_size=40)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.6 + UP * 0.1)
        with self.say("fat") as t:
            self.clear()
            self.set_chapter(5, "Fatigue")
            self.play(Create(fax), FadeIn(fxl), FadeIn(fyl), run_time=0.6)
            self.play(Create(wave), run_time=1.6)
            self.at(t, 0.45)
            self.play(Create(mx), Create(mn), Create(mm), FadeIn(lab), run_time=0.8)
            self.at(t, 0.6)
            self.play(Write(feq[0]), run_time=0.6)
            self.play(Create(rng_), FadeIn(rngl), Write(feq[1]), run_time=0.6)
            self.at(t, 0.75)
            self.play(Create(amp), FadeIn(ampl), Write(feq[2]), run_time=0.6)
            self.at(t, 0.88)
            self.play(Write(feq[3]), run_time=0.6)

        sax = Axes(x_range=[3, 9, 1], y_range=[0, 600, 100], x_length=7.2, y_length=4.0, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 1.6 + UP * 0.1)
        sxt = VGroup(*[MathTex(f"10^{{{k}}}", font_size=30, color=GREY_A).next_to(sax.c2p(k, 0), DOWN, buff=0.1) for k in range(3, 10)])
        sxl = T("cycles to failure N (log)", 22, GREY_A, BOLD).next_to(sxt, DOWN, buff=0.08)
        syl = T("stress amplitude S", 22, GREY_A, BOLD).next_to(sax.y_axis, UP, buff=0.12)
        steel = sax.plot(lambda n: 300 + 220 * np.exp(-(n - 3) / 0.9), x_range=[3, 9], color=STEEL, stroke_width=6)
        alu = sax.plot(lambda n: 380 - 42 * (n - 3), x_range=[3, 9], color="#F5B041", stroke_width=6)
        el = DashedLine(sax.c2p(3, 300), sax.c2p(9, 300), stroke_color=WHITE, stroke_width=2)
        ell = T("endurance limit", 22, WHITE, HEAVY).next_to(sax.c2p(9, 300), UP, buff=0.1).shift(LEFT * 1.0)
        sl = VGroup(T("steel", 24, STEEL, HEAVY).next_to(sax.c2p(3.3, 500), RIGHT, buff=0.1), T("aluminium", 24, "#F5B041", HEAVY).next_to(sax.c2p(8.2, 90), UP, buff=0.12))
        fs = VGroup(DashedLine(sax.c2p(7, 0), sax.c2p(7, 212), stroke_color="#F5B041", stroke_width=2), Dot(sax.c2p(7, 212), color="#F5B041", radius=0.08))
        notes = VGroup(T("steel: limit ≈ 35–60 % of TS", 22, STEEL, HEAVY), T("Al: no limit, quote the", 22, "#F5B041", HEAVY), T("fatigue strength at 10⁷", 22, "#F5B041", HEAVY)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 4.9 + UP * 1.6)
        with self.say("fat2") as t:
            self.clear()
            self.play(Create(sax), FadeIn(sxt), FadeIn(sxl), FadeIn(syl), run_time=0.7)
            self.at(t, 0.15)
            self.play(Create(steel), FadeIn(sl[0]), run_time=1.0)
            self.at(t, 0.3)
            self.play(Create(el), FadeIn(ell), FadeIn(notes[0]), run_time=0.7)
            self.at(t, 0.62)
            self.play(Create(alu), FadeIn(sl[1]), run_time=1.0)
            self.at(t, 0.78)
            self.play(Create(fs), FadeIn(notes[1:]), run_time=0.7)

        fc = np.array([-3.6, 0.1, 0])
        face = Circle(1.9, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(fc)
        orig = fc + DOWN * 1.9
        beach = VGroup(*[Arc(radius=r, start_angle=np.arcsin(r / 3.8), angle=PI - 2 * np.arcsin(r / 3.8), arc_center=orig, stroke_color=GREY_A, stroke_width=2.5) for r in (0.5, 0.85, 1.2, 1.55, 1.9, 2.25)])
        fast = Intersection(Circle(1.9).move_to(fc), Difference(Circle(4).move_to(orig), Circle(2.45).move_to(orig)), fill_color="#5D6D7E", fill_opacity=1, stroke_width=0)
        od = Dot(orig, color=HOT, radius=0.12)
        fl = VGroup(T("origin: surface scratch", 22, HOT, HEAVY).next_to(orig, DOWN, buff=0.12),
                    T("beach marks", 22, WHITE, HEAVY).next_to(fc + UP * 0.2, RIGHT, buff=0.0).shift(RIGHT * 2.0),
                    T("final fast fracture", 22, GREY_A, HEAVY).next_to(face, UP, buff=0.15))
        ar = Arrow(fc + UP * 0.2 + RIGHT * 2.0, fc + RIGHT * 0.95 + DOWN * 0.2, buff=0.05, color=WHITE, stroke_width=3)
        fix = VGroup(T("fight fatigue", 30, GOLD, HEAVY), T("• polish the surface", 26, WHITE, BOLD), T("• round the corners", 26, WHITE, BOLD),
                     T("• shot-peen: surface compression", 26, WHITE, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 0.3)
        with self.say("fat3") as t:
            self.clear()
            self.play(FadeIn(face), FadeIn(od), FadeIn(fl[0]), run_time=0.6)
            self.at(t, 0.12)
            self.play(LaggedStart(*[Create(b) for b in beach], lag_ratio=0.3), run_time=1.5)
            self.play(FadeIn(fast), FadeIn(fl[2]), run_time=0.5)
            self.at(t, 0.3)
            self.play(FadeIn(fl[1]), GrowArrow(ar), run_time=0.5)
            self.at(t, 0.55)
            for k, f in enumerate((0.55, 0.65, 0.75, 0.85)):
                self.at(t, f)
                self.play(FadeIn(fix[k], shift=RIGHT * 0.2), run_time=0.5)

        # ---- 6. creep ---------------------------------------------------------------------------------------------------
        cax = Axes(x_range=[0, 10, 2], y_range=[0, 1, 0.5], x_length=6.6, y_length=3.8, tips=False,
                   axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(LEFT * 2.6 + UP * 0.1)
        cxl = T("time", 22, GREY_A, BOLD).next_to(cax.x_axis, DOWN, buff=0.15)
        cyl = T("creep strain", 22, GREY_A, BOLD).next_to(cax.y_axis, UP, buff=0.12)
        crv = lambda x: 0.12 + 0.16 * (1 - np.exp(-x / 0.7)) + 0.035 * x + 0.004 * (np.exp(max(x - 6.2, 0) / 0.75) - 1)
        cc = cax.plot(crv, x_range=[0, 9.3], color=HOT, stroke_width=6)
        xr = Cross(scale_factor=0.18, stroke_color=WHITE, stroke_width=5).move_to(cax.c2p(9.3, crv(9.3)))
        div = VGroup(*[DashedLine(cax.c2p(x, 0), cax.c2p(x, 1), stroke_color=GREY_C, stroke_width=2) for x in (1.8, 6.8)])
        stg = VGroup(*[T(s, 22, WHITE, HEAVY).move_to(cax.c2p(x, 0.9)) for s, x in (("primary", 0.9), ("secondary: steady", 4.3), ("tertiary", 8.3))])
        rup = T("rupture", 22, WHITE, HEAVY).next_to(xr, LEFT, buff=0.15)
        cond = T("T above ≈ 0.4 Tm (kelvin), constant load", 24, GOLD, HEAVY).move_to(UP * 2.5 + RIGHT * 0.6)
        ceq = VGroup(MathTex(r"\dot\varepsilon_s = K\,\sigma^n e^{-Q_c/RT}", font_size=46, color=GOLD),
                     MathTex(r"P_{LM} = T\,(C + \log t_r)", font_size=46, color=GOLD),
                     T("C ≈ 20,  T in K,  tr in h", 22, GREY_A, BOLD),
                     T("turbine blades:", 24, WHITE, HEAVY), T("single-crystal Ni superalloy", 24, WHITE, HEAVY)).arrange(DOWN, buff=0.3).move_to(RIGHT * 4.3 + DOWN * 0.1)
        with self.say("creep") as t:
            self.clear()
            self.set_chapter(6, "Creep")
            self.play(FadeIn(cond), run_time=0.5)
            self.play(Create(cax), FadeIn(cxl), FadeIn(cyl), run_time=0.6)
            self.at(t, 0.42)
            self.play(Create(cc), run_time=2.0)
            self.play(FadeIn(xr), FadeIn(rup), run_time=0.4)
            self.at(t, 0.6)
            self.play(Create(div), FadeIn(stg[0]), run_time=0.5)
            self.at(t, 0.72)
            self.play(FadeIn(stg[1]), run_time=0.4)
            self.at(t, 0.85)
            self.play(FadeIn(stg[2]), run_time=0.4)
        with self.say("creep2") as t:
            self.play(Write(ceq[0]), run_time=1.0)
            self.at(t, 0.35)
            self.play(Write(ceq[1]), FadeIn(ceq[2]), run_time=1.0)
            self.at(t, 0.78)
            self.play(FadeIn(ceq[3:]), run_time=0.6)

        # ---- check yourself -------------------------------------------------------------------------------------------
        qc = self.check_card("Aircraft windows always have rounded corners,\nnever sharp ones. Why?").move_to(UP * 1.3)
        pb = self.pause_badge().move_to(DOWN * 1.0)
        with self.say("check_q") as t:
            self.clear()
            self.set_chapter(7, "Check yourself")
            self.play(FadeIn(qc, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(3.0)
        ans = VGroup(T("sharp corner = tiny tip radius = high stress", 30, GOLD, HEAVY),
                     T("every flight pressurises the cabin: one load cycle", 28, WHITE, BOLD),
                     T("high peak stress + cycles → early fatigue cracks", 28, WHITE, BOLD),
                     T("round corner: bigger ρt, lower σm", 26, "#58D68D", HEAVY)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.7)
        with self.say("check_a") as t:
            self.play(FadeOut(pb), qc.animate.scale(0.8).move_to(UP * 2.3), run_time=0.5)
            self.play(FadeIn(ans[0]), run_time=0.6)
            self.at(t, 0.3)
            self.play(FadeIn(ans[1]), run_time=0.6)
            self.at(t, 0.55)
            self.play(FadeIn(ans[2]), run_time=0.6)
            self.at(t, 0.8)
            self.play(FadeIn(ans[3]), run_time=0.6)

        # ---- summary ----------------------------------------------------------------------------------------------------
        sm = self.table(["idea", "key result"],
                        [["ductile vs brittle", "warning + energy  vs  fast + flat"], ["stress concentration", "σm = 2σ0 √(a/ρt)"],
                         ["fracture toughness", "K = Yσ√(πa);  fails when K = KIc"], ["impact", "BCC steels: brittle below the DBTT"],
                         ["fatigue", "cyclic stress below yield;  S-N curve"], ["creep", "T > 0.4 Tm;  primary, steady, tertiary"]],
                        [4.4, 7.4], size=24).move_to(DOWN * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(8, "Summary")
            self.play(FadeIn(sm[0]), Create(sm[1]), run_time=0.6)
            for r in sm[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.1, 0.4))

        ws = VGroup(*[chip(f"WORKSHOP 11{L}", "#5DADE2", 22) for L in "AB"]).arrange(RIGHT, buff=0.25)
        nc = self.next_card(VGroup(T("first, the step-by-step workshops:", 24, GREY_A, BOLD), ws).arrange(DOWN, buff=0.2))
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nc], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

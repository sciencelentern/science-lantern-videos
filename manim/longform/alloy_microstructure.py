"""Inside a Piece of Steel: alloy microstructure from centimetres to atoms (16:9 long-form).

    cd manim/longform
    manim alloy_microstructure.py AlloyMicrostructure
    python ../tools/finish_video.py ../../videos/2026-12-10_alloy-microstructure_EN_16x9.mp4 \
        --clips media/videos/alloy_microstructure/1080p30/AlloyMicrostructure.mp4 \
        --srt   media/videos/alloy_microstructure/1080p30/AlloyMicrostructure.srt --caption-size 0.028
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService
from materials_draw import (micrograph, orientation_marks, needles_micrograph, wrench, dislocation_lattice,
                            dislocation_symbol, unit_cell, solid_solution, _shapely_to_vmob)
from shapely.geometry import box as sbox, Polygon as SPoly

GOLD_ = "#FFC94D"
CAP = dict(max_subcaption_len=58)

N = {
    "intro": "Pick up a steel wrench. It feels like one smooth, solid piece of metal. But zoom in, and you'll find "
             "a hidden world, built in layers, from centimeters down to single atoms. And every layer helps decide "
             "how strong, tough, or brittle the metal will be.",
    "macro": "At the macro scale, we see the part itself: its shape and its surface. This is where engineers measure "
             "properties like strength, hardness, and toughness. But to understand those numbers, we have to look inside.",
    "etch": "Cut the metal, polish it to a mirror finish, then etch it with a mild acid. Under an optical microscope, "
            "a pattern appears: a mosaic of grains.",
    "grain": "Each grain is a single crystal: a region where the atoms are stacked in one orientation. Neighboring "
             "grains are tilted differently, and where they meet, we find grain boundaries.",
    "size": "In many steels, grains are tens of micrometers across. A human hair is wider than several of them. "
            "And as we'll see, their size matters a lot.",
    "phases": "Look closer, and not every grain looks the same. In a plain carbon steel, the light grains are ferrite: "
              "almost pure iron, soft and ductile. The striped grains are pearlite.",
    "pearlite": "Pearlite is a stack of thin, alternating layers: ferrite, and cementite, a hard iron carbide. "
                "Each layer is only a fraction of a micrometer thick.",
    "carbon": "How much pearlite forms depends on the carbon content. A steel with zero point two percent carbon is "
              "about one quarter pearlite. At zero point six percent, it's about three quarters. "
              "Same elements, different recipe, different microstructure.",
    "disloc": "Now zoom down to the scale of nanometers. Here, the crystal isn't perfect. It contains line defects "
              "called dislocations: an extra half-plane of atoms squeezed into the lattice.",
    "glide": "When metal is bent, dislocations glide through the crystal, breaking and remaking one row of bonds "
             "at a time, like pushing a wrinkle across a rug. Each one that passes shifts the crystal by one atom "
             "spacing. That's why metals bend instead of shattering.",
    "pin": "And here's the secret of strength: anything that blocks dislocations makes the metal harder to deform. "
           "Grain boundaries stop them. Tiny hard particles, called precipitates, pin them in place.",
    "bcc": "Finally, the atomic scale. Iron atoms sit in a repeating pattern called a crystal lattice. At room "
           "temperature, ferrite is body-centered cubic: one atom at each corner of a cube, and one at its center. "
           "The cube is only about zero point two nine nanometers wide.",
    "fcc": "Heat iron above nine hundred and twelve degrees Celsius, and the atoms rearrange into a face-centered "
           "cubic lattice, with atoms on the corners and in the middle of every face. This is austenite, and it can "
           "dissolve far more carbon.",
    "solution": "Alloying atoms join the lattice in two ways. Small atoms like carbon squeeze into the gaps between "
                "iron atoms: an interstitial solid solution. Larger atoms like chromium or nickel take the place of "
                "iron atoms: a substitutional solid solution. Either way, they distort the lattice, and make "
                "dislocations harder to move.",
    "hallpetch": "Now let's connect the scales. Smaller grains mean more grain boundaries, and more obstacles for "
                 "dislocations. This is the Hall–Petch relation: yield strength rises with one over the square root "
                 "of the grain size.",
    "process": "And we control all of this through processing. Cool steel slowly, and you get soft ferrite and "
               "pearlite. Quench it in water, and the carbon gets trapped, forming martensite: extremely hard, "
               "but brittle.",
    "summary": "So a piece of metal isn't just a material. It's a structure, designed across scales: atoms, defects, "
               "phases, and grains. Change any one of them, and you change how the metal behaves. "
               "This is The Science Lantern.",
}
CAPS = {
    "carbon": "0.2% carbon: about 1/4 pearlite. 0.6% carbon: about 3/4. Same elements, different microstructure.",
    "bcc": "At room temperature, ferrite is body-centered cubic (BCC). The cube is only about 0.29 nm wide.",
    "fcc": "Above 912 °C, iron becomes face-centered cubic (FCC): austenite, which dissolves far more carbon.",
}


def rt(x, lo=0.3):
    return max(lo, x)


def badge(level, scale):
    t1 = Text(level, font_size=26, weight=BOLD, color=GOLD_)
    t2 = Text(scale, font_size=24, color=GREY_A)
    row = VGroup(t1, Text("·", font_size=26, color=GREY_B), t2).arrange(RIGHT, buff=0.18)
    bg = RoundedRectangle(width=row.width + 0.5, height=row.height + 0.3, corner_radius=0.18,
                          fill_color="#1A1F29", fill_opacity=0.9, stroke_color=GOLD_, stroke_width=2)
    return VGroup(bg, row.move_to(bg)).to_corner(UL, buff=0.35)


def scale_bar(length, label, anchor):
    bar = Line(ORIGIN, RIGHT * length, stroke_color=WHITE, stroke_width=6)
    ticks = VGroup(*[Line(UP * 0.1, DOWN * 0.1, stroke_width=4).move_to(bar.get_start() + RIGHT * x) for x in (0, length)])
    lbl = Text(label, font_size=24).next_to(bar, UP, buff=0.1)
    g = VGroup(bar, ticks, lbl)
    bgr = BackgroundRectangle(g, color="#000000", fill_opacity=0.55, buff=0.12)
    return VGroup(bgr, g).move_to(anchor, aligned_edge=DR)


def lamellae(width=11.5, height=5.2, ferrite=0.62, cementite=0.2, angle=14 * DEGREES, center=ORIGIN):
    frame = sbox(-width / 2, -height / 2, width / 2, height / 2)
    bg = Rectangle(width=width, height=height, fill_color="#D6D5CF", fill_opacity=1, stroke_width=0)
    bands = VGroup()
    period = ferrite + cementite
    d = np.array([np.cos(angle), np.sin(angle)])
    n = np.array([-d[1], d[0]])
    R = width
    for k in np.arange(-R, R, period):
        c = n * k
        wob = 0.05 * np.sin(k * 3.1)
        stripe = SPoly([c - d * R, c + d * R, c + d * R + n * (cementite + wob), c - d * R + n * (cementite + wob)])
        part = stripe.intersection(frame)
        if not part.is_empty and part.area > 1e-3:
            bands.add(_shapely_to_vmob(part, fill_color="#3C3C3C", fill_opacity=1, stroke_width=0))
    border = Rectangle(width=width, height=height, stroke_color=GREY_B, stroke_width=3)
    return VGroup(bg, bands, border).move_to(center)


class AlloyMicrostructure(VoiceoverScene):
    def say(self, key):
        return self.voiceover(text=N[key], subcaption=CAPS.get(key, N[key]), **CAP)

    def zoom_into(self, old, point, new, factor=9, run_time=1.8):
        new.save_state()
        new.scale(1 / factor).move_to(point).set_opacity(0)
        self.play(old.animate.scale(factor, about_point=point).set_opacity(0), Restore(new),
                  run_time=run_time, rate_func=smooth)
        self.remove(old)

    def swap_badge(self, new):
        self.play(Transform(self.badge, new), run_time=0.5)

    def construct(self):
        Text.set_default(font="Inter")
        self.set_speech_service(KokoroService(voice="af_heart", speed=1.0))

        # ---- Intro ---------------------------------------------------------------------------
        title = Text("Inside a Piece of Steel", font_size=60, weight=HEAVY, color=GOLD_).to_edge(UP, buff=0.5)
        sub = Text("from centimeters to atoms", font_size=32, color=GREY_A).next_to(title, DOWN, buff=0.2)
        wr = wrench(9.0).move_to(DOWN * 0.1)
        levels = ["part", "grains", "phases", "defects", "atoms"]
        sizes = ["cm", "100 µm", "1 µm", "10 nm", "0.1 nm"]
        chips = VGroup()
        for lv, sz in zip(levels, sizes):
            t = VGroup(Text(lv, font_size=28, weight=BOLD), Text(sz, font_size=22, color=GREY_B)).arrange(DOWN, buff=0.08)
            bg = RoundedRectangle(width=2.0, height=1.05, corner_radius=0.15, stroke_color=GOLD_, stroke_width=2,
                                  fill_color="#1A1F29", fill_opacity=1)
            chips.add(VGroup(bg, t.move_to(bg)))
        chips.arrange(RIGHT, buff=0.45).move_to(DOWN * 2.2)
        arrows = VGroup(*[Arrow(chips[i].get_right(), chips[i + 1].get_left(), buff=0.05, stroke_width=4,
                                max_tip_length_to_length_ratio=0.35, color=GREY_B) for i in range(4)])
        with self.say("intro") as t:
            self.play(Write(title), run_time=1.2)
            self.play(DrawBorderThenFill(wr), FadeIn(sub), run_time=2.0)
            self.wait(rt(t.duration * 0.4 - 3.2, 0))
            self.play(wr.animate.scale(0.75).shift(UP * 0.5), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.25),
                      LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.25), run_time=2.2)

        # ---- Macro ----------------------------------------------------------------------------
        self.badge = badge("MACRO", "~10 cm")
        props = VGroup(*[Text(p, font_size=34, weight=BOLD) for p in ("strength", "hardness", "toughness")])
        props.arrange(RIGHT, buff=1.2).move_to(UP * 2.3)
        prop_arrows = VGroup(*[Arrow(p.get_bottom(), wr.get_top() + RIGHT * x, buff=0.15, color=GREY_B, stroke_width=4)
                               for p, x in zip(props, (-2.5, 0, 2.5))])
        with self.say("macro") as t:
            self.play(FadeOut(VGroup(title, sub, chips, arrows)), run_time=0.6)
            self.play(wr.animate.scale(1 / 0.75).move_to(DOWN * 0.3), FadeIn(self.badge), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in props], lag_ratio=0.3),
                      LaggedStart(*[GrowArrow(a) for a in prop_arrows], lag_ratio=0.3), run_time=1.8)
            self.wait(rt(t.duration * 0.75 - 3.4, 0))
            lens = VGroup(Circle(0.65, stroke_color=GOLD_, stroke_width=6),
                          Line(ORIGIN, DR * 0.7, stroke_color=GOLD_, stroke_width=10).shift(DR * 0.46))
            lens.move_to(wr[0].get_center() + DOWN * 0.3 + RIGHT * 0.6)
            self.play(FadeOut(props), FadeOut(prop_arrows), FadeIn(lens, scale=0.5), run_time=0.8)
            self.play(lens.animate.shift(LEFT * 0.6 + UP * 0.3), run_time=0.6)

        # ---- Grains (etched micrograph) ---------------------------------------------------------
        mg = micrograph(width=12.4, height=6.2, n=70, seed=3, center=DOWN * 0.1)
        polished = Rectangle(width=12.4, height=6.2, fill_color="#E9E9E6", fill_opacity=1,
                             stroke_color=GREY_B, stroke_width=3).move_to(DOWN * 0.1)
        shine = polished.copy().set_fill(opacity=0).set_stroke(width=0)
        sbar = scale_bar(1.8, "50 µm", polished.get_corner(DR) + UL * 0.25)
        steps = VGroup(*[Text(s, font_size=30, weight=BOLD) for s in ("cut", "polish", "etch")])
        step_row = VGroup(steps[0], Text("→", font_size=30), steps[1], Text("→", font_size=30), steps[2]).arrange(RIGHT, buff=0.3)
        step_bg = BackgroundRectangle(step_row, color="#000000", fill_opacity=0.6, buff=0.15)
        step_g = VGroup(step_bg, step_row).move_to(UP * 2.65)
        with self.say("etch") as t:
            self.zoom_into(VGroup(wr, lens), lens.get_center(), polished, factor=10, run_time=1.6)
            self.swap_badge(badge("MICRO", "~100 µm"))
            self.play(FadeIn(step_g), run_time=0.5)
            for k in (0, 2, 4):
                self.play(step_row[k].animate.set_color(GOLD_), run_time=0.35)
            self.add(mg[0]); self.bring_to_front(polished)
            self.play(FadeOut(polished), Create(mg[2]), FadeIn(mg[3]), run_time=rt(t.duration * 0.45 - 1.0), lag_ratio=0.02)
            self.play(FadeIn(sbar), FadeOut(step_g), run_time=0.6)
        self.add(mg)

        om = orientation_marks(mg, seed=11, length=0.34)
        k_star = int(np.argmax([p.area for p in mg.polys]))
        hl = mg[0][k_star].copy().set_fill(GOLD_, opacity=0.45)
        one = Text("one grain = one crystal", font_size=30, weight=BOLD, color=GOLD_)
        one_bg = BackgroundRectangle(one, color="#000000", fill_opacity=0.7, buff=0.12)
        one_g = VGroup(one_bg, one).next_to(mg.centers[k_star], UP, buff=0.9)
        if one_g.get_right()[0] > 6.6:
            one_g.shift(LEFT * (one_g.get_right()[0] - 6.6))
        if one_g.get_top()[1] > 3.0:
            one_g.next_to(mg.centers[k_star], DOWN, buff=0.9)
        gb = Text("grain boundaries", font_size=30, weight=BOLD, color=GOLD_)
        gb_g = VGroup(BackgroundRectangle(gb, color="#000000", fill_opacity=0.7, buff=0.12), gb).move_to(UP * 2.55 + LEFT * 3.5)
        with self.say("grain") as t:
            self.play(LaggedStart(*[FadeIn(m) for m in om], lag_ratio=0.02), run_time=2.0)
            self.play(FadeIn(hl), FadeIn(one_g), run_time=0.8)
            self.wait(rt(t.duration * 0.55 - 2.8, 0))
            self.play(FadeOut(one_g), FadeOut(hl), mg[2].animate.set_stroke(GOLD_, width=4), FadeIn(gb_g), run_time=0.8)
            self.play(mg[2].animate.set_stroke("#2B2B2B", width=2), run_time=rt(t.duration * 0.2))

        poly = mg.polys[k_star]
        x0, y0, x1, y1 = poly.bounds
        cy = mg.centers[k_star][1]
        dim = DoubleArrow([x0 + 0.08, cy, 0] + mg[3].get_center(), [x1 - 0.08, cy, 0] + mg[3].get_center(),
                          buff=0, color=GOLD_, stroke_width=5, tip_length=0.2)
        dlab = Text(f"≈ {round((x1 - x0) / 1.8 * 50 / 5) * 5} µm", font_size=28, weight=BOLD, color=GOLD_)
        dlab_g = VGroup(BackgroundRectangle(dlab, color="#000000", fill_opacity=0.7, buff=0.1), dlab).next_to(dim, UP, buff=0.12)
        hair_w = 1.8 * 70 / 50
        hair_raw = Rectangle(width=16, height=hair_w).rotate(-18 * DEGREES).move_to(mg[3].get_center() + DOWN * 0.3)
        hair = Intersection(hair_raw, mg[3].copy(), fill_color="#6E4B2A", fill_opacity=0.55, stroke_color="#4A3018", stroke_width=3)
        hair_l = Text("human hair ≈ 70 µm", font_size=28, weight=BOLD)
        hair_lg = VGroup(BackgroundRectangle(hair_l, color="#000000", fill_opacity=0.7, buff=0.1), hair_l).move_to(DOWN * 2.6 + LEFT * 4.0)
        with self.say("size") as t:
            self.play(FadeOut(gb_g), FadeOut(om), GrowFromCenter(dim), FadeIn(dlab_g), run_time=0.9)
            self.wait(rt(t.duration * 0.25 - 0.9, 0))
            self.play(FadeIn(hair, shift=LEFT * 2), FadeIn(hair_lg), run_time=1.0)
            self.wait(rt(t.duration * 0.5 - 1.0, 0))
            self.play(FadeOut(hair), FadeOut(hair_lg), FadeOut(dim), FadeOut(dlab_g), run_time=0.6)

        # ---- Phases: ferrite + pearlite ---------------------------------------------------------
        fp = micrograph(width=12.4, height=6.2, n=60, seed=8, pearlite_frac=0.3, spacing=0.07, center=DOWN * 0.1)
        fi = next(i for i, p in enumerate(fp.is_pearlite) if not p and fp.polys[i].area > 0.8)
        pi_ = max((i for i, p in enumerate(fp.is_pearlite) if p), key=lambda i: fp.polys[i].area)

        def tag(txt, target, direction, color=GOLD_):
            lbl = Text(txt, font_size=30, weight=BOLD, color=color)
            g = VGroup(BackgroundRectangle(lbl, color="#000000", fill_opacity=0.75, buff=0.12), lbl)
            g.move_to(target + direction)
            arr = Arrow(g.get_edge_center(-direction / np.linalg.norm(direction)), target, buff=0.05, color=color, stroke_width=5)
            return VGroup(g, arr)

        t_fer = tag("ferrite: soft, ductile", fp.centers[fi], np.array([0, 1.4, 0]) if fp.centers[fi][1] < 1 else np.array([0, -1.4, 0]), "#7FDBFF")
        t_pea = tag("pearlite", fp.centers[pi_], np.array([0, 1.4, 0]) if fp.centers[pi_][1] < 1 else np.array([0, -1.4, 0]))
        with self.say("phases") as t:
            self.play(FadeOut(mg), FadeIn(fp), run_time=1.0)
            self.wait(rt(t.duration * 0.25 - 1.0, 0))
            self.play(FadeIn(t_fer), run_time=0.7)
            self.wait(rt(t.duration * 0.45 - 0.7, 0))
            self.play(FadeIn(t_pea), run_time=0.7)

        lam = lamellae(center=DOWN * 0.1)
        bar2 = scale_bar(1.65, "0.5 µm", lam.get_corner(DR) + UL * 0.25)
        lab_f = tag("ferrite (α-Fe)", lam.get_center() + LEFT * 3.2 + UP * 0.05, np.array([0, 2.0, 0]), "#7FDBFF")
        lab_c = tag("cementite (Fe₃C): hard carbide", lam.get_center() + RIGHT * 2.1 + DOWN * 0.55, np.array([0, -1.5, 0]))
        with self.say("pearlite") as t:
            self.play(FadeOut(t_fer), FadeOut(t_pea), FadeOut(sbar), run_time=0.4)
            self.zoom_into(fp, fp.centers[pi_], lam, factor=12, run_time=1.6)
            self.swap_badge(badge("MICRO", "~1 µm"))
            self.play(FadeIn(lab_f), run_time=0.6)
            self.play(FadeIn(lab_c), FadeIn(bar2), run_time=0.6)

        lo = micrograph(width=6.0, height=4.2, n=34, seed=21, pearlite_frac=0.26, spacing=0.06, center=LEFT * 3.4 + DOWN * 0.1)
        hi = micrograph(width=6.0, height=4.2, n=34, seed=22, pearlite_frac=0.79, spacing=0.06, center=RIGHT * 3.4 + DOWN * 0.1)
        l_lo = VGroup(Text("0.2% carbon", font_size=34, weight=BOLD), Text("≈ 1/4 pearlite", font_size=28, color=GREY_A)).arrange(DOWN, buff=0.1).next_to(lo, UP, buff=0.25)
        l_hi = VGroup(Text("0.6% carbon", font_size=34, weight=BOLD), Text("≈ 3/4 pearlite", font_size=28, color=GREY_A)).arrange(DOWN, buff=0.1).next_to(hi, UP, buff=0.25)
        with self.say("carbon") as t:
            self.play(FadeOut(VGroup(lam, lab_f, lab_c, bar2)), run_time=0.6)
            self.swap_badge(badge("MICRO", "~100 µm"))
            self.play(FadeIn(lo), FadeIn(l_lo), run_time=0.9)
            self.wait(rt(t.duration * 0.35 - 2.0, 0))
            self.play(FadeIn(hi), FadeIn(l_hi), run_time=0.9)

        # ---- Nano: dislocations --------------------------------------------------------------
        X0 = ValueTracker(-0.3)
        A_LAT = 0.38
        lat = always_redraw(lambda: dislocation_lattice(X0.get_value(), a=A_LAT, cols=35, rows=15, radius=0.115,
                                                        center=UP * 0.05, highlight=GOLD_))
        core = always_redraw(lambda: dislocation_symbol(size=0.42).move_to([X0.get_value(), 0.05 - 0.02, 0]).set_z_index(5))
        slip = DashedLine(LEFT * 6.9 + UP * 0.05, RIGHT * 6.9 + UP * 0.05, color=GREY_B, dash_length=0.12, stroke_width=2)
        l_half = tag("extra half-plane", np.array([-0.3, 1.6, 0]), np.array([2.6, 1.0, 0]))
        l_core = tag("edge dislocation ⊥", np.array([-0.3, -0.1, 0]), np.array([-3.2, -1.6, 0]))
        with self.say("disloc") as t:
            self.play(FadeOut(VGroup(lo, hi, l_lo, l_hi)), run_time=0.6)
            self.swap_badge(badge("NANO", "~1 nm"))
            self.play(FadeIn(lat, lag_ratio=0.002), run_time=1.4)
            self.wait(rt(t.duration * 0.5 - 2.5, 0))
            self.play(FadeIn(core), FadeIn(l_core), run_time=0.7)
            self.play(FadeIn(l_half), run_time=0.7)

        shear_t = Arrow(LEFT * 2, RIGHT * 2, color=RED_C, stroke_width=8).move_to(UP * 3.2)
        shear_b = Arrow(RIGHT * 2, LEFT * 2, color=RED_C, stroke_width=8).move_to(DOWN * 3.0)
        rug = Text("like pushing a wrinkle across a rug", font_size=28, slant=ITALIC, color=GREY_A).move_to(UP * 3.2 + RIGHT * 3.6)
        with self.say("glide") as t:
            self.play(FadeOut(l_half), FadeOut(l_core), FadeIn(slip), GrowArrow(shear_t), GrowArrow(shear_b), run_time=0.8)
            self.play(X0.animate.set_value(7.6), run_time=rt(t.duration * 0.55), rate_func=linear)
            self.play(FadeIn(rug), run_time=0.6)
            self.wait(rt(t.duration * 0.2, 0))

        prec = Circle(0.85, fill_color="#5B2C6F", fill_opacity=0.95, stroke_color="#D2B4DE", stroke_width=4).move_to(RIGHT * 2.6 + UP * 0.05).set_z_index(6)
        prec_l = tag("precipitate", prec.get_center(), np.array([1.8, 1.9, 0]), "#D2B4DE")
        pin_l = Text("pinned!", font_size=34, weight=BOLD, color=GOLD_)
        with self.say("pin") as t:
            self.play(FadeOut(rug), run_time=0.3)
            X0.set_value(-7.6)
            self.play(FadeIn(prec, scale=0.5), FadeIn(prec_l), run_time=0.8)
            self.play(X0.animate.set_value(1.45), run_time=rt(t.duration * 0.45), rate_func=rush_from)
            pin_l.next_to(np.array([1.45, 0.05, 0]), DOWN, buff=1.6)
            self.play(Flash(np.array([1.6, 0.05, 0]), color=GOLD_, flash_radius=0.5), FadeIn(pin_l), run_time=0.6)
            self.play(Wiggle(core, scale_value=1.2), run_time=0.8)

        # ---- Atomic: BCC -> FCC ------------------------------------------------------------------
        phi, mix = ValueTracker(0.5), ValueTracker(0.0)
        cell = always_redraw(lambda: unit_cell(mix.get_value(), phi=phi.get_value(), size=3.6, center=LEFT * 2.6 + DOWN * 0.2, atom_r=0.3))
        name = VGroup(Text("ferrite", font_size=44, weight=BOLD, color=GOLD_),
                      Text("body-centered cubic (BCC)", font_size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 3.4 + UP * 1.4)
        a_lbl = MathTex(r"a \approx 0.29\ \text{nm}", font_size=48).move_to(RIGHT * 3.0 + DOWN * 0.3)
        with self.say("bcc") as t:
            self.play(FadeOut(VGroup(lat, core, slip, shear_t, shear_b, prec, prec_l, pin_l)), run_time=0.6)
            self.swap_badge(badge("ATOMIC", "~0.1 nm"))
            self.play(FadeIn(cell), FadeIn(name), run_time=0.8)
            self.play(phi.animate.increment_value(1.4), run_time=rt(t.duration * 0.55), rate_func=linear)
            self.play(Write(a_lbl), phi.animate.increment_value(0.6), run_time=1.0, rate_func=linear)
            self.play(phi.animate.increment_value(0.6), run_time=rt(t.duration * 0.15), rate_func=linear)

        name2 = VGroup(Text("austenite", font_size=44, weight=BOLD, color="#5DADE2"),
                       Text("face-centered cubic (FCC)", font_size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(name, aligned_edge=LEFT)
        therm = VGroup(Text("> 912 °C", font_size=40, weight=BOLD, color=RED_C)).move_to(RIGHT * 3.0 + DOWN * 0.3)
        more_c = Text("dissolves far more carbon", font_size=30, color=GREY_A).move_to(RIGHT * 3.4 + DOWN * 1.4)
        with self.say("fcc") as t:
            self.play(FadeOut(a_lbl), FadeIn(therm, scale=1.3), phi.animate.increment_value(0.4), run_time=0.8, rate_func=linear)
            self.play(mix.animate.set_value(1), Transform(name, name2), phi.animate.increment_value(1.2),
                      run_time=rt(t.duration * 0.45), rate_func=linear)
            self.play(FadeIn(more_c), phi.animate.increment_value(0.5), run_time=0.8, rate_func=linear)
            self.play(phi.animate.increment_value(0.6), run_time=rt(t.duration * 0.3 - 1.6), rate_func=linear)

        ss_i = solid_solution("interstitial", a=0.6, cols=8, rows=6, seed=4, center=LEFT * 3.4 + DOWN * 0.3)
        ss_s = solid_solution("substitutional", a=0.6, cols=8, rows=6, seed=6, center=RIGHT * 3.4 + DOWN * 0.3)
        h_i = VGroup(Text("interstitial", font_size=36, weight=BOLD), Text("small C atoms in the gaps", font_size=26, color=GREY_A)).arrange(DOWN, buff=0.08).next_to(ss_i, UP, buff=0.3)
        h_s = VGroup(Text("substitutional", font_size=36, weight=BOLD), Text("Cr, Ni replace Fe atoms", font_size=26, color=GREY_A)).arrange(DOWN, buff=0.08).next_to(ss_s, UP, buff=0.3)
        with self.say("solution") as t:
            cell.clear_updaters()
            self.play(FadeOut(VGroup(cell, name, therm, more_c)), run_time=0.6)
            self.play(FadeIn(ss_i[0]), FadeIn(h_i), run_time=0.8)
            self.play(LaggedStart(*[GrowFromCenter(a) for a in ss_i[1]], lag_ratio=0.3), run_time=1.2)
            self.wait(rt(t.duration * 0.35 - 2.6, 0))
            self.play(FadeIn(ss_s[0]), FadeIn(h_s), run_time=0.8)
            self.play(LaggedStart(*[GrowFromCenter(a) for a in ss_s[1]], lag_ratio=0.3), run_time=1.2)
            self.wait(rt(t.duration * 0.3 - 2.0, 0))
            self.play(*[Indicate(a, color=GOLD_) for a in [*ss_i[1], *ss_s[1]]], run_time=1.0)

        # ---- Hall-Petch -------------------------------------------------------------------------------
        coarse = micrograph(width=5.4, height=3.0, n=12, seed=31, center=LEFT * 3.3 + UP * 1.1)
        fine = micrograph(width=5.4, height=3.0, n=90, seed=32, center=RIGHT * 3.3 + UP * 1.1, boundary_width=1.5)
        c_l = Text("coarse grains → weaker", font_size=28, color=GREY_A).next_to(coarse, DOWN, buff=0.15)
        f_l = Text("fine grains → stronger", font_size=28, color=GOLD_).next_to(fine, DOWN, buff=0.15)
        hp = MathTex(r"\sigma_y", "=", r"\sigma_0", "+", r"\frac{k}{\sqrt{d}}", font_size=72).move_to(DOWN * 1.9)
        hp[4].set_color(GOLD_)
        hp_name = Text("Hall–Petch relation", font_size=28, color=GREY_B).next_to(hp, LEFT, buff=0.6)
        d_note = Text("d = grain size", font_size=26, color=GREY_B).next_to(hp, RIGHT, buff=0.6)
        with self.say("hallpetch") as t:
            self.play(FadeOut(VGroup(ss_i, ss_s, h_i, h_s)), run_time=0.6)
            self.swap_badge(badge("CONNECTING", "the scales"))
            self.play(FadeIn(coarse), FadeIn(fine), run_time=0.9)
            self.play(FadeIn(c_l), FadeIn(f_l), run_time=0.6)
            self.wait(rt(t.duration * 0.4 - 2.6, 0))
            self.play(Write(hp), FadeIn(hp_name), FadeIn(d_note), run_time=1.6)
            self.play(Circumscribe(hp[4], color=GOLD_), run_time=1.0)

        ax = Axes(x_range=[0, 10, 2], y_range=[0, 1000, 200], x_length=5.6, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to(LEFT * 3.4 + DOWN * 0.1)
        ax_x = Text("time", font_size=26, color=GREY_B).next_to(ax, DOWN, buff=0.12)
        ax_y = Text("temperature", font_size=26, color=GREY_B).rotate(PI / 2).next_to(ax, LEFT, buff=0.12)
        slow = ax.plot(lambda x: 900 * np.exp(-0.25 * x) + 25, x_range=[0, 10], color="#5DADE2", stroke_width=6)
        fast = ax.plot(lambda x: 900 * np.exp(-6 * x) + 25, x_range=[0, 10], color=RED_C, stroke_width=6)
        s_l = Text("slow cooling", font_size=26, color="#5DADE2").move_to(ax.c2p(6.2, 420))
        f_l2 = Text("water quench", font_size=26, color=RED_C).move_to(ax.c2p(2.6, 860))
        out_fp = micrograph(width=4.6, height=2.3, n=26, seed=41, pearlite_frac=0.35, spacing=0.05, center=RIGHT * 3.6 + UP * 1.3)
        out_m = needles_micrograph(width=4.6, height=2.3, n=7, seed=9, needles_per=34, center=RIGHT * 3.6 + DOWN * 1.65)
        o1 = Text("ferrite + pearlite: soft, ductile", font_size=24, color="#5DADE2").next_to(out_fp, DOWN, buff=0.08)
        o2 = Text("martensite: very hard, brittle", font_size=24, color=RED_C).next_to(out_m, DOWN, buff=0.08)
        with self.say("process") as t:
            self.play(FadeOut(VGroup(coarse, fine, c_l, f_l, hp, hp_name, d_note)), run_time=0.6)
            self.swap_badge(badge("PROCESSING", "heat treatment"))
            self.play(Create(ax), FadeIn(ax_x), FadeIn(ax_y), run_time=0.8)
            self.play(Create(slow), FadeIn(s_l), run_time=1.2)
            self.play(FadeIn(out_fp), FadeIn(o1), run_time=0.7)
            self.wait(rt(t.duration * 0.4 - 3.3, 0))
            self.play(Create(fast), FadeIn(f_l2), run_time=1.0)
            self.play(FadeIn(out_m), FadeIn(o2), run_time=0.7)

        # ---- Summary ladder ----------------------------------------------------------------------
        thumbs = VGroup(
            wrench(2.2),
            micrograph(width=2.2, height=1.5, n=14, seed=51),
            lamellae(width=2.2, height=1.5, ferrite=0.16, cementite=0.06),
            dislocation_lattice(0.0, a=0.14, cols=15, rows=10, radius=0.045, highlight=GOLD_),
            unit_cell(0, size=1.2, atom_r=0.13),
        )
        for th in thumbs:
            th.scale_to_fit_height(min(th.height, 1.5))
        thumbs.arrange(RIGHT, buff=0.75).move_to(UP * 0.6)
        names = VGroup(*[Text(s, font_size=26, weight=BOLD) for s in ("part", "grains", "phases", "defects", "atoms")])
        for nm, th in zip(names, thumbs):
            nm.next_to(th, DOWN, buff=0.3)
        tri = Text("processing → structure → properties", font_size=36, weight=BOLD, color=GOLD_).move_to(DOWN * 1.9)
        brand = Text("The Science Lantern", font_size=40, weight=BOLD, color=GOLD_).move_to(UP * 2.9)
        with self.say("summary") as t:
            self.play(FadeOut(VGroup(ax, ax_x, ax_y, slow, fast, s_l, f_l2, out_fp, out_m, o1, o2, self.badge)), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(th, shift=UP * 0.2) for th in reversed(thumbs)], lag_ratio=0.25),
                      LaggedStart(*[FadeIn(nm) for nm in reversed(names)], lag_ratio=0.25), run_time=2.4)
            self.wait(rt(t.duration * 0.45 - 3.0, 0))
            self.play(Write(tri), run_time=1.4)
            self.wait(rt(t.duration * 0.4 - 2.2, 0))
            self.play(FadeIn(brand, shift=DOWN * 0.2), run_time=0.8)
        self.wait(1.5)

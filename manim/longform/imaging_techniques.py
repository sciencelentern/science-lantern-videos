"""How We See Inside Materials: optical microscopy, SEM (SE, BSE, EDS, EBSD) and XRD (16:9 long-form).

    cd manim/longform
    manim imaging_techniques.py ImagingTechniques
    python ../tools/finish_video.py ../../videos/2026-12-11_microstructure-imaging_EN_16x9.mp4 \
        --clips media/videos/imaging_techniques/1080p30/ImagingTechniques.mp4 \
        --srt   media/videos/imaging_techniques/1080p30/ImagingTechniques.srt --caption-size 0.028
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService
from materials_draw import micrograph, ETCH_LIGHT
from shapely.geometry import Point as SPoint

GOLD_ = "#FFC94D"
BEAM = "#7FDBFF"
SE_C = "#58D68D"
BSE_C = "#F5B041"
XR_C = "#EC7063"
METAL = "#5D6D7E"
CAP = dict(max_subcaption_len=58)

N = {
    "intro": "In the last video, we zoomed into a piece of steel, and found grains, phases, and defects. "
             "But how do scientists actually see those things? Today: the tools that let us look inside materials, "
             "from light microscopes, to electron beams, to X-rays.",
    "light": "Let's start with light. A metallographic microscope shines light down onto a polished, etched sample. "
             "Flat grain surfaces reflect the light straight back into the lens, so they look bright. The etched "
             "grooves at grain boundaries scatter it away, so they look dark.",
    "limit": "But light has a limit. Because of diffraction, a light microscope can't separate details much smaller "
             "than about half the wavelength of light: roughly two hundred nanometers. To see finer details, we need "
             "something with a much smaller wavelength. Electrons.",
    "sem": "This is a scanning electron microscope, or SEM. At the top, an electron gun emits electrons and "
           "accelerates them, typically with one to thirty kilovolts. Magnetic lenses focus them into a tiny spot, "
           "just a few nanometers wide. The whole column is kept under vacuum, so the electrons don't collide with air.",
    "scan": "Scan coils sweep this spot across the sample, line by line. At each point, a detector measures the signal "
            "coming back, and the computer turns it into one pixel. Point by point, the image builds up.",
    "volume": "When the beam hits the sample, the electrons don't just bounce off the surface. They scatter around "
              "inside, in a pear-shaped region called the interaction volume, often around a micrometer deep. "
              "Different signals escape from different depths, and each one tells us something different.",
    "se": "First, secondary electrons. These are low-energy electrons knocked out of the sample's own atoms. They're "
          "so weak that only those created in the top few nanometers can escape. So they reveal the surface: its "
          "bumps, edges, and texture. Slopes and edges release more of them, which is why edges look bright, and why "
          "SEM images look so three-dimensional.",
    "bse": "Second, backscattered electrons. These are beam electrons that bounce back out after being deflected by "
           "atomic nuclei. Heavy atoms, with more protons, send many more of them back. So in a backscattered image, "
           "regions rich in heavy elements look bright, and light elements look dark. It's a map of composition.",
    "eds": "Third, X-rays. When a beam electron knocks an electron out of an inner shell of an atom, an electron "
           "from a higher shell drops down to fill the hole, and releases the energy difference as an X-ray. "
           "That energy is a fingerprint of the element.",
    "spectrum": "An energy-dispersive spectroscopy detector, or EDS, sorts these X-rays by energy. Each peak reveals "
                "an element. In a stainless steel, we find iron, chromium, and nickel. And by scanning the beam, "
                "we can map where each element sits.",
    "ebsd": "There's one more trick. Tilt the sample to seventy degrees, and backscattered electrons diffract off "
            "the crystal planes, forming a pattern of bands on a phosphor screen: a Kikuchi pattern. Its geometry "
            "reveals exactly how that crystal is oriented. This is electron backscatter diffraction, or EBSD.",
    "ebsd_map": "Scan the whole surface, color each point by its orientation, and you get a map of every grain and "
                "how it's tilted. Each grain is one crystal, and now we can see them all.",
    "xrd": "Finally, X-ray diffraction, or XRD. Instead of an image, it tells us which crystal structures are present. "
           "A beam of X-rays hits the sample, and is scattered by the regular planes of atoms inside it.",
    "bragg": "Waves reflected from neighboring planes travel slightly different distances. Only at certain angles "
             "does that extra path equal a whole number of wavelengths. Then the waves line up and reinforce each "
             "other. This is Bragg's law: n lambda equals two d sine theta.",
    "pattern": "The instrument sweeps the angle and records the intensity. Peaks appear exactly where Bragg's law is "
               "satisfied. Ferrite, which is body-centered cubic, gives one set of peaks. Austenite, face-centered "
               "cubic, gives a different set. Each phase has its own fingerprint, and the peak positions measure "
               "the spacing between atomic planes.",
    "summary": "So each technique answers a different question. Light microscopy shows grains and phases. Secondary "
               "electrons show the surface. Backscattered electrons show composition contrast. EDS tells us which "
               "elements are there. EBSD maps crystal orientation. And XRD identifies the crystal structures. "
               "Together, they let us see a material from every angle. This is The Science Lantern.",
}
CAPS = {
    "limit": "Diffraction limits light microscopes to details of about half the wavelength: ~200 nm.",
    "sem": "A scanning electron microscope (SEM): electrons accelerated by 1–30 kV, focused to a spot a few nm wide, in vacuum.",
    "volume": "Inside the sample, electrons scatter in a pear-shaped interaction volume, often ~1 µm deep.",
    "bragg": "Only at certain angles do the waves line up. Bragg's law: nλ = 2d sin θ.",
}


def rt(x, lo=0.3):
    return max(lo, x)


def label(txt, size=26, color=WHITE, weight=NORMAL):
    return Text(txt, font_size=size, color=color, weight=weight)


def chapter(num, name):
    n = Text(f"{num:02d}", font_size=30, weight=BOLD, color=GOLD_)
    t = Text(name, font_size=30, weight=BOLD)
    row = VGroup(n, t).arrange(RIGHT, buff=0.25)
    bg = RoundedRectangle(width=row.width + 0.5, height=row.height + 0.3, corner_radius=0.18,
                          fill_color="#1A1F29", fill_opacity=0.9, stroke_color=GOLD_, stroke_width=2)
    return VGroup(bg, row.move_to(bg)).to_corner(UR, buff=0.3)


def coil(w=0.9, h=0.5):
    box = Rectangle(width=w, height=h, fill_color="#B9770E", fill_opacity=0.85, stroke_color="#7E5109", stroke_width=2)
    hatch = VGroup(*[Line(box.get_corner(DL) + RIGHT * x, box.get_corner(UL) + RIGHT * (x + 0.1),
                          stroke_color="#7E5109", stroke_width=2) for x in np.arange(0.08, w - 0.1, 0.14)])
    return VGroup(box, hatch)


def lens_pair(gap, y, w=0.9, h=0.5, x=0):
    return VGroup(coil(w, h).move_to([x - gap / 2 - w / 2, y, 0]), coil(w, h).move_to([x + gap / 2 + w / 2, y, 0]))


def random_walks(n, start, surface_y, scale=1.0, seed=3, steps=(14, 34)):
    """Toy Monte-Carlo electron trajectories. Returns list of (points, escaped)."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        p = np.array(start, dtype=float)
        ang = -PI / 2 + rng.normal(0, 0.05)
        pts = [p.copy()]
        escaped = False
        for k in range(rng.integers(*steps)):
            ang += rng.normal(0, 0.55)
            step = scale * rng.uniform(0.08, 0.16) * (1 - k / 45)
            p = p + step * np.array([np.cos(ang), np.sin(ang), 0])
            if p[1] > surface_y:
                p[1] = surface_y + 0.25 * scale
                pts.append(p.copy())
                escaped = True
                break
            pts.append(p.copy())
        out.append((pts, escaped))
    return out


class ImagingTechniques(VoiceoverScene):
    def say(self, key):
        return self.voiceover(text=N[key], subcaption=CAPS.get(key, N[key]), **CAP)

    def set_chapter(self, num, name):
        new = chapter(num, name)
        if getattr(self, "chap", None) is None:
            self.chap = new
            self.play(FadeIn(new), run_time=0.4)
        else:
            self.play(Transform(self.chap, new), run_time=0.4)

    def construct(self):
        Text.set_default(font="Inter")
        self.set_speech_service(KokoroService(voice="af_heart", speed=1.0))
        self.chap = None

        # ---- Intro ---------------------------------------------------------------------------------
        title = Text("How We See Inside Materials", font_size=58, weight=HEAVY, color=GOLD_).to_edge(UP, buff=0.6)
        icons = VGroup()
        for name, col in (("light", "#F7DC6F"), ("electrons", BEAM), ("X-rays", XR_C)):
            orb = VGroup(Circle(0.75, fill_color=col, fill_opacity=0.18, stroke_color=col, stroke_width=4),
                         Text(name, font_size=30, weight=BOLD, color=col))
            icons.add(orb)
        icons[0][1].move_to(icons[0][0]); icons[1][1].move_to(icons[1][0]); icons[2][1].move_to(icons[2][0])
        for ic in icons:
            ic[0].scale_to_fit_width(ic[1].width + 0.6)
        icons.arrange(RIGHT, buff=1.0).move_to(DOWN * 0.2)
        prev = micrograph(width=4.0, height=2.2, n=18, seed=5, pearlite_frac=0.3, spacing=0.05).move_to(UP * 1.1)
        with self.say("intro") as t:
            self.play(Write(title), run_time=1.2)
            self.play(FadeIn(prev), run_time=0.8)
            self.wait(rt(t.duration * 0.55 - 2.0, 0))
            self.play(prev.animate.scale(0.6).to_edge(LEFT, buff=0.6).shift(UP * 0.3), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(i, scale=0.7) for i in icons], lag_ratio=0.4), run_time=2.0)

        # ---- 1. Light microscopy --------------------------------------------------------------------
        # microscope schematic (left)
        lamp = VGroup(Circle(0.3, fill_color="#F7DC6F", fill_opacity=1, stroke_width=0),
                      Circle(0.5, fill_color="#F7DC6F", fill_opacity=0.25, stroke_width=0)).move_to(LEFT * 6.0 + UP * 1.6)
        splitter = Line(LEFT * 0.45 + DOWN * 0.45, RIGHT * 0.45 + UP * 0.45, stroke_color=GREY_A, stroke_width=6).move_to(LEFT * 4.2 + UP * 1.6)
        objective = VGroup(Polygon([-0.5, 0.35, 0], [0.5, 0.35, 0], [0.3, -0.35, 0], [-0.3, -0.35, 0],
                                   fill_color=METAL, fill_opacity=1, stroke_width=0),
                           Ellipse(width=0.55, height=0.16, fill_color="#AED6F1", fill_opacity=0.9, stroke_width=0).shift(DOWN * 0.3)).move_to(LEFT * 4.2 + UP * 0.2)
        eyepiece = Rectangle(width=0.4, height=0.9, fill_color=METAL, fill_opacity=1, stroke_width=0).move_to(LEFT * 4.2 + UP * 2.9)
        stage = Rectangle(width=2.4, height=0.25, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to(LEFT * 4.2 + DOWN * 1.15)
        sample = Rectangle(width=1.2, height=0.2, fill_color=GREY_B, fill_opacity=1, stroke_width=0).next_to(stage, UP, buff=0)
        ray_in = Arrow(lamp.get_right(), splitter.get_center(), buff=0.1, color="#F7DC6F", stroke_width=5)
        ray_dn = Arrow(splitter.get_center(), sample.get_top(), buff=0.1, color="#F7DC6F", stroke_width=5)
        ray_up = Arrow(sample.get_top() + RIGHT * 0.15, eyepiece.get_bottom() + RIGHT * 0.15, buff=0.1, color=GOLD_, stroke_width=4)
        scope = VGroup(lamp, splitter, objective, eyepiece, stage, sample, ray_in, ray_dn, ray_up)
        scope_lbls = VGroup(label("lamp", 22).next_to(lamp, UP, buff=0.15), label("objective", 22).next_to(objective, RIGHT, buff=0.15),
                            label("eyepiece / camera", 22).next_to(eyepiece, RIGHT, buff=0.15), label("sample", 22).next_to(stage, DOWN, buff=0.15))
        # surface profile (right): flats with etched V grooves
        xs = np.linspace(-2.6, 2.6, 400)
        grooves = [-1.6, -0.2, 1.3]

        def h(x):
            return -sum(0.35 * np.exp(-((x - g) / 0.09) ** 2) for g in grooves)

        base_y = -0.6
        surf_pts = [np.array([x + 2.9, base_y + h(x), 0]) for x in xs]
        solid = Polygon(*surf_pts, [5.5, base_y - 1.6, 0], [0.3, base_y - 1.6, 0], fill_color="#AEB6BF", fill_opacity=1,
                        stroke_color=WHITE, stroke_width=3)
        rays = VGroup()
        for x in np.linspace(-2.4, 2.4, 13):
            top = np.array([x + 2.9, 2.2, 0]); hit = np.array([x + 2.9, base_y + h(x), 0])
            near = min(abs(x - g) for g in grooves)
            rays.add(Arrow(top, hit, buff=0, color="#F7DC6F", stroke_width=3, max_tip_length_to_length_ratio=0.06))
            if near < 0.15:
                sgn = 1 if any(x - g > 0 for g in grooves if abs(x - g) < 0.15) else -1
                rays.add(Arrow(hit, hit + np.array([sgn * 1.0, 0.8, 0]), buff=0, color=RED_C, stroke_width=3,
                               max_tip_length_to_length_ratio=0.15))
            else:
                rays.add(Arrow(hit, hit + UP * 1.6, buff=0, color=GOLD_, stroke_width=3, max_tip_length_to_length_ratio=0.1))
        strip = VGroup(*[Rectangle(width=5.2 / 80, height=0.4, stroke_width=0,
                                   fill_color=interpolate_color(ManimColor("#202020"), ManimColor("#E6E6E2"),
                                                                min(1, min(abs(x - g) for g in grooves) / 0.15)), fill_opacity=1)
                         .move_to([x + 2.9, -2.6, 0]) for x in np.linspace(-2.6, 2.6, 80)])
        strip_l = label("what you see", 22, GREY_B).next_to(strip, LEFT, buff=0.2)
        with self.say("light") as t:
            self.play(FadeOut(VGroup(title, icons, prev)), run_time=0.6)
            self.set_chapter(1, "Optical microscopy")
            self.play(FadeIn(VGroup(lamp, splitter, objective, eyepiece, stage, sample)), FadeIn(scope_lbls), run_time=1.0)
            self.play(GrowArrow(ray_in), run_time=0.5)
            self.play(GrowArrow(ray_dn), run_time=0.5)
            self.play(GrowArrow(ray_up), run_time=0.5)
            self.wait(rt(t.duration * 0.3 - 3.5, 0))
            self.play(FadeIn(solid), run_time=0.7)
            self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.04), run_time=rt(t.duration * 0.35))
            self.play(FadeIn(strip), FadeIn(strip_l), run_time=0.8)

        # ---- resolution limit -------------------------------------------------------------------------
        sep = ValueTracker(3.0)
        axr = Axes(x_range=[-4, 4, 1], y_range=[0, 1.3, 0.5], x_length=8, y_length=3.2, tips=False,
                   axis_config={"color": GREY_B, "include_ticks": False}).move_to(UP * 0.4)
        w_ = 0.75
        curve = always_redraw(lambda: axr.plot(
            lambda x: np.exp(-((x - sep.get_value() / 2) / w_) ** 2) + np.exp(-((x + sep.get_value() / 2) / w_) ** 2),
            x_range=[-4, 4, 0.02], color=GOLD_, stroke_width=6))
        status = always_redraw(lambda: label("two points: resolved" if sep.get_value() > 1.3 else "two points: blurred into one",
                                             30, SE_C if sep.get_value() > 1.3 else RED_C, BOLD).move_to(UP * 2.6))
        formula = MathTex(r"d_{\min} \approx \frac{\lambda}{2} \approx 200\ \text{nm}", font_size=60).move_to(DOWN * 2.0)
        with self.say("limit") as t:
            self.play(FadeOut(VGroup(scope, scope_lbls, solid, rays, strip, strip_l)), run_time=0.6)
            self.play(Create(axr), FadeIn(curve), FadeIn(status), run_time=0.8)
            self.play(sep.animate.set_value(0.6), run_time=rt(t.duration * 0.45), rate_func=smooth)
            self.play(Write(formula), run_time=1.2)
            self.wait(rt(t.duration * 0.2, 0))
            elec = label("→ electrons: λ ≈ 0.01 nm at 10 kV", 30, BEAM, BOLD).next_to(formula, RIGHT, buff=0.5)
            self.play(FadeIn(elec, shift=LEFT * 0.2), run_time=0.6)

        # ---- 2. SEM column -------------------------------------------------------------------------------
        cx = -3.3
        gun = VGroup(Polygon([cx - 0.5, 3.6, 0], [cx + 0.5, 3.6, 0], [cx + 0.35, 3.0, 0], [cx - 0.35, 3.0, 0],
                             fill_color=METAL, fill_opacity=1, stroke_width=0),
                     VMobject(stroke_color=GOLD_, stroke_width=4).set_points_as_corners([[cx - 0.12, 3.35, 0], [cx, 3.1, 0], [cx + 0.12, 3.35, 0]]))
        anode = VGroup(Line([cx - 0.9, 2.6, 0], [cx - 0.1, 2.6, 0]), Line([cx + 0.1, 2.6, 0], [cx + 0.9, 2.6, 0])).set_stroke(GREY_A, 8)
        cond = lens_pair(0.25, 1.8, x=cx)
        scanc = VGroup(Rectangle(width=0.3, height=0.45, fill_color="#8E44AD", fill_opacity=0.9, stroke_width=0).move_to([cx - 0.35, 0.95, 0]),
                       Rectangle(width=0.3, height=0.45, fill_color="#8E44AD", fill_opacity=0.9, stroke_width=0).move_to([cx + 0.35, 0.95, 0]))
        obj = lens_pair(0.2, 0.05, w=1.2, h=0.7, x=cx)
        samp = VGroup(Rectangle(width=2.0, height=0.25, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to([cx, -1.6, 0]),
                      Rectangle(width=2.6, height=0.3, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to([cx, -1.875, 0]))
        chamber = RoundedRectangle(width=4.6, height=6.4, corner_radius=0.3, stroke_color=GREY_C, stroke_width=3).move_to([cx, 0.9, 0])
        beam = Polygon([cx - 0.09, 3.05, 0], [cx + 0.09, 3.05, 0], [cx + 0.16, 1.8, 0], [cx + 0.05, 1.2, 0],
                       [cx + 0.2, 0.05, 0], [cx, -1.48, 0], [cx - 0.2, 0.05, 0], [cx - 0.05, 1.2, 0], [cx - 0.16, 1.8, 0],
                       fill_color=BEAM, fill_opacity=0.35, stroke_color=BEAM, stroke_width=1.5)
        etd = VGroup(Rectangle(width=0.8, height=0.45, fill_color="#145A32", fill_opacity=1, stroke_width=0),
                     Line(UP * 0.25, DOWN * 0.25, stroke_color=SE_C, stroke_width=4).shift(LEFT * 0.45)).move_to([cx + 1.55, -1.0, 0])
        lbl_x = cx + 2.6
        parts = [("electron gun", 3.3), ("anode: 1–30 kV", 2.6), ("condenser lens", 1.8), ("scan coils", 0.95),
                 ("objective lens", 0.05), ("SE detector", -1.0), ("sample", -1.6)]
        plbls = VGroup()
        for txt, y in parts:
            lb = label(txt, 24).move_to([lbl_x + 1.2, y, 0], aligned_edge=LEFT).shift(LEFT * 1.2)
            plbls.add(VGroup(DashedLine([cx + (1.0 if y > -0.6 else 1.1), y, 0], lb.get_left() + LEFT * 0.1, color=GREY_C,
                                        dash_length=0.08, stroke_width=2), lb))
        vac = label("vacuum", 24, GREY_B).next_to(chamber, DOWN, buff=0.12).shift(LEFT * 1.3)
        phase = ValueTracker(0)
        path_pts = [np.array([cx, 3.05, 0]), np.array([cx, -1.48, 0])]

        def electrons():
            g = VGroup()
            for k in range(7):
                f = (phase.get_value() + k / 7) % 1
                g.add(Dot(path_pts[0] + f * (path_pts[1] - path_pts[0]), radius=0.05, color=WHITE))
            return g

        e_dots = always_redraw(electrons)
        with self.say("sem") as t:
            self.play(FadeOut(VGroup(axr, curve, status, formula, elec)), run_time=0.6)
            curve.clear_updaters(); status.clear_updaters()
            self.set_chapter(2, "Scanning electron microscope")
            self.play(Create(chamber), FadeIn(VGroup(gun, anode, cond, scanc, obj, samp, etd)), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(p) for p in plbls[:2]], lag_ratio=0.3), run_time=0.8)
            self.add(e_dots)
            self.play(FadeIn(beam), phase.animate.increment_value(1.2), run_time=1.6, rate_func=linear)
            self.play(LaggedStart(*[FadeIn(p) for p in plbls[2:5]], lag_ratio=0.3), phase.animate.increment_value(1.2),
                      run_time=1.8, rate_func=linear)
            rest = rt(t.duration - 6.0)
            self.play(FadeIn(plbls[5:]), FadeIn(vac), phase.animate.increment_value(rest / 1.4), run_time=rest, rate_func=linear)

        # ---- raster scan building an image -------------------------------------------------------------
        mon = RoundedRectangle(width=6.0, height=3.9, corner_radius=0.15, fill_color="#111", fill_opacity=1,
                               stroke_color=GREY_B, stroke_width=4).move_to(RIGHT * 3.6 + UP * 0.7)
        mon_l = label("image on screen", 24, GREY_B).next_to(mon, DOWN, buff=0.12)
        img = micrograph(width=5.6, height=3.5, n=26, seed=12, pearlite_frac=0.0, center=mon.get_center())
        cols, rows = 44, 28
        pw, ph = 5.6 / cols, 3.5 / rows
        pixels = VGroup()
        off = img[3].get_center()
        rng = np.random.default_rng(1)
        for r in range(rows):
            for c in range(cols):
                x = -2.8 + (c + 0.5) * pw
                y = 1.75 - (r + 0.5) * ph
                pt = SPoint(x, y)
                k = next((i for i, p in enumerate(img.polys) if p.contains(pt)), 0)
                dist = img.polys[k].exterior.distance(pt)
                col = ManimColor(img[0][k].get_fill_color())
                if dist < 0.07:
                    col = ManimColor("#2B2B2B")
                col = interpolate_color(col, ManimColor("#000000"), rng.uniform(0, 0.12))
                pixels.add(Square(pw, stroke_width=0, fill_color=col, fill_opacity=0).move_to(off + np.array([x, y, 0])))
        prog = ValueTracker(0)

        def spot():
            p = prog.get_value() * rows * cols
            r, c = int(p // cols), p % cols
            x = cx - 0.85 + 1.7 * c / cols
            return VGroup(Dot([x, -1.47, 0], radius=0.07, color=WHITE),
                          Line([cx, 0.05, 0], [x, -1.47, 0], stroke_color=BEAM, stroke_width=3))

        spot_m = always_redraw(spot)

        def reveal(m, a):
            n = int(a * len(pixels))
            for i, px in enumerate(pixels):
                px.set_fill(opacity=1 if i < n else 0)

        with self.say("scan") as t:
            self.remove(e_dots)
            self.play(FadeOut(beam), FadeOut(plbls), FadeOut(vac), FadeIn(mon), FadeIn(mon_l), run_time=0.6)
            self.add(pixels, spot_m)
            self.play(prog.animate.set_value(1), UpdateFromAlphaFunc(pixels, reveal), run_time=rt(t.duration - 1.6), rate_func=linear)
            self.play(FadeIn(img), FadeOut(spot_m), run_time=0.8)
        self.remove(pixels)

        # ---- interaction volume ------------------------------------------------------------------------
        sy = 1.6
        mat = Rectangle(width=12, height=4.4, fill_color="#34495E", fill_opacity=1, stroke_width=0).move_to([0, sy - 2.2, 0])
        surf = Line([-6, sy, 0], [6, sy, 0], stroke_color=WHITE, stroke_width=4)
        inbeam = Polygon([-0.25, 3.6, 0], [0.25, 3.6, 0], [0.02, sy, 0], [-0.02, sy, 0], fill_color=BEAM, fill_opacity=0.5, stroke_width=0)
        walks = random_walks(70, [0, sy, 0], sy, scale=1.55, seed=7)
        traj = VGroup(*[VMobject(stroke_color=BSE_C if esc else BEAM, stroke_width=2, stroke_opacity=0.85).set_points_as_corners(pts)
                        for pts, esc in walks])
        pear = ParametricFunction(lambda u: np.array([1.6 * np.sin(u) * (0.55 + 0.45 * np.sin(u / 2)), sy - 2.3 * (1 - np.cos(u)) / 2 - 0.15 * np.sin(u), 0]),
                                  t_range=[0, TAU], stroke_color=GOLD_, stroke_width=4)
        um = VGroup(Line([4.3, sy, 0], [4.3, sy - 2.3, 0], stroke_width=4), Line([4.15, sy, 0], [4.45, sy, 0], stroke_width=4),
                    Line([4.15, sy - 2.3, 0], [4.45, sy - 2.3, 0], stroke_width=4))
        um_l = label("~1 µm", 28, WHITE, BOLD).next_to(um, RIGHT, buff=0.15)
        iv_l = label("interaction volume", 30, GOLD_, BOLD).move_to([-3.6, sy - 1.0, 0])
        with self.say("volume") as t:
            self.play(FadeOut(VGroup(chamber, gun, anode, cond, scanc, obj, samp, etd, mon, mon_l, img)), run_time=0.6)
            self.set_chapter(3, "Inside the sample")
            self.play(FadeIn(mat), Create(surf), FadeIn(inbeam), run_time=0.8)
            self.play(LaggedStart(*[Create(tr) for tr in traj], lag_ratio=0.03), run_time=rt(t.duration * 0.45))
            self.play(Create(pear), FadeIn(iv_l), run_time=1.0)
            self.play(FadeIn(um), FadeIn(um_l), run_time=0.6)

        # signals by depth
        se_band = Rectangle(width=3.6, height=0.12, fill_color=SE_C, fill_opacity=0.9, stroke_width=0).move_to([0, sy - 0.06, 0])
        zone_lbls = VGroup(
            label("secondary electrons: top few nm", 26, SE_C, BOLD).move_to([-3.6, 2.6, 0]),
            label("backscattered electrons: deeper", 26, BSE_C, BOLD).move_to([3.6, 2.6, 0]),
            label("X-rays: whole volume", 26, XR_C, BOLD).move_to([-3.6, sy - 2.0, 0]),
        )
        se_arrows = VGroup(*[CurvedArrow([x, sy, 0], [x * 2.2, sy + 1.1, 0], color=SE_C, stroke_width=4) for x in (-0.4, 0.4)])

        # ---- 3a. Secondary electrons ------------------------------------------------------------------
        # topography demo
        xs2 = np.linspace(-5.5, 5.5, 500)
        prof = lambda x: 0.9 * np.exp(-(x / 0.9) ** 2) + 0.5 * (np.tanh((x - 3.0) * 6) + 1) / 2
        slope = lambda x: (prof(x + 1e-3) - prof(x - 1e-3)) / 2e-3
        se_sig = lambda x: 1 / np.cos(np.arctan(slope(x))) + 0.9 * np.exp(-((x - 3.0) / 0.12) ** 2)
        py = -1.4
        prof_m = VMobject(stroke_color=WHITE, stroke_width=4).set_points_smoothly([np.array([x, py + prof(x), 0]) for x in xs2])
        prof_fill = Polygon(*[np.array([x, py + prof(x), 0]) for x in xs2[::5]], [5.5, py - 1.0, 0], [-5.5, py - 1.0, 0],
                            fill_color="#34495E", fill_opacity=1, stroke_width=0)
        sig_ax = Axes(x_range=[-5.5, 5.5, 1], y_range=[0, 3.2, 1], x_length=11, y_length=1.9, tips=False,
                      axis_config={"color": GREY_C, "include_ticks": False}).move_to(UP * 2.0)
        sig_l = label("SE signal", 24, SE_C).next_to(sig_ax, LEFT, buff=0.1).shift(UP * 0.4)
        xp = ValueTracker(-5.4)
        trace = always_redraw(lambda: sig_ax.plot(se_sig, x_range=[-5.45, max(-5.4, xp.get_value()), 0.02], color=SE_C, stroke_width=5))
        probe = always_redraw(lambda: VGroup(Line([xp.get_value(), 0.6, 0], [xp.get_value(), py + prof(xp.get_value()), 0], stroke_color=BEAM, stroke_width=4),
                                             Dot([xp.get_value(), py + prof(xp.get_value()), 0], radius=0.07, color=WHITE)))
        strip2 = VGroup(*[Rectangle(width=11 / 110, height=0.35, stroke_width=0,
                                    fill_color=interpolate_color(ManimColor("#222"), ManimColor("#F2F2F2"), np.clip((se_sig(x) - 1) / 1.2, 0, 1)), fill_opacity=1)
                          .move_to([x, -2.75, 0]) for x in np.linspace(-5.45, 5.45, 110)])
        edges_l = label("slopes and edges glow", 28, GOLD_, BOLD).move_to([0, 0.75, 0])
        with self.say("se") as t:
            self.play(FadeIn(se_band), FadeIn(zone_lbls[0]), *[Create(a) for a in se_arrows], run_time=1.0)
            self.wait(rt(t.duration * 0.3 - 1.0, 0))
            self.play(FadeOut(VGroup(mat, surf, inbeam, traj, pear, um, um_l, iv_l, se_band, se_arrows, zone_lbls[0])), run_time=0.6)
            self.set_chapter(4, "Secondary electrons (SE)")
            self.play(FadeIn(prof_fill), Create(prof_m), Create(sig_ax), FadeIn(sig_l), run_time=1.0)
            self.add(trace, probe)
            self.play(xp.animate.set_value(5.4), run_time=rt(t.duration * 0.5 - 1.6), rate_func=linear)
            self.play(FadeIn(strip2), FadeIn(edges_l), run_time=0.8)
        trace.clear_updaters(); probe.clear_updaters()

        # ---- 3b. Backscattered electrons ---------------------------------------------------------------
        def atom(Z_r, center, name):
            nuc = Circle(Z_r, fill_color="#E74C3C", fill_opacity=1, stroke_width=0).move_to(center)
            cloud = Circle(1.25, stroke_color=GREY_C, stroke_width=2, stroke_opacity=0.6).move_to(center)
            return VGroup(cloud, nuc, label(name, 28, WHITE, BOLD).next_to(cloud, DOWN, buff=0.15))

        light_a = atom(0.12, LEFT * 3.2 + UP * 0.9, "light atom (C, Z = 6)")
        heavy_a = atom(0.38, RIGHT * 3.2 + UP * 0.9, "heavy atom (Au, Z = 79)")
        rng = np.random.default_rng(4)

        def shots(a, n_back, n_total):
            c = a[1].get_center()
            g = VGroup()
            for k in range(n_total):
                x0 = c[0] + rng.uniform(-0.9, 0.9)
                start = np.array([x0, c[1] + 2.4, 0]); mid = np.array([x0 * 0.98 + c[0] * 0.02, c[1] + 0.1, 0])
                if k < n_back:
                    end = mid + np.array([rng.uniform(-1.4, 1.4), 2.0, 0])
                    col = BSE_C
                else:
                    end = mid + np.array([rng.uniform(-0.8, 0.8), -1.9, 0])
                    col = BEAM
                g.add(VMobject(stroke_color=col, stroke_width=3).set_points_as_corners([start, mid, end]))
            return g

        sh_l, sh_h = shots(light_a, 1, 9), shots(heavy_a, 6, 9)
        ax_z = Axes(x_range=[0, 85, 20], y_range=[0, 0.6, 0.2], x_length=4.6, y_length=2.6, tips=False,
                    axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": [0, 20, 40, 60, 80]},
                    y_axis_config={"numbers_to_include": [0.2, 0.4]}).move_to(RIGHT * 3.6 + DOWN * 0.2)
        eta = lambda Z: -0.0254 + 0.016 * Z - 1.86e-4 * Z ** 2 + 8.3e-7 * Z ** 3
        eta_c = ax_z.plot(eta, x_range=[3, 82], color=BSE_C, stroke_width=5)
        zl = label("atomic number Z", 22, GREY_B).next_to(ax_z, DOWN, buff=0.1)
        yl = label("fraction backscattered", 22, GREY_B).rotate(PI / 2).next_to(ax_z, LEFT, buff=0.1)
        pts = VGroup(*[VGroup(Dot(ax_z.c2p(Z, eta(Z)), color=WHITE, radius=0.06), label(s, 20).next_to(ax_z.c2p(Z, eta(Z)), UL, buff=0.05))
                       for Z, s in ((6, "C"), (13, "Al"), (26, "Fe"), (79, "Au"))])
        bse_img = micrograph(width=5.6, height=3.4, n=30, seed=17, center=LEFT * 3.4 + DOWN * 0.2)
        rng2 = np.random.default_rng(9)
        heavy_idx = set(rng2.choice(30, size=9, replace=False).tolist())
        for i, cell in enumerate(bse_img[0]):
            cell.set_fill("#E8E8E8" if i in heavy_idx else "#5D6166")
        bse_img[2].set_stroke("#3A3A3A", width=1)
        bse_l = VGroup(label("bright = heavy elements", 22, GOLD_, BOLD), label("dark = light elements", 22, GREY_B)).arrange(DOWN, buff=0.08).next_to(bse_img, DOWN, buff=0.12)
        with self.say("bse") as t:
            self.play(FadeOut(VGroup(prof_fill, prof_m, sig_ax, sig_l, trace, probe, strip2, edges_l)), run_time=0.6)
            self.set_chapter(5, "Backscattered electrons (BSE)")
            self.play(FadeIn(light_a), FadeIn(heavy_a), run_time=0.8)
            self.play(LaggedStart(*[Create(s) for s in sh_l], lag_ratio=0.15), LaggedStart(*[Create(s) for s in sh_h], lag_ratio=0.15),
                      run_time=rt(t.duration * 0.3))
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeOut(VGroup(light_a, heavy_a, sh_l, sh_h)), run_time=0.5)
            self.play(Create(ax_z), FadeIn(zl), FadeIn(yl), run_time=0.7)
            self.play(Create(eta_c), FadeIn(pts), run_time=1.2)
            self.play(FadeIn(bse_img), FadeIn(bse_l), run_time=1.0)

        # ---- 3c. X-rays / EDS ---------------------------------------------------------------------------
        ac = LEFT * 3.0 + UP * 0.5
        shells = VGroup(*[Circle(r, stroke_color=GREY_B, stroke_width=2).move_to(ac) for r in (0.8, 1.5, 2.2)])
        shell_l = VGroup(*[label(s, 24, GREY_B).move_to(ac + RIGHT * r + UP * 0.25) for s, r in (("K", 0.8), ("L", 1.5), ("M", 2.2))])
        nuc = Circle(0.25, fill_color="#E74C3C", fill_opacity=1, stroke_width=0).move_to(ac)
        eK = Dot(ac + LEFT * 0.8, radius=0.09, color=BEAM)
        eK2 = Dot(ac + RIGHT * 0.8, radius=0.09, color=BEAM)
        eL = VGroup(*[Dot(ac + 1.5 * np.array([np.cos(a), np.sin(a), 0]), radius=0.09, color=BEAM) for a in np.linspace(0.3, TAU + 0.3, 8)[:-1]])
        incoming = Dot(ac + LEFT * 4 + UP * 0.2, radius=0.1, color=WHITE)
        hole = Circle(0.12, stroke_color=RED_C, stroke_width=3).move_to(eK.get_center())
        wave = ParametricFunction(lambda u: ac + np.array([0.9 + u, 0.25 * np.sin(u * 9), 0]), t_range=[0, 3.2], color=XR_C, stroke_width=5)
        wave.rotate(0.35, about_point=ac + RIGHT * 0.9)
        xr_l = MathTex(r"E_{X\text{-ray}} = E_L - E_K", font_size=44, color=XR_C).move_to(RIGHT * 3.4 + UP * 2.2)
        ka_l = label("Kα line: unique for each element", 28, WHITE, BOLD).next_to(xr_l, DOWN, buff=0.3)
        with self.say("eds") as t:
            self.play(FadeOut(VGroup(ax_z, eta_c, zl, yl, pts, bse_img, bse_l)), run_time=0.6)
            self.set_chapter(6, "X-rays and EDS")
            self.play(FadeIn(shells), FadeIn(shell_l), FadeIn(nuc), FadeIn(eK), FadeIn(eK2), FadeIn(eL), run_time=0.8)
            self.play(FadeIn(incoming), run_time=0.3)
            self.play(incoming.animate.move_to(eK.get_center()), run_time=rt(t.duration * 0.12), rate_func=rush_into)
            self.play(eK.animate.move_to(ac + LEFT * 3.6 + DOWN * 1.5).set_opacity(0.5),
                      incoming.animate.move_to(ac + LEFT * 1.0 + DOWN * 2.4), FadeIn(hole), run_time=0.8)
            self.wait(rt(t.duration * 0.2, 0))
            dropper = eL[3]
            self.play(dropper.animate.move_to(hole.get_center()), FadeOut(hole), run_time=0.8)
            self.play(Create(wave), run_time=0.8)
            self.play(Write(xr_l), run_time=1.0)
            self.play(FadeIn(ka_l), run_time=0.6)

        ax_e = Axes(x_range=[0, 10, 1], y_range=[0, 1.15, 0.5], x_length=10.5, y_length=3.6, tips=False,
                    axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": list(range(0, 11, 2))},
                    y_axis_config={"include_ticks": False}).move_to(UP * 0.55)
        ex_l = label("X-ray energy (keV)", 24, GREY_B).next_to(ax_e, DOWN, buff=0.15)
        lines = [(0.573, 0.12), (0.705, 0.28), (0.851, 0.06), (5.41, 0.36), (5.95, 0.06), (6.40, 1.0), (7.06, 0.15),
                 (7.48, 0.13), (8.26, 0.03)]
        spec = lambda E: 0.04 * np.exp(-E / 4) * (E > 0.3) + sum(h * np.exp(-((E - e0) / (0.045 + 0.012 * e0)) ** 2) for e0, h in lines)
        Ep = ValueTracker(0.2)
        spec_m = always_redraw(lambda: ax_e.plot(spec, x_range=[0.2, max(0.25, Ep.get_value()), 0.01], color=XR_C, stroke_width=4))
        peak_l = VGroup(
            label("Fe Kα", 26, WHITE, BOLD).next_to(ax_e.c2p(6.40, 1.0), UP, buff=0.08),
            label("Cr Kα", 26, WHITE, BOLD).next_to(ax_e.c2p(5.41, 0.36), UP, buff=0.08).shift(LEFT * 0.3),
            label("Ni Kα", 26, WHITE, BOLD).next_to(ax_e.c2p(7.48, 0.13), UP, buff=0.08).shift(RIGHT * 0.25),
            label("Fe, Cr L", 22, GREY_A).next_to(ax_e.c2p(0.7, 0.28), UP, buff=0.08).shift(RIGHT * 0.3),
        )
        maps = VGroup()
        for i, (el, col) in enumerate((("Fe", "#E74C3C"), ("Cr", "#2ECC71"), ("Ni", "#3498DB"))):
            base = micrograph(width=2.6, height=1.9, n=14, seed=60, boundary_width=1)
            rngm = np.random.default_rng(70 + i)
            for k, cell in enumerate(base[0]):
                lvl = {0: 0.75, 1: 0.45, 2: 0.25}[i] + rngm.uniform(-0.07, 0.07)
                cell.set_fill(interpolate_color(ManimColor("#000"), ManimColor(col), lvl), opacity=1)
            base[2].set_stroke(col, width=2.5 if el == "Cr" else 0.8, opacity=0.9 if el == "Cr" else 0.3)
            maps.add(VGroup(base, label(el, 28, col, BOLD).next_to(base, UP, buff=0.08)))
        maps.arrange(RIGHT, buff=0.6).move_to(DOWN * 0.2 + RIGHT * 0.0)
        map_note = label("element maps: here chromium is enriched along the grain boundaries", 24, GREY_A).next_to(maps, DOWN, buff=0.2)
        with self.say("spectrum") as t:
            self.play(FadeOut(VGroup(shells, shell_l, nuc, eK, eK2, eL, incoming, wave, xr_l, ka_l)), run_time=0.6)
            self.play(Create(ax_e), FadeIn(ex_l), run_time=0.7)
            self.add(spec_m)
            self.play(Ep.animate.set_value(9.8), run_time=rt(t.duration * 0.4), rate_func=linear)
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in peak_l], lag_ratio=0.3), run_time=1.2)
            self.wait(rt(t.duration * 0.2 - 1.2, 0))
            spec_m.clear_updaters()
            self.play(FadeOut(VGroup(ax_e, ex_l, spec_m, peak_l)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in maps], lag_ratio=0.3), FadeIn(map_note), run_time=1.4)

        # ---- 4. EBSD ------------------------------------------------------------------------------------
        pivot = LEFT * 3.4 + DOWN * 0.6
        tilted = Rectangle(width=3.2, height=0.22, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(pivot).rotate(-70 * DEGREES)
        e_beam = Line(pivot + UP * 3.6, pivot, stroke_color=BEAM, stroke_width=6)
        screen = Line(pivot + RIGHT * 2.6 + UP * 1.6, pivot + RIGHT * 2.6 + DOWN * 1.0, stroke_color="#1ABC9C", stroke_width=10)
        cone = Polygon(pivot, pivot + RIGHT * 2.6 + UP * 1.4, pivot + RIGHT * 2.6 + DOWN * 0.8, fill_color=BSE_C, fill_opacity=0.25, stroke_width=0)
        tilt_l = label("sample tilted 70°", 24, WHITE).next_to(pivot, LEFT, buff=1.0).shift(DOWN * 0.9)
        scr_l = label("phosphor screen", 24, "#1ABC9C").next_to(screen, UP, buff=0.12)
        disc_c = RIGHT * 3.6 + UP * 0.4
        disc = Circle(2.1, fill_color="#0B3D2E", fill_opacity=1, stroke_color="#1ABC9C", stroke_width=4).move_to(disc_c)
        rngk = np.random.default_rng(13)
        from shapely.geometry import Point as SP, LineString as SL, Polygon as SPg
        from materials_draw import _shapely_to_vmob
        circle_s = SP(disc_c[0], disc_c[1]).buffer(2.05, resolution=64)
        band_fill, band_edges = VGroup(), VGroup()
        zone_axes = [disc_c + np.array([0.4, 0.5, 0]), disc_c + np.array([-0.9, -0.6, 0]), disc_c + np.array([1.0, -1.0, 0])]
        for za in zone_axes:
            for ang in rngk.uniform(0, PI, 3):
                d = np.array([np.cos(ang), np.sin(ang), 0]) * 5
                nrm = np.array([-np.sin(ang), np.cos(ang), 0]) * 0.13
                quad = SPg([(za - d - nrm)[:2], (za + d - nrm)[:2], (za + d + nrm)[:2], (za - d + nrm)[:2]]).intersection(circle_s)
                band_fill.add(_shapely_to_vmob(quad, fill_color="#76D7C4", fill_opacity=0.2, stroke_width=0))
                for sgn in (-1, 1):
                    seg = SL([(za - d + sgn * nrm)[:2], (za + d + sgn * nrm)[:2]]).intersection(circle_s)
                    if seg.geom_type == "LineString" and seg.length > 0.05:
                        (x1, y1), (x2, y2) = seg.coords[0], seg.coords[-1]
                        band_edges.add(Line([x1, y1, 0], [x2, y2, 0], stroke_color="#A3E4D7", stroke_width=2.5))
        kik_l = label("Kikuchi pattern", 28, "#1ABC9C", BOLD).next_to(disc, DOWN, buff=0.15)
        with self.say("ebsd") as t:
            self.play(FadeOut(VGroup(maps, map_note)), run_time=0.5)
            self.set_chapter(7, "EBSD: crystal orientation")
            self.play(FadeIn(tilted), Create(e_beam), FadeIn(tilt_l), run_time=0.9)
            self.play(Create(screen), FadeIn(scr_l), FadeIn(cone), run_time=0.9)
            self.wait(rt(t.duration * 0.3 - 1.8, 0))
            self.play(FadeIn(disc), run_time=0.5)
            self.play(FadeIn(band_fill), LaggedStart(*[Create(b) for b in band_edges], lag_ratio=0.03), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(kik_l), run_time=0.5)

        ipf = micrograph(width=7.0, height=4.4, n=40, seed=33, center=LEFT * 1.6 + DOWN * 0.1, boundary_width=1.5)
        rngo = np.random.default_rng(5)
        tri_c = RIGHT * 4.9 + UP * 0.1
        A_, B_, C_ = tri_c + np.array([-1.1, -0.9, 0]), tri_c + np.array([1.1, -0.9, 0]), tri_c + np.array([1.0, 1.0, 0])
        tri = VGroup()
        nsub = 12
        for i in range(nsub):
            for j in range(nsub - i):
                for flip in (0, 1):
                    if flip and j == nsub - i - 1:
                        continue
                    if not flip:
                        bs = [(i, j), (i + 1, j), (i, j + 1)]
                    else:
                        bs = [(i + 1, j), (i + 1, j + 1), (i, j + 1)]
                    pts_ = []
                    for (u, v) in bs:
                        w = nsub - u - v
                        pts_.append((u * B_ + v * C_ + w * A_) / nsub)
                    cu, cv = np.mean([b[0] for b in bs]) / nsub, np.mean([b[1] for b in bs]) / nsub
                    cw = 1 - cu - cv
                    rgb = np.array([cw, cu, cv]); rgb = rgb / rgb.max()
                    tri.add(Polygon(*pts_, stroke_width=0.5, stroke_color=rgb_to_color(rgb), fill_color=rgb_to_color(rgb), fill_opacity=1))
        tri_lbl = VGroup(label("001", 22).next_to(A_, DL, buff=0.05), label("101", 22).next_to(B_, DR, buff=0.05),
                         label("111", 22).next_to(C_, UR, buff=0.05))
        legend = label("color = orientation", 24, GREY_B).next_to(VGroup(tri, tri_lbl), DOWN, buff=0.25)
        with self.say("ebsd_map") as t:
            self.play(FadeOut(VGroup(tilted, e_beam, tilt_l, screen, scr_l, cone, disc, band_fill, band_edges, kik_l)), run_time=0.6)
            self.play(FadeIn(ipf), run_time=0.8)
            cols_ = []
            for cell in ipf[0]:
                u, v = rngo.dirichlet([1.2, 1.2, 1.2])[:2]
                w = 1 - u - v
                rgb = np.array([w, u, v]); rgb = rgb / rgb.max()
                cols_.append(rgb_to_color(rgb))
            self.play(LaggedStart(*[cell.animate.set_fill(c) for cell, c in zip(ipf[0], cols_)], lag_ratio=0.03),
                      run_time=rt(t.duration * 0.45))
            self.play(FadeIn(tri), FadeIn(tri_lbl), FadeIn(legend), run_time=0.8)

        # ---- 5. XRD -----------------------------------------------------------------------------------
        sc = DOWN * 0.9
        th = ValueTracker(20)
        R = 3.6

        def diffractometer():
            a = th.get_value() * DEGREES
            src = sc + R * np.array([-np.cos(a), np.sin(a), 0])
            det = sc + R * np.array([np.cos(a), np.sin(a), 0])
            tube = Rectangle(width=1.1, height=0.6, fill_color=METAL, fill_opacity=1, stroke_color=XR_C, stroke_width=3).rotate(-a).move_to(src)
            detc = Rectangle(width=0.8, height=0.5, fill_color="#1F618D", fill_opacity=1, stroke_color=BEAM, stroke_width=3).rotate(a).move_to(det)
            inc = Line(src, sc, stroke_color=XR_C, stroke_width=5)
            out = DashedLine(sc, det, stroke_color=XR_C, stroke_width=5, dash_length=0.15)
            arc = Arc(radius=1.1, start_angle=0, angle=a, arc_center=sc, color=GREY_B)
            tl = MathTex(r"\theta", font_size=36).move_to(sc + 1.45 * np.array([np.cos(a / 2), np.sin(a / 2), 0]))
            return VGroup(inc, out, tube, detc, arc, tl)

        stage_x = Rectangle(width=2.0, height=0.3, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(sc + DOWN * 0.15)
        dif = always_redraw(diffractometer)
        circ = DashedVMobject(Arc(radius=R, start_angle=0, angle=PI, arc_center=sc), num_dashes=50).set_stroke(GREY_D, 2)
        xl_ = VGroup(label("X-ray tube", 24, XR_C).move_to(LEFT * 5.2 + UP * 2.6), label("detector", 24, BEAM).move_to(RIGHT * 5.2 + UP * 2.6))
        with self.say("xrd") as t:
            self.play(FadeOut(VGroup(ipf, tri, tri_lbl, legend)), run_time=0.6)
            self.set_chapter(8, "X-ray diffraction (XRD)")
            self.play(FadeIn(stage_x), Create(circ), FadeIn(dif), FadeIn(xl_), run_time=1.0)
            self.play(th.animate.set_value(55), run_time=rt(t.duration * 0.45), rate_func=there_and_back_with_pause)
            self.play(th.animate.set_value(32), run_time=rt(t.duration * 0.35))
        dif.clear_updaters()

        # Bragg construction
        d_sp, a_sp = 1.1, 0.9
        plane_y = [0.6, 0.6 - d_sp, 0.6 - 2 * d_sp]
        atoms = VGroup(*[Dot([x, y, 0], radius=0.13, color="#9AA5B1") for y in plane_y for x in np.arange(-5.4, 5.5, a_sp)])
        planes = VGroup(*[DashedLine([-5.8, y, 0], [5.8, y, 0], color=GREY_D, dash_length=0.1) for y in plane_y])
        thb = ValueTracker(30)

        def bragg_rays():
            a = thb.get_value() * DEGREES
            g = VGroup()
            hits = [np.array([0.0, plane_y[0], 0]), np.array([0.0, plane_y[1], 0])]
            din = np.array([np.cos(a), -np.sin(a), 0]); dout = np.array([np.cos(a), np.sin(a), 0])
            for hit in hits:
                g.add(Line(hit - din * 5, hit, stroke_color=XR_C, stroke_width=4))
                g.add(Line(hit, hit + dout * 3.6, stroke_color=XR_C, stroke_width=4))
            # perpendiculars from the first hit point onto ray 2 mark the extra path 2 d sin(theta)
            extra = VGroup(Line(hits[1] - din * (d_sp * np.sin(a) / 1), hits[1], stroke_color=GOLD_, stroke_width=9),
                           Line(hits[1], hits[1] + dout * (d_sp * np.sin(a)), stroke_color=GOLD_, stroke_width=9))
            g.add(extra)
            return g

        rays_b = always_redraw(bragg_rays)
        dbrace = BraceBetweenPoints([-5.6, plane_y[1], 0], [-5.6, plane_y[0], 0], direction=LEFT, color=WHITE)
        d_lab = MathTex("d", font_size=42).next_to(dbrace, LEFT, buff=0.1)
        bragg = MathTex(r"n\lambda", "=", r"2d\sin\theta", font_size=66).move_to(UP * 2.55 + RIGHT * 2.6)
        bragg[2].set_color(GOLD_)
        extra_l = label("extra path = 2d sin θ", 26, GOLD_, BOLD).move_to(DOWN * 2.45 + RIGHT * 2.6)
        with self.say("bragg") as t:
            self.play(FadeOut(VGroup(stage_x, circ, dif, xl_)), run_time=0.6)
            self.play(FadeIn(atoms), FadeIn(planes), GrowFromCenter(dbrace), FadeIn(d_lab), run_time=1.0)
            self.add(rays_b)
            self.play(thb.animate.set_value(38), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(extra_l), run_time=0.6)
            self.play(Write(bragg), thb.animate.set_value(34), run_time=rt(t.duration * 0.25))
            self.play(Circumscribe(bragg, color=GOLD_), run_time=1.0)
        rays_b.clear_updaters()

        ax_x = Axes(x_range=[30, 90, 10], y_range=[0, 110, 50], x_length=11, y_length=3.5, tips=False,
                    axis_config={"color": GREY_B, "font_size": 22}, x_axis_config={"numbers_to_include": list(range(30, 91, 10))},
                    y_axis_config={"include_ticks": False}).move_to(UP * 0.4)
        x2l = MathTex(r"2\theta\ (^\circ)", font_size=32, color=GREY_B).next_to(ax_x, DOWN, buff=0.1)
        fer = [(44.67, 100, "(110)"), (65.02, 14, "(200)"), (82.33, 26, "(211)")]
        aus = [(43.58, 100, "(111)"), (50.79, 46, "(200)"), (74.68, 26, "(220)")]
        prof_ = lambda peaks: (lambda x: 2 + sum(h * np.exp(-((x - p) / 0.35) ** 2) for p, h, _ in peaks))
        tw = ValueTracker(30)
        fer_m = always_redraw(lambda: ax_x.plot(prof_(fer), x_range=[30, max(30.1, tw.get_value()), 0.05], color=GOLD_, stroke_width=4))
        fer_l = VGroup(*[label(hk, 20, GOLD_).next_to(ax_x.c2p(p, h + 2), UP, buff=0.06).shift(RIGHT * (0.32 if p < 45 else 0)) for p, h, hk in fer])
        aus_m = ax_x.plot(prof_(aus), x_range=[30, 90, 0.05], color="#5DADE2", stroke_width=4)
        aus_l = VGroup(*[label(hk, 20, "#5DADE2").next_to(ax_x.c2p(p, h + 2), UP, buff=0.06).shift(LEFT * (0.32 if p < 45 else 0)) for p, h, hk in aus])
        key = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=GOLD_, stroke_width=5), label("ferrite (BCC)", 24, GOLD_)).arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color="#5DADE2", stroke_width=5), label("austenite (FCC)", 24, "#5DADE2")).arrange(RIGHT, buff=0.15)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 4.6 + UP * 2.6)
        cu = label("Cu Kα, λ = 0.154 nm", 22, GREY_B).move_to(LEFT * 4.6 + UP * 2.6)
        with self.say("pattern") as t:
            self.play(FadeOut(VGroup(atoms, planes, dbrace, d_lab, rays_b, extra_l, bragg)), run_time=0.6)
            self.play(Create(ax_x), FadeIn(x2l), FadeIn(cu), run_time=0.8)
            self.add(fer_m)
            self.play(tw.animate.set_value(90), run_time=rt(t.duration * 0.3), rate_func=linear)
            self.play(FadeIn(fer_l), FadeIn(key[0]), run_time=0.6)
            fer_m.clear_updaters()
            self.wait(rt(t.duration * 0.1, 0))
            self.play(Create(aus_m), FadeIn(aus_l), FadeIn(key[1]), run_time=rt(t.duration * 0.25))

        # ---- Summary table ----------------------------------------------------------------------------------
        rows_ = [("Optical microscopy", "light", "grains, phases", "~0.2 µm"),
                 ("SEM: secondary e⁻", "electrons", "surface topography", "~1–5 nm"),
                 ("SEM: backscattered e⁻", "electrons", "composition (Z) contrast", "~10s of nm"),
                 ("EDS", "X-rays", "which elements, where", "~1 µm"),
                 ("EBSD", "diffracted e⁻", "crystal orientation", "~10s of nm"),
                 ("XRD", "X-rays", "crystal structure, phases", "bulk average")]
        head = ("technique", "probe / signal", "reveals", "resolution")
        colx = [-4.6, -1.3, 1.9, 5.3]
        tbl = VGroup()
        hrow = VGroup(*[label(hh, 24, GOLD_, BOLD).move_to([x, 2.55, 0]) for hh, x in zip(head, colx)])
        tbl.add(hrow, Line([-6.6, 2.25, 0], [6.6, 2.25, 0], stroke_color=GOLD_, stroke_width=2))
        for i, r in enumerate(rows_):
            y = 1.8 - i * 0.72
            tbl.add(VGroup(*[label(v, 24, WHITE, BOLD if j == 0 else NORMAL).move_to([x, y, 0]) for j, (v, x) in enumerate(zip(r, colx))]))
        brand = Text("The Science Lantern", font_size=34, weight=BOLD, color=GOLD_).move_to(DOWN * 2.6)
        with self.say("summary") as t:
            self.play(FadeOut(VGroup(ax_x, x2l, fer_m, fer_l, aus_m, aus_l, key, cu, self.chap)), run_time=0.6)
            self.play(FadeIn(tbl[0]), Create(tbl[1]), run_time=0.6)
            per = rt((t.duration * 0.85 - 1.2) / 6, 0.4)
            for r in tbl[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=per)
            self.play(FadeIn(brand), run_time=0.6)
        self.wait(1.5)

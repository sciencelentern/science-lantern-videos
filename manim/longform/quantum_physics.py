"""Quantum Physics, Simply: five ideas plus tunneling and everyday uses (16:9 long-form).

    cd manim/longform
    manim quantum_physics.py QuantumPhysics
    python ../tools/finish_video.py ../../videos/2026-12-14_quantum-physics-simply_EN_16x9.mp4 \
        --clips media/videos/quantum_physics/1080p30/QuantumPhysics.mp4 --srt media/videos/quantum_physics/1080p30/QuantumPhysics.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from lecture_kit import LectureScene, label, rt, boxed, GOLD, RED_M, GREEN_M, BLUE_M

ELEC = "#5DADE2"


def photon(color, freq, length=2.4, amp=0.22):
    """Wave packet: sine under a Gaussian envelope."""
    return ParametricFunction(lambda t: np.array([t, amp * np.exp(-(t / (length / 4)) ** 2) * np.sin(freq * t), 0]),
                              t_range=[-length / 2, length / 2, 0.01], color=color, stroke_width=4)


def photon_arrow(color, freq, start, end):
    d = np.array(end) - np.array(start)
    L = np.linalg.norm(d)
    w = ParametricFunction(lambda t: np.array([t, 0.16 * np.sin(freq * t), 0]), t_range=[0, L * 0.85, 0.01], color=color, stroke_width=4)
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.1).rotate(-PI / 2).move_to([L * 0.9, 0, 0])
    g = VGroup(w, tip).rotate(np.arctan2(d[1], d[0]), about_point=ORIGIN).shift(start)
    return g


class QuantumPhysics(LectureScene):
    N = {
        "intro": "Quantum physics has a reputation for being impossible to understand. But its core ideas can be "
                 "explained with a few simple pictures. Let's try.",
        "small": "Quantum physics describes the world at the smallest scales: atoms, electrons, and particles of light. "
                 "Down there, nature follows rules that look nothing like our everyday experience.",
        "quanta": "Idea one: energy comes in packets. In nineteen hundred, Max Planck found that light is given off in "
                  "tiny chunks, which we now call photons. The energy of each one depends on its color: E equals h "
                  "times f. Blue light comes in bigger packets than red.",
        "photo": "Einstein used this to explain a puzzle. Shine light on a metal, and electrons fly out, but only if each "
                 "photon carries enough energy. Dim blue light knocks electrons out. Bright red light, no matter how "
                 "intense, doesn't. What matters is the size of each packet.",
        "atoms": "Atoms follow the same rule. An electron in an atom can only have certain energies, like the steps of "
                 "a staircase, never in between. When it drops down a step, it gives off a photon of one exact color. "
                 "That's why every element glows with its own fingerprint of colors.",
        "slits": "Idea two: particles behave like waves. Fire electrons, one at a time, at a wall with two narrow slits. "
                 "You'd expect two stripes on the screen behind. Instead, dot by dot, a pattern of many stripes builds "
                 "up: an interference pattern, the signature of a wave.",
        "slits2": "Each electron seems to pass through both slits, like a wave, and interfere with itself. Yet it always "
                  "lands at a single point, like a particle.",
        "superpos": "Idea three: superposition. Before it's measured, a quantum object can be in a combination of "
                    "possibilities at once. Not secretly one or the other, but genuinely a mix of both, with definite "
                    "weights.",
        "measure": "Idea four: measurement. When we measure, we get just one result, and the weights tell us how often "
                   "each result appears. Quantum physics can't predict a single outcome, only the odds. But it predicts "
                   "those odds with astonishing precision.",
        "uncert": "Idea five: uncertainty. You can't know both the exact position and the exact momentum of a particle "
                  "at the same time. Squeeze a wave into a smaller region, and its momentum spreads out. This isn't a "
                  "flaw in our instruments. It's how nature works.",
        "tunnel": "And here's a strange consequence: tunneling. A particle can cross a barrier it doesn't have enough "
                  "energy to climb, because its wave leaks through. Tunneling helps the Sun fuse hydrogen, and it's how "
                  "flash memory chips store your data.",
        "uses": "Quantum physics isn't just theory. It explains why metals conduct and why glass is transparent. It gave "
                "us lasers, LEDs, transistors, solar cells, MRI scanners, and the atomic clocks behind GPS. Your phone is "
                "a quantum device.",
        "end": "So: energy comes in packets, particles behave like waves, things can be in superposition, measurement "
               "gives probabilities, and uncertainty is built in. Strange? Yes. But it's one of the most precisely "
               "tested theories in all of science. This is The Science Lantern.",
    }
    CAPS = {
        "quanta": "Idea 1: energy comes in packets. Planck (1900): light comes in photons with energy E = h·f. Blue packets are bigger than red.",
    }
    SOURCES = [
        "M. Planck, Annalen der Physik 4, 553 (1901): the energy quantum",
        "A. Einstein, Annalen der Physik 17, 132 (1905): light quanta and the photoelectric effect",
        "W. Heisenberg, Zeitschrift für Physik 43, 172 (1927): the uncertainty principle",
        "A. Tonomura et al., American Journal of Physics 57, 117 (1989): single-electron double-slit buildup",
        "R. P. Feynman, R. B. Leighton, M. Sands, The Feynman Lectures on Physics, Vol. III (1965)",
        "NIST Atomic Spectra Database: hydrogen emission lines",
    ]

    def construct(self):
        self.setup_lecture()

        # ---- Intro -------------------------------------------------------------------------------------
        title = Text("Quantum Physics, Simply", font_size=64, weight=HEAVY, color=GOLD).move_to(UP * 1.6)
        ideas = VGroup(*[VGroup(Circle(0.42, stroke_color=GOLD, stroke_width=3), Text(str(i), font_size=34, weight=BOLD, color=GOLD))
                         for i in range(1, 6)])
        for c in ideas:
            c[1].move_to(c[0])
        ideas.arrange(RIGHT, buff=0.6).move_to(DOWN * 0.6)
        ideas_l = label("five ideas, simple pictures", 28, GREY_A).next_to(ideas, DOWN, buff=0.4)
        with self.say("intro") as t:
            self.play(Write(title), run_time=1.4)
            self.play(LaggedStart(*[GrowFromCenter(c) for c in ideas], lag_ratio=0.2), FadeIn(ideas_l), run_time=rt(t.duration - 1.6))

        # ---- Scale --------------------------------------------------------------------------------------
        ax = NumberLine(x_range=[-11, 1, 1], length=12, include_numbers=False, color=GREY_B).move_to(DOWN * 0.6)
        marks = [(0, "you", "1 m"), (-5, "a cell", "10 µm"), (-7, "a virus", "100 nm"), (-10, "an atom", "0.1 nm")]
        mk = VGroup()
        for e, n, s in marks:
            p = ax.n2p(e)
            mk.add(VGroup(Dot(p, color=GOLD), label(n, 26, WHITE, BOLD).next_to(p, UP, buff=0.25), label(s, 22, GREY_B).next_to(p, DOWN, buff=0.25)))
        qzone = Rectangle(width=ax.n2p(-7.5)[0] - ax.n2p(-11)[0], height=2.2, fill_color=BLUE_M, fill_opacity=0.12, stroke_width=0).move_to(
            [(ax.n2p(-7.5)[0] + ax.n2p(-11)[0]) / 2, -0.6, 0])
        qz_l = label("quantum world", 30, BLUE_M, BOLD).next_to(qzone, UP, buff=0.15)
        with self.say("small") as t:
            self.play(FadeOut(VGroup(title, ideas, ideas_l)), run_time=0.6)
            self.play(Create(ax), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in mk], lag_ratio=0.3), run_time=rt(t.duration * 0.45))
            self.play(FadeIn(qzone), FadeIn(qz_l), run_time=1.0)

        # ---- 1. Quanta ------------------------------------------------------------------------------------
        red_p = photon(RED_M, 7, length=4.2, amp=0.45).move_to(LEFT * 3.6 + UP * 1.3)
        blue_p = photon(BLUE_M, 15, length=4.2, amp=0.45).move_to(LEFT * 3.6 + DOWN * 0.9)
        eq = MathTex("E", "=", "h", "f", font_size=96).move_to(RIGHT * 3.0 + UP * 1.6)
        eq[0].set_color(GOLD)
        hlab = label("h = Planck's constant, f = frequency (color)", 24, GREY_A).next_to(eq, DOWN, buff=0.3)
        bars = VGroup(Rectangle(width=0.8, height=1.0, fill_color=RED_M, fill_opacity=0.9, stroke_width=0),
                      Rectangle(width=0.8, height=1.7, fill_color=BLUE_M, fill_opacity=0.9, stroke_width=0)).arrange(RIGHT, buff=0.6, aligned_edge=DOWN).move_to(RIGHT * 3.0 + DOWN * 1.3)
        bar_l = VGroup(label("red", 22, RED_M).next_to(bars[0], DOWN, buff=0.1), label("blue", 22, BLUE_M).next_to(bars[1], DOWN, buff=0.1),
                       label("energy per photon", 22, GREY_B).next_to(bars, UP, buff=0.15))
        with self.say("quanta") as t:
            self.play(FadeOut(VGroup(ax, mk, qzone, qz_l)), run_time=0.6)
            self.set_chapter(1, "Energy comes in packets")
            self.play(Create(red_p), run_time=1.0)
            self.play(FadeIn(label("red light", 26, RED_M, BOLD).next_to(red_p, UP, buff=0.2)), Create(blue_p), FadeIn(label("blue light", 26, BLUE_M, BOLD).next_to(blue_p, UP, buff=0.2)), run_time=1.0)
            self.wait(rt(t.duration * 0.4 - 2.6, 0))
            self.play(Write(eq), FadeIn(hlab), run_time=1.2)
            self.play(GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN), FadeIn(bar_l), run_time=1.2)

        # ---- photoelectric ----------------------------------------------------------------------------------
        metal = Rectangle(width=0.6, height=4.0, fill_color="#95A5A6", fill_opacity=1, stroke_width=0).move_to(RIGHT * 0.6 + DOWN * 0.3)
        m_l = label("metal", 24, GREY_B).next_to(metal, DOWN, buff=0.1)
        blue_ph = VGroup(*[photon_arrow(BLUE_M, 26, [-5.5, y, 0], [0.25, y - 0.4, 0]) for y in (1.1,)])
        red_ph = VGroup(*[photon_arrow(RED_M, 12, [-5.5, y, 0], [0.25, y - 0.3, 0]) for y in (-0.4, -0.9, -1.4, -1.9)])
        e_out = VGroup(Dot(color=ELEC, radius=0.1).move_to(metal.get_right() + UP * 0.8))
        e_path = Arrow(metal.get_right() + UP * 0.8, metal.get_right() + UP * 1.8 + RIGHT * 3.0, buff=0, color=ELEC, stroke_width=4)
        lab_b = label("dim blue: electrons fly out ✓", 26, BLUE_M, BOLD).move_to(RIGHT * 4.0 + UP * 2.6 + LEFT * 0.6)
        lab_r = label("bright red: nothing ✗", 26, RED_M, BOLD).move_to(RIGHT * 4.0 + DOWN * 1.3)
        with self.say("photo") as t:
            self.clear()
            self.play(FadeIn(metal), FadeIn(m_l), run_time=0.6)
            self.wait(rt(t.duration * 0.2 - 1.2, 0))
            self.play(Create(blue_ph), run_time=1.0)
            self.play(FadeIn(e_out), GrowArrow(e_path), FadeIn(lab_b), e_out.animate.move_to(e_path.get_end()), run_time=1.0)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(LaggedStart(*[Create(r) for r in red_ph], lag_ratio=0.2), run_time=1.4)
            self.play(FadeIn(lab_r), Wiggle(metal, scale_value=1.02), run_time=1.0)

        # ---- atoms: energy levels and spectra ----------------------------------------------------------------
        lv_x = LEFT * 3.4
        levels = [0, 2.0, 2.7, 3.0]  # schematic (hydrogen-like spacing)
        base_y = -2.0
        lvl = VGroup(*[Line(lv_x + LEFT * 1.6 + UP * (base_y + y), lv_x + RIGHT * 1.6 + UP * (base_y + y), stroke_color=GREY_A, stroke_width=4)
                       for y in levels])
        lvl_l = VGroup(*[MathTex(f"n={i + 1}", font_size=30, color=GREY_B).next_to(l, LEFT, buff=0.15) for i, l in enumerate(lvl)])
        el = Dot(color=ELEC, radius=0.13).move_to(lvl[2].get_center())
        spec = Rectangle(width=6.0, height=0.8, fill_color=BLACK, fill_opacity=1, stroke_color=GREY_B, stroke_width=2).move_to(RIGHT * 3.0 + DOWN * 0.8)
        lines = [(656, "#FF2D2D"), (486, "#2DE1FF"), (434, "#4F5BFF"), (410, "#8A2DFF")]
        wl_x = lambda nm: spec.get_left()[0] + (nm - 380) / (700 - 380) * 6.0
        spec_lines = VGroup(*[Line([wl_x(nm), spec.get_bottom()[1] + 0.05, 0], [wl_x(nm), spec.get_top()[1] - 0.05, 0], stroke_color=c, stroke_width=6) for nm, c in lines])
        spec_nm = VGroup(*[label(str(nm), 18, GREY_B).next_to([wl_x(nm), spec.get_bottom()[1], 0], DOWN, buff=0.08) for nm, _ in lines])
        spec_t = VGroup(label("hydrogen's fingerprint", 28, GOLD, BOLD), label("(wavelengths in nm)", 20, GREY_B)).arrange(DOWN, buff=0.06).next_to(spec, UP, buff=0.35)
        with self.say("atoms") as t:
            self.play(FadeOut(VGroup(metal, m_l, blue_ph, red_ph, e_out, e_path, lab_b, lab_r)), run_time=0.6)
            self.play(LaggedStart(*[Create(l) for l in lvl], lag_ratio=0.2), FadeIn(lvl_l), FadeIn(el), run_time=1.2)
            self.wait(rt(t.duration * 0.3 - 1.8, 0))
            ph = photon_arrow("#FF2D2D", 14, lvl[1].get_right() + RIGHT * 0.2 + UP * 0.3, spec.get_left() + LEFT * 0.2 + UP * 0.3)
            self.play(el.animate.move_to(lvl[1].get_center()), Create(ph), run_time=1.0)
            self.play(FadeIn(spec), FadeIn(spec_t), Create(spec_lines[0]), FadeIn(spec_nm[0]), run_time=0.8)
            self.play(LaggedStart(*[Create(s) for s in spec_lines[1:]], lag_ratio=0.3), FadeIn(spec_nm[1:]), run_time=rt(t.duration * 0.25))

        # ---- 2. Double slit -----------------------------------------------------------------------------------
        wall_x, scr_x = -1.0, 4.6
        wall = VGroup(Line([wall_x, 2.6, 0], [wall_x, 0.45, 0]), Line([wall_x, 0.15, 0], [wall_x, -0.75, 0]),
                      Line([wall_x, -1.05, 0], [wall_x, -2.6, 0])).set_stroke(GREY_A, 8)
        screen = Line([scr_x, 2.6, 0], [scr_x, -2.6, 0], stroke_color=GREY_B, stroke_width=6)
        gun = VGroup(Rectangle(width=1.2, height=0.6, fill_color="#566573", fill_opacity=1, stroke_width=0), label("electrons", 20, GREY_A).shift(DOWN * 0.5)).move_to([-5.4, -0.3, 0])
        yc = -0.3
        pdf = lambda y: np.cos((y - yc) * 6.0) ** 2 * np.exp(-((y - yc) / 1.3) ** 2)
        ys = np.linspace(-2.5, 2.5, 2000)
        w = np.array([pdf(y) for y in ys]); w = w / w.sum()
        rng = np.random.default_rng(3)
        hits = rng.choice(ys, size=600, p=w)
        dots = VGroup(*[Dot([scr_x + 0.12 + rng.uniform(0, 0.25), y, 0], radius=0.03, color=ELEC) for y in hits])
        ghost = VGroup(*[Rectangle(width=0.35, height=0.5, fill_color=GREY_B, fill_opacity=0.25, stroke_width=0).move_to([scr_x + 0.3, y, 0]) for y in (0.3, -0.9)])
        ghost_l = label("expected: two stripes", 22, GREY_B).move_to([scr_x - 1.3, 2.3, 0])
        hist = VGroup()
        bins = np.linspace(-2.5, 2.5, 51)
        counts, _ = np.histogram(hits, bins)
        for k, c in enumerate(counts):
            hist.add(Rectangle(width=c / counts.max() * 1.3 + 0.001, height=0.1, fill_color=GOLD, fill_opacity=0.85, stroke_width=0)
                     .move_to([scr_x + 0.5, (bins[k] + bins[k + 1]) / 2, 0], aligned_edge=LEFT))
        got_l = label("observed: many stripes", 22, GOLD, BOLD).move_to([scr_x - 1.3, -2.3, 0])
        with self.say("slits") as t:
            self.play(FadeOut(VGroup(lvl, lvl_l, el, ph, spec, spec_t, spec_lines, spec_nm)), run_time=0.6)
            self.set_chapter(2, "Particles behave like waves")
            self.play(FadeIn(gun), Create(wall), Create(screen), run_time=1.0)
            self.play(FadeIn(ghost), FadeIn(ghost_l), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(d, scale=3) for d in dots], lag_ratio=0.004), run_time=rt(t.duration * 0.6))
            self.play(FadeOut(ghost), FadeIn(hist), FadeIn(got_l), run_time=0.9)

        waves = VGroup()
        for sy in (0.3, -0.9):
            for r in np.arange(0.5, 5.8, 0.45):
                waves.add(Arc(radius=r, start_angle=-PI / 2.6, angle=2 * PI / 2.6, arc_center=[wall_x, sy, 0], stroke_color=ELEC, stroke_width=2, stroke_opacity=0.5))
        clip_mask = Rectangle(width=6, height=6, fill_color="#0E1117", fill_opacity=1, stroke_width=0).move_to([scr_x + 3.1, 0, 0])
        both = label("wave: through both slits", 26, ELEC, BOLD).move_to([1.8, 2.75, 0])
        point = label("particle: lands at one point", 26, GOLD, BOLD).move_to([1.8, -2.65, 0])
        with self.say("slits2") as t:
            self.play(FadeOut(ghost_l), run_time=0.3)
            self.add(waves, clip_mask, screen, hist, dots, got_l)
            self.play(LaggedStart(*[Create(a) for a in waves], lag_ratio=0.03), FadeIn(both), run_time=rt(t.duration * 0.5))
            self.play(FadeIn(point), Indicate(dots[200], scale_factor=4, color=GOLD), run_time=1.0)

        # ---- 3. Superposition ------------------------------------------------------------------------------------
        oc = LEFT * 3.0 + DOWN * 0.3
        ax0 = Arrow(oc, oc + RIGHT * 2.4, buff=0, color=GREY_B, stroke_width=3)
        ax1 = Arrow(oc, oc + UP * 2.4, buff=0, color=GREY_B, stroke_width=3)
        l0 = label("result A", 24, GREY_A).next_to(ax0, DOWN, buff=0.1)
        l1 = label("result B", 24, GREY_A).next_to(ax1, LEFT, buff=0.1)
        ang = ValueTracker(0.0)
        state = always_redraw(lambda: Arrow(oc, oc + 2.1 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]), buff=0, color=GOLD, stroke_width=7))
        arc_q = Arc(radius=2.1, start_angle=0, angle=PI / 2, arc_center=oc, stroke_color=GREY_D, stroke_width=2)

        def weights():
            a = ang.get_value()
            pa, pb = np.cos(a) ** 2, np.sin(a) ** 2
            base = RIGHT * 2.4 + DOWN * 1.5
            ba = Rectangle(width=0.9, height=max(0.01, 2.8 * pa), fill_color=BLUE_M, fill_opacity=0.9, stroke_width=0).move_to(base + LEFT * 0.8, aligned_edge=DOWN)
            bb = Rectangle(width=0.9, height=max(0.01, 2.8 * pb), fill_color=RED_M, fill_opacity=0.9, stroke_width=0).move_to(base + RIGHT * 0.8, aligned_edge=DOWN)
            ta = label(f"A: {round(100 * pa)}%", 24, BLUE_M, BOLD).next_to(base + LEFT * 0.8, DOWN, buff=0.15)
            tb = label(f"B: {round(100 * pb)}%", 24, RED_M, BOLD).next_to(base + RIGHT * 0.8, DOWN, buff=0.15)
            return VGroup(ba, bb, ta, tb)

        wbars = always_redraw(weights)
        mix_l = label("a genuine mix of both", 30, GOLD, BOLD).move_to(RIGHT * 2.4 + UP * 2.2)
        with self.say("superpos") as t:
            self.play(FadeOut(VGroup(gun, wall, screen, dots, hist, got_l, waves, clip_mask, both, point)), run_time=0.6)
            self.set_chapter(3, "Superposition")
            self.play(GrowArrow(ax0), GrowArrow(ax1), FadeIn(l0), FadeIn(l1), Create(arc_q), FadeIn(state), FadeIn(wbars), run_time=1.0)
            self.play(ang.animate.set_value(PI / 2), run_time=rt(t.duration * 0.3))
            self.play(ang.animate.set_value(np.arctan(np.sqrt(0.3 / 0.7))), FadeIn(mix_l), run_time=rt(t.duration * 0.3))

        # ---- 4. Measurement -------------------------------------------------------------------------------------------
        counts = [0, 0]
        cnt_txt = always_redraw(lambda: VGroup(label(f"A seen {counts[0]} times", 26, BLUE_M, BOLD),
                                               label(f"B seen {counts[1]} times", 26, RED_M, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(RIGHT * 2.4 + UP * 2.2))
        with self.say("measure") as t:
            self.set_chapter(4, "Measurement")
            self.play(FadeOut(mix_l), FadeIn(cnt_txt), run_time=0.5)
            rng = np.random.default_rng(11)
            n = 14
            per = rt((t.duration * 0.85 - 0.5) / n / 2, 0.15)
            a0 = ang.get_value()
            for k in range(n):
                hit_a = rng.random() < 0.7
                target = 0.0 if hit_a else PI / 2
                self.play(ang.animate.set_value(target), run_time=per)
                counts[0 if hit_a else 1] += 1
                self.play(ang.animate.set_value(a0), run_time=per)
        cnt_txt.clear_updaters(); state.clear_updaters(); wbars.clear_updaters()

        # ---- 5. Uncertainty -------------------------------------------------------------------------------------------------
        sig = ValueTracker(1.2)
        axl = Axes(x_range=[-4, 4, 1], y_range=[-1.1, 1.1, 1], x_length=6, y_length=2.6, tips=False, axis_config={"color": GREY_C, "include_ticks": False}).move_to(LEFT * 3.4 + UP * 0.4)
        axr = Axes(x_range=[-4, 4, 1], y_range=[0, 1.1, 1], x_length=5, y_length=2.6, tips=False, axis_config={"color": GREY_C, "include_ticks": False}).move_to(RIGHT * 3.6 + UP * 0.4)
        packet = always_redraw(lambda: axl.plot(lambda x: np.exp(-(x / sig.get_value()) ** 2) * np.cos(7 * x), x_range=[-4, 4, 0.01], color=ELEC, stroke_width=4))
        env = always_redraw(lambda: axl.plot(lambda x: np.exp(-(x / sig.get_value()) ** 2), x_range=[-4, 4, 0.02], color=GOLD, stroke_width=2))
        mom = always_redraw(lambda: axr.plot(lambda k: np.exp(-(k * sig.get_value() / 2.2) ** 2), x_range=[-4, 4, 0.02], color=RED_M, stroke_width=5))
        pl = label("where it is (position)", 24, ELEC, BOLD).next_to(axl, DOWN, buff=0.2)
        ml = label("how it moves (momentum)", 24, RED_M, BOLD).next_to(axr, DOWN, buff=0.2)
        heis = MathTex(r"\Delta x \, \Delta p \ \geq \ \frac{\hbar}{2}", font_size=60, color=GOLD).move_to(DOWN * 2.2)
        with self.say("uncert") as t:
            self.play(FadeOut(VGroup(ax0, ax1, l0, l1, arc_q, state, wbars, cnt_txt)), run_time=0.6)
            self.set_chapter(5, "Uncertainty")
            self.play(Create(axl), Create(axr), FadeIn(packet), FadeIn(env), FadeIn(mom), FadeIn(pl), FadeIn(ml), run_time=1.0)
            self.play(sig.animate.set_value(0.35), run_time=rt(t.duration * 0.35))
            self.play(Write(heis), run_time=1.2)
            self.play(sig.animate.set_value(1.4), run_time=rt(t.duration * 0.25))
        packet.clear_updaters(); env.clear_updaters(); mom.clear_updaters()

        # ---- Tunneling ------------------------------------------------------------------------------------------------------
        bar = Rectangle(width=1.0, height=3.2, fill_color="#7F8C8D", fill_opacity=0.6, stroke_color=GREY_A, stroke_width=2).move_to(DOWN * 0.2)
        bx0, bx1 = -0.5, 0.5

        def psi(x):
            if x < bx0:
                return 1.0 * np.cos(6 * x)
            if x <= bx1:
                return np.cos(6 * bx0) * np.exp(-2.2 * (x - bx0))
            amp = abs(np.cos(6 * bx0)) * np.exp(-2.2 * (bx1 - bx0))
            return amp * np.cos(6 * (x - bx1) + 0.0) * 1.6
        tw = ValueTracker(-6)
        wave = always_redraw(lambda: FunctionGraph(lambda x: 0.2 + 0.9 * psi(x), x_range=[-6.5, max(-6.4, tw.get_value()), 0.01], color=ELEC, stroke_width=4))
        b_l = label("barrier", 22, GREY_A).next_to(bar, DOWN, buff=0.1)
        leak = label("the wave leaks through", 26, GOLD, BOLD).move_to(RIGHT * 3.6 + UP * 2.1)
        uses_t = VGroup(label("the Sun's fusion", 24, GREY_A), label("flash memory", 24, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(RIGHT * 3.6 + DOWN * 2.2)
        with self.say("tunnel") as t:
            self.play(FadeOut(VGroup(axl, axr, packet, env, mom, pl, ml, heis)), run_time=0.6)
            self.set_chapter(6, "Tunneling")
            self.play(FadeIn(bar), FadeIn(b_l), run_time=0.6)
            self.add(wave)
            self.play(tw.animate.set_value(6.5), run_time=rt(t.duration * 0.5), rate_func=linear)
            self.play(FadeIn(leak), run_time=0.6)
            self.play(FadeIn(uses_t), run_time=0.8)
        wave.clear_updaters()

        # ---- Everyday uses ---------------------------------------------------------------------------------------------------
        def icon_laser():
            return VGroup(Rectangle(width=1.0, height=0.45, fill_color="#566573", fill_opacity=1, stroke_width=0),
                          Line(RIGHT * 0.5, RIGHT * 1.4, stroke_color=RED_M, stroke_width=6))

        def icon_led():
            return VGroup(Arc(radius=0.3, start_angle=0, angle=PI, fill_color=GREEN_M, fill_opacity=0.9, stroke_width=0).shift(UP * 0.1),
                          Rectangle(width=0.6, height=0.3, fill_color=GREEN_M, fill_opacity=0.9, stroke_width=0).shift(DOWN * 0.05),
                          Line(DOWN * 0.2 + LEFT * 0.15, DOWN * 0.7 + LEFT * 0.15, stroke_color=GREY_B, stroke_width=3),
                          Line(DOWN * 0.2 + RIGHT * 0.15, DOWN * 0.6 + RIGHT * 0.15, stroke_color=GREY_B, stroke_width=3))

        def icon_chip():
            body = Square(0.8, fill_color="#212F3D", fill_opacity=1, stroke_color=GREY_B, stroke_width=2)
            pins = VGroup(*[Line(ORIGIN, RIGHT * 0.15, stroke_color=GREY_B, stroke_width=3).move_to(body.get_left() + LEFT * 0.07 + UP * y) for y in (-0.25, 0, 0.25)],
                          *[Line(ORIGIN, RIGHT * 0.15, stroke_color=GREY_B, stroke_width=3).move_to(body.get_right() + RIGHT * 0.07 + UP * y) for y in (-0.25, 0, 0.25)])
            return VGroup(body, pins)

        def icon_solar():
            p = Polygon([-0.6, -0.35, 0], [0.6, -0.35, 0], [0.4, 0.35, 0], [-0.4, 0.35, 0], fill_color="#1F618D", fill_opacity=1, stroke_color=GREY_B, stroke_width=2)
            grid = VGroup(*[Line([x, -0.35, 0], [x * 0.66, 0.35, 0], stroke_color=GREY_B, stroke_width=1) for x in (-0.2, 0.2)], Line([-0.5, 0, 0], [0.5, 0, 0], stroke_color=GREY_B, stroke_width=1))
            return VGroup(p, grid)

        def icon_mri():
            return VGroup(Annulus(inner_radius=0.3, outer_radius=0.55, fill_color=GREY_A, fill_opacity=1, stroke_width=0),
                          Rectangle(width=1.2, height=0.12, fill_color=GREY_C, fill_opacity=1, stroke_width=0).shift(DOWN * 0.05))

        def icon_clock():
            return VGroup(Circle(0.45, stroke_color=GOLD, stroke_width=4), Line(ORIGIN, UP * 0.3, stroke_color=GOLD, stroke_width=4),
                          Line(ORIGIN, RIGHT * 0.22, stroke_color=GOLD, stroke_width=4))

        items = [(icon_laser(), "lasers"), (icon_led(), "LEDs"), (icon_chip(), "transistors"),
                 (icon_solar(), "solar cells"), (icon_mri(), "MRI"), (icon_clock(), "atomic clocks (GPS)")]
        grid = VGroup(*[VGroup(ic.scale_to_fit_height(0.9), label(n, 24, WHITE, BOLD)).arrange(DOWN, buff=0.25) for ic, n in items])
        grid.arrange_in_grid(rows=2, cols=3, buff=(1.6, 0.8)).move_to(DOWN * 0.1)
        phone = label("your phone is a quantum device", 30, GOLD, BOLD).move_to(UP * 2.6)
        with self.say("uses") as t:
            self.play(FadeOut(VGroup(bar, b_l, wave, leak, uses_t)), run_time=0.6)
            self.set_chapter(7, "Quantum in your life")
            self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.2) for g in grid], lag_ratio=0.25), run_time=rt(t.duration * 0.6))
            self.play(FadeIn(phone), run_time=0.8)

        # ---- Summary ------------------------------------------------------------------------------------------------------------
        summ = VGroup(*[VGroup(VGroup(Circle(0.32, stroke_color=GOLD, stroke_width=3), Text(str(i + 1), font_size=26, weight=BOLD, color=GOLD)),
                               label(s, 30, WHITE, BOLD)).arrange(RIGHT, buff=0.35)
                        for i, s in enumerate(["energy comes in packets", "particles behave like waves", "superposition",
                                               "measurement gives probabilities", "uncertainty is built in"])])
        for row in summ:
            row[0][1].move_to(row[0][0])
        summ.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 0.1)
        with self.say("end") as t:
            self.play(FadeOut(VGroup(grid, phone, self.chap)), run_time=0.6)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in summ], lag_ratio=0.35), run_time=rt(t.duration * 0.6))
        self.outro()

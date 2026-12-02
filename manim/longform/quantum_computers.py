"""Quantum Computers, Simply: bits vs qubits, superposition, entanglement, interference (16:9 long-form).

    cd manim/longform
    manim quantum_computers.py QuantumComputers
    python ../tools/finish_video.py ../../videos/2026-12-15_quantum-computers-simply_EN_16x9.mp4 \
        --clips media/videos/quantum_computers/1080p30/QuantumComputers.mp4 --srt media/videos/quantum_computers/1080p30/QuantumComputers.srt \
        --caption-size 0.026 --fast --watermark ../branding/watermark.png --wm-width 0.17
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from lecture_kit import LectureScene, label, rt, stamp, GOLD, RED_M, GREEN_M, BLUE_M

Q0, Q1 = BLUE_M, RED_M


def bloch(center, r=1.6, theta=0.0, phi=0.0):
    """2-D drawing of a Bloch sphere with a state arrow (theta from north pole)."""
    c = np.array(center, float)
    sphere = Circle(r, stroke_color=GREY_B, stroke_width=3).move_to(c)
    eq = Ellipse(width=2 * r, height=0.6 * r, stroke_color=GREY_C, stroke_width=2).move_to(c)
    eq_back = DashedVMobject(Arc(radius=r, start_angle=0, angle=PI).stretch(0.3, 1).move_to(c + UP * 0.15 * r), num_dashes=20).set_stroke(GREY_D, 2)
    vec = np.array([np.sin(theta) * np.cos(phi), np.cos(theta), np.sin(theta) * np.sin(phi) * 0.3])
    tip = c + r * np.array([vec[0], vec[1], 0]) + np.array([0, -0.3 * r * np.sin(theta) * np.sin(phi), 0])
    arrow = Arrow(c, tip, buff=0, color=GOLD, stroke_width=7, max_tip_length_to_length_ratio=0.12)
    k0 = MathTex(r"|0\rangle", font_size=40, color=Q0).next_to(c + UP * r, UP, buff=0.1)
    k1 = MathTex(r"|1\rangle", font_size=40, color=Q1).next_to(c + DOWN * r, DOWN, buff=0.1)
    return VGroup(sphere, eq, arrow, k0, k1, Dot(c, radius=0.05, color=WHITE))


def prob_bars(theta, base, h=2.4):
    p0, p1 = np.cos(theta / 2) ** 2, np.sin(theta / 2) ** 2
    b0 = Rectangle(width=0.8, height=max(0.01, h * p0), fill_color=Q0, fill_opacity=0.9, stroke_width=0).move_to(base + LEFT * 0.7, aligned_edge=DOWN)
    b1 = Rectangle(width=0.8, height=max(0.01, h * p1), fill_color=Q1, fill_opacity=0.9, stroke_width=0).move_to(base + RIGHT * 0.7, aligned_edge=DOWN)
    t0 = label(f"0: {round(100 * p0)}%", 24, Q0, BOLD).next_to(base + LEFT * 0.7, DOWN, buff=0.12)
    t1 = label(f"1: {round(100 * p1)}%", 24, Q1, BOLD).next_to(base + RIGHT * 0.7, DOWN, buff=0.12)
    return VGroup(b0, b1, t0, t1)


class QuantumComputers(LectureScene):
    N = {
        "intro": "Quantum computers are often described as super-fast computers that try every answer at once. That's "
                 "not quite right. Let's see what they really are, as simply as possible.",
        "bits": "An ordinary computer stores information in bits. Each bit is either zero or one, like a switch that's "
                "off or on. Everything, your photos, messages, and games, is built from billions of them.",
        "qubit": "A quantum computer uses qubits. A qubit can be zero, one, or a superposition of both. Picture it as an "
                 "arrow that can point anywhere on a sphere: the north pole is zero, the south pole is one, and every "
                 "direction in between is a superposition.",
        "measure": "But when you measure a qubit, you only ever get zero or one. The direction of the arrow sets the odds. "
                   "So you can't simply read out all the possibilities stored inside.",
        "many": "The power comes from combining qubits. Two qubits can hold a superposition of four combinations, three "
                "qubits of eight, and n qubits of two to the n. With three hundred qubits, that's more combinations than "
                "there are atoms in the observable universe.",
        "entangle": "Qubits can also be entangled. Their results become linked: measure one, and you instantly know what "
                    "the other will show, no matter how far apart they are. Entanglement can't send messages faster than "
                    "light, but it's a key resource for quantum computing.",
        "interf": "So how does a quantum computer find an answer, if measuring gives random results? Through interference. "
                  "A clever algorithm treats the possibilities like waves: paths to wrong answers cancel out, and paths "
                  "to the right answer add up.",
        "grover": "Here's a real example, a search among eight possibilities. At first, all eight are equally likely. Each "
                  "step flips the sign of the right answer, then reflects everything around the average. After just two "
                  "steps, the right answer has about a ninety-five percent chance of being measured.",
        "algos": "This works only for certain problems. Shor's algorithm could factor huge numbers quickly, which would "
                 "break some of today's encryption. Grover's algorithm speeds up searching. And quantum computers could "
                 "simulate molecules and materials, to help design new drugs, catalysts, and batteries.",
        "hardware": "Building them is very hard. Qubits can be made from superconducting circuits cooled close to absolute "
                    "zero, from single ions trapped by electric fields, or from particles of light. And they are fragile: "
                    "the slightest noise from the environment scrambles the superposition. This is called decoherence.",
        "errors": "That's why today's machines are still small and error-prone. The solution is quantum error correction: "
                  "combining many physical qubits into one reliable logical qubit. Making that work at large scale is "
                  "the great challenge of the coming years.",
        "myths": "So, let's correct a few myths. Quantum computers don't simply try every answer at once and pick the best. "
                 "They won't replace your laptop: for everyday tasks, ordinary computers are better. And they're not "
                 "magic. They're a new kind of tool, for a special set of problems.",
        "end": "Bits are switches. Qubits are arrows. Superposition, entanglement, and interference turn them into a new "
               "kind of computer. This is The Science Lantern.",
    }
    CAPS = {
        "many": "2 qubits: 4 combinations. 3 qubits: 8. n qubits: 2ⁿ. 300 qubits: more than the atoms in the observable universe.",
        "grover": "Grover search over 8 items: flip the sign of the answer, reflect about the average. After 2 steps: ~95% chance.",
    }
    SOURCES = [
        "M. A. Nielsen & I. L. Chuang, Quantum Computation and Quantum Information (Cambridge, 10th anniv. ed., 2010)",
        "R. P. Feynman, 'Simulating physics with computers', Int. J. Theor. Phys. 21, 467 (1982)",
        "P. W. Shor, SIAM Journal on Computing 26, 1484 (1997): polynomial-time factoring",
        "L. K. Grover, Proc. 28th ACM Symposium on Theory of Computing, 212 (1996): fast database search",
        "J. Preskill, 'Quantum Computing in the NISQ era and beyond', Quantum 2, 79 (2018)",
        "F. Arute et al., Nature 574, 505 (2019): programmable superconducting processor",
    ]

    def construct(self):
        self.setup_lecture()

        # ---- Intro -------------------------------------------------------------------------------------------
        title = Text("Quantum Computers, Simply", font_size=62, weight=HEAVY, color=GOLD).move_to(UP * 1.8)
        myth = VGroup(label("“They try every answer at once”", 36, WHITE, BOLD), stamp("NOT QUITE", RED_M, 36)).arrange(RIGHT, buff=0.6).move_to(DOWN * 0.4)
        with self.say("intro") as t:
            self.play(Write(title), run_time=1.4)
            self.play(FadeIn(myth[0]), run_time=0.8)
            self.wait(rt(t.duration * 0.55 - 2.2, 0))
            self.play(FadeIn(myth[1], scale=2), run_time=0.4)

        # ---- 1. Bits ------------------------------------------------------------------------------------------------
        bits_val = [0, 1, 0, 0, 0, 0, 0, 1]
        switches = VGroup()
        for b in bits_val:
            body = RoundedRectangle(width=0.7, height=1.3, corner_radius=0.15, fill_color="#1A1F29", fill_opacity=1, stroke_color=GREY_B, stroke_width=2)
            knob = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.1, fill_color=GOLD if b else GREY_D, fill_opacity=1, stroke_width=0).move_to(body.get_center() + UP * (0.3 if b else -0.3))
            num = Text(str(b), font_size=34, weight=BOLD, color=GOLD if b else GREY_B).next_to(body, DOWN, buff=0.15)
            switches.add(VGroup(body, knob, num))
        switches.arrange(RIGHT, buff=0.3).move_to(UP * 0.6)
        eqA = VGroup(label("01000001", 34, WHITE, BOLD), label("=", 34), label("the letter “A”", 34, GOLD, BOLD)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.6)
        with self.say("bits") as t:
            self.play(FadeOut(VGroup(title, myth)), run_time=0.6)
            self.set_chapter(1, "Bits")
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in switches], lag_ratio=0.12), run_time=rt(t.duration * 0.4))
            self.play(FadeIn(eqA), run_time=0.8)

        # ---- 2. Qubit on a sphere ------------------------------------------------------------------------------------
        th = ValueTracker(0.0)
        ph = ValueTracker(0.6)
        bc = LEFT * 3.0 + DOWN * 0.1
        sph = always_redraw(lambda: bloch(bc, 1.8, th.get_value(), ph.get_value()))
        pbars = always_redraw(lambda: prob_bars(th.get_value(), RIGHT * 3.0 + DOWN * 1.4))
        pl = label("chance of measuring…", 26, GREY_A).move_to(RIGHT * 3.0 + UP * 1.9)
        with self.say("qubit") as t:
            self.play(FadeOut(VGroup(switches, eqA)), run_time=0.6)
            self.set_chapter(2, "Qubits")
            self.play(FadeIn(sph), FadeIn(pbars), FadeIn(pl), run_time=1.0)
            self.play(th.animate.set_value(PI), run_time=rt(t.duration * 0.25))
            self.play(th.animate.set_value(PI / 2), ph.animate.set_value(2.4), run_time=rt(t.duration * 0.25))
            self.play(th.animate.set_value(1.1), ph.animate.set_value(0.9), run_time=rt(t.duration * 0.25))

        # ---- 3. Measurement ----------------------------------------------------------------------------------------------
        results = []
        res_txt = always_redraw(lambda: label("results: " + " ".join(results[-12:]), 28, WHITE, BOLD).move_to(RIGHT * 3.0 + UP * 2.6))
        with self.say("measure") as t:
            self.add(res_txt)
            rng = np.random.default_rng(5)
            n = 10
            per = rt((t.duration * 0.9) / n / 2, 0.15)
            th0 = th.get_value()
            p0 = np.cos(th0 / 2) ** 2
            for k in range(n):
                r = 0 if rng.random() < p0 else 1
                self.play(th.animate.set_value(0 if r == 0 else PI), run_time=per)
                results.append(str(r))
                self.play(th.animate.set_value(th0), run_time=per)
        sph.clear_updaters(); pbars.clear_updaters(); res_txt.clear_updaters()

        # ---- 4. Many qubits -----------------------------------------------------------------------------------------------
        cols = VGroup()
        for n in (1, 2, 3):
            combos = VGroup(*[Text(format(i, f"0{n}b"), font="DejaVu Sans Mono", font_size=26, color=GOLD) for i in range(2 ** n)]).arrange(DOWN, buff=0.12)
            head = label(f"{n} qubit{'s' if n > 1 else ''}", 26, WHITE, BOLD)
            cnt = label(f"{2 ** n} combinations", 22, GREY_B)
            cols.add(VGroup(head, combos, cnt).arrange(DOWN, buff=0.25))
        cols.arrange(RIGHT, buff=1.0, aligned_edge=UP)
        cols.scale_to_fit_height(min(cols.height, 5.0))
        cols.scale_to_fit_width(min(cols.width, 6.4)).move_to(LEFT * 3.4 + DOWN * 0.3)
        growth = VGroup(MathTex(r"n \text{ qubits} \rightarrow 2^n", font_size=50, color=GOLD),
                        MathTex(r"2^{300} \approx 2\times10^{90}", font_size=44),
                        label("atoms in the observable universe ≈ 10⁸⁰", 24, GREY_A)).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.5 + UP * 0.2)
        with self.say("many") as t:
            self.play(FadeOut(VGroup(sph, pbars, pl, res_txt)), run_time=0.6)
            self.set_chapter(3, "Many qubits")
            for c in cols:
                self.play(FadeIn(c, shift=UP * 0.2), run_time=rt(t.duration * 0.12))
            self.play(Write(growth[0]), run_time=1.0)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeIn(growth[1:]), run_time=1.0)

        # ---- 5. Entanglement -------------------------------------------------------------------------------------------------
        qa = VGroup(Circle(0.7, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=4), label("A", 34, GOLD, BOLD)).move_to(LEFT * 4.2 + UP * 0.6)
        qb = VGroup(Circle(0.7, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=4), label("B", 34, GOLD, BOLD)).move_to(RIGHT * 1.6 + UP * 0.6)
        link = always_redraw(lambda: ParametricFunction(
            lambda u: qa[0].get_right() + (qb[0].get_left() - qa[0].get_right()) * u + UP * 0.18 * np.sin(u * 18 * PI),
            t_range=[0, 1, 0.005], color=BLUE_M, stroke_width=3))
        pairs_t = VGroup()
        rng = np.random.default_rng(8)
        outcomes = ["0", "1", "1", "0", "1", "0", "0", "1"]
        pair_lbl = label("measured pairs", 24, GREY_B).move_to(RIGHT * 4.9 + UP * 2.3)
        nf = label("no faster-than-light messages: each result alone is random", 24, GREY_A).move_to(DOWN * 2.2)
        with self.say("entangle") as t:
            self.play(FadeOut(VGroup(cols, growth)), run_time=0.6)
            self.set_chapter(4, "Entanglement")
            self.play(FadeIn(qa), FadeIn(qb), Create(link), run_time=1.0)
            self.play(qb.animate.shift(RIGHT * 1.2), FadeIn(pair_lbl), run_time=0.8)
            per = rt(t.duration * 0.5 / len(outcomes), 0.2)
            for k, o in enumerate(outcomes):
                col = BLUE_M if o == "0" else RED_M
                row = label(f"A: {o}   B: {o}", 24, col, BOLD).move_to(RIGHT * 4.9 + UP * (1.8 - k * 0.42))
                self.play(Flash(qa.get_center(), color=col, flash_radius=0.8), Flash(qb.get_center(), color=col, flash_radius=0.8), FadeIn(row), run_time=per)
                pairs_t.add(row)
            self.play(FadeIn(nf), run_time=0.8)
        link.clear_updaters()

        # ---- 6. Interference ----------------------------------------------------------------------------------------------------
        axw = Axes(x_range=[0, 4 * PI, PI], y_range=[-2.2, 2.2, 1], x_length=5.2, y_length=2.0, tips=False, axis_config={"color": GREY_D, "include_ticks": False})
        add_g = VGroup(axw.copy(), axw.plot(np.sin, color=BLUE_M, stroke_width=3), axw.plot(lambda x: np.sin(x) * 0.98, color=GREEN_M, stroke_width=3),
                       axw.plot(lambda x: 1.98 * np.sin(x), color=GOLD, stroke_width=5))
        can_g = VGroup(axw.copy(), axw.plot(np.sin, color=BLUE_M, stroke_width=3), axw.plot(lambda x: -np.sin(x), color=RED_M, stroke_width=3),
                       axw.plot(lambda x: 0 * x, color=GOLD, stroke_width=5))
        add_g.move_to(LEFT * 3.4 + UP * 0.4); can_g.move_to(RIGHT * 3.4 + UP * 0.4)
        add_l = label("right answer: waves add up", 26, GREEN_M, BOLD).next_to(add_g, DOWN, buff=0.3)
        can_l = label("wrong answers: waves cancel", 26, RED_M, BOLD).next_to(can_g, DOWN, buff=0.3)
        with self.say("interf") as t:
            self.play(FadeOut(VGroup(qa, qb, link, pairs_t, pair_lbl, nf)), run_time=0.6)
            self.set_chapter(5, "Interference")
            self.play(FadeIn(add_g[0]), Create(add_g[1]), Create(add_g[2]), FadeIn(can_g[0]), Create(can_g[1]), Create(can_g[2]), run_time=1.4)
            self.wait(rt(t.duration * 0.35 - 2.0, 0))
            self.play(Create(add_g[3]), FadeIn(add_l), run_time=1.0)
            self.play(Create(can_g[3]), FadeIn(can_l), run_time=1.0)

        # ---- Grover search over 8 items (exact amplitudes) ----------------------------------------------------------------------
        N_ = 8
        marked = 5
        amps = [np.full(N_, 1 / np.sqrt(N_))]
        a = amps[0].copy()
        for _ in range(2):
            a = a.copy(); a[marked] *= -1; amps.append(a.copy())   # oracle
            a = 2 * a.mean() - a; amps.append(a.copy())            # diffusion (inversion about the mean)
        base_y = -0.6
        scale = 2.4
        xs = np.linspace(-4.2, 4.2, N_)
        axis_line = Line([-4.9, base_y, 0], [4.9, base_y, 0], stroke_color=GREY_B, stroke_width=2)
        cur = ValueTracker(0)

        def bars_at(v):
            g = VGroup()
            for i, x in enumerate(xs):
                h = v[i] * scale
                col = GOLD if i == marked else BLUE_M
                g.add(Rectangle(width=0.7, height=max(abs(h), 0.01), fill_color=col, fill_opacity=0.9, stroke_width=0)
                      .move_to([x, base_y + h / 2, 0]))
            return g

        bars = bars_at(amps[0])
        names = VGroup(*[Text(format(i, "03b"), font="DejaVu Sans Mono", font_size=22, color=GOLD if i == marked else GREY_B).move_to([x, base_y - 1.55, 0]) for i, x in enumerate(xs)])
        mean_line = DashedLine([-4.9, base_y + amps[0].mean() * scale, 0], [4.9, base_y + amps[0].mean() * scale, 0], color=WHITE, dash_length=0.1)
        step_l = label("start: all equal (each 12.5%)", 28, WHITE, BOLD).move_to(UP * 2.6 + LEFT * 1.2)
        prob_l = label("", 28)
        steps_txt = ["step 1a: flip the sign of the answer", "step 1b: reflect around the average",
                     "step 2a: flip the sign again", "step 2b: reflect around the average"]
        with self.say("grover") as t:
            self.play(FadeOut(VGroup(add_g, can_g, add_l, can_l)), run_time=0.6)
            self.play(Create(axis_line), FadeIn(bars), FadeIn(names), FadeIn(step_l), run_time=1.0)
            per = rt((t.duration - 3.2) / 4, 0.5)
            for k in range(4):
                v = amps[k + 1]
                new_l = label(steps_txt[k], 28, WHITE, BOLD).move_to(step_l)
                anims = [Transform(bars, bars_at(v)), Transform(step_l, new_l)]
                if k % 2 == 1:
                    m = amps[k].mean()
                    ml = DashedLine([-4.9, base_y + m * scale, 0], [4.9, base_y + m * scale, 0], color=WHITE, dash_length=0.1)
                    self.play(FadeIn(ml), run_time=0.3)
                    self.play(*anims, run_time=per - 0.6)
                    self.play(FadeOut(ml), run_time=0.3)
                else:
                    self.play(*anims, run_time=per)
            p = amps[-1][marked] ** 2
            res = label(f"answer 101 is measured with ≈ {round(100 * p)}% probability", 30, GOLD, BOLD).move_to(UP * 2.0 + LEFT * 0.6)
            self.play(FadeIn(res), Indicate(bars[marked], color=GOLD), run_time=1.0)

        # ---- 7. What they're good for ------------------------------------------------------------------------------------------
        def card(title_, sub_, icon):
            box = RoundedRectangle(width=3.8, height=3.4, corner_radius=0.2, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=2)
            g = VGroup(icon.scale_to_fit_height(1.1), label(title_, 28, GOLD, BOLD), label(sub_, 21, GREY_A)).arrange(DOWN, buff=0.25)
            if g.width > box.width - 0.4:
                g.scale_to_fit_width(box.width - 0.4)
            return VGroup(box, g.move_to(box))

        lock = VGroup(RoundedRectangle(width=1.0, height=0.8, corner_radius=0.1, fill_color=GREY_B, fill_opacity=1, stroke_width=0).shift(DOWN * 0.2),
                      Arc(radius=0.35, start_angle=0, angle=PI, stroke_color=GREY_B, stroke_width=10).shift(UP * 0.25))
        glass = VGroup(Circle(0.4, stroke_color=WHITE, stroke_width=8), Line(ORIGIN, DR * 0.5, stroke_color=WHITE, stroke_width=10).shift(DR * 0.32))
        mol = VGroup(*[Circle(0.2, fill_color=c, fill_opacity=1, stroke_width=0).move_to(p) for c, p in ((RED_M, ORIGIN), (WHITE, [0.55, 0.3, 0]), (WHITE, [-0.55, 0.3, 0]), (BLUE_M, [0, -0.6, 0]))])
        mol.add(*[Line(ORIGIN, p, stroke_color=GREY_B, stroke_width=4) for p in ([0.55, 0.3, 0], [-0.55, 0.3, 0], [0, -0.6, 0])])
        mol.submobjects = mol.submobjects[4:] + mol.submobjects[:4]
        cards = VGroup(card("Shor", "factoring huge numbers\n(threatens some encryption)", lock),
                       card("Grover", "faster searching", glass),
                       card("Simulation", "molecules & materials:\ndrugs, catalysts, batteries", mol)).arrange(RIGHT, buff=0.45).move_to(DOWN * 0.2)
        with self.say("algos") as t:
            self.play(FadeOut(VGroup(axis_line, bars, names, step_l, res)), run_time=0.6)
            self.set_chapter(6, "What they're good for")
            for c in cards:
                self.play(FadeIn(c, shift=UP * 0.2), run_time=rt(t.duration * 0.22))

        # ---- 8. Hardware & decoherence ---------------------------------------------------------------------------------------------
        fridge = VGroup(*[RoundedRectangle(width=w, height=0.18, corner_radius=0.05, fill_color="#D4AC0D", fill_opacity=1, stroke_width=0).move_to(UP * y)
                          for w, y in ((1.6, 0.9), (1.3, 0.4), (1.0, -0.1), (0.7, -0.6))],
                        *[Line(UP * 0.9 + RIGHT * x, DOWN * 0.6 + RIGHT * x * 0.4, stroke_color="#D4AC0D", stroke_width=2) for x in (-0.5, 0, 0.5)])
        ions = VGroup(Rectangle(width=2.0, height=0.15, fill_color=GREY_B, fill_opacity=1, stroke_width=0).shift(UP * 0.5),
                      Rectangle(width=2.0, height=0.15, fill_color=GREY_B, fill_opacity=1, stroke_width=0).shift(DOWN * 0.5),
                      *[Dot([x, 0, 0], radius=0.1, color=BLUE_M) for x in np.linspace(-0.7, 0.7, 5)])
        photonic = VGroup(Rectangle(width=2.0, height=1.2, fill_color="#1A1F29", fill_opacity=1, stroke_color=GREY_B, stroke_width=2),
                          *[ParametricFunction(lambda u, k=k: np.array([u, 0.3 * k + 0.12 * np.sin(4 * u), 0]), t_range=[-0.9, 0.9], color=RED_M, stroke_width=3) for k in (-1, 0, 1)])
        hw = VGroup(VGroup(fridge, label("superconducting circuits", 22, WHITE, BOLD), label("~0.01 K, colder than space", 20, GREY_B)).arrange(DOWN, buff=0.2),
                    VGroup(ions, label("trapped ions", 22, WHITE, BOLD), label("held by electric fields", 20, GREY_B)).arrange(DOWN, buff=0.2),
                    VGroup(photonic, label("photons", 22, WHITE, BOLD), label("particles of light", 20, GREY_B)).arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=1.3).move_to(UP * 0.9)
        noise_th = ValueTracker(0)
        dec_c = DOWN * 1.9 + LEFT * 2.0

        def noisy():
            k = noise_th.get_value()
            rng_ = np.random.default_rng(int(k * 40))
            length = 0.95 * (1 - 0.8 * k)
            ang_ = PI / 3 + rng_.normal(0, 0.5 * k)
            return VGroup(Circle(1.0, stroke_color=GREY_C, stroke_width=2).move_to(dec_c),
                          Arrow(dec_c, dec_c + length * np.array([np.sin(ang_), np.cos(ang_), 0]), buff=0, color=GOLD, stroke_width=6))

        dec = always_redraw(noisy)
        dec_l = VGroup(label("decoherence:", 28, RED_M, BOLD), label("noise scrambles the qubit", 26, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(dec_c, RIGHT, buff=1.4)
        with self.say("hardware") as t:
            self.play(FadeOut(cards), run_time=0.6)
            self.set_chapter(7, "Building one")
            for h in hw:
                self.play(FadeIn(h, shift=UP * 0.2), run_time=rt(t.duration * 0.15))
            self.play(FadeIn(dec), FadeIn(dec_l), run_time=0.6)
            self.play(noise_th.animate.set_value(1), run_time=rt(t.duration * 0.3), rate_func=linear)
        dec.clear_updaters()

        # ---- 9. Error correction ------------------------------------------------------------------------------------------------------
        phys = VGroup(*[Dot(radius=0.11, color=BLUE_M) for _ in range(49)]).arrange_in_grid(rows=7, cols=7, buff=0.28).move_to(LEFT * 3.2 + DOWN * 0.1)
        rngp = np.random.default_rng(2)
        bad = VGroup(*[phys[i] for i in rngp.choice(49, 5, replace=False)])
        logical = VGroup(Circle(1.1, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=6), label("1 logical qubit", 24, GOLD, BOLD).shift(DOWN * 1.5)).move_to(RIGHT * 3.4 + DOWN * 0.1)
        logical[1].next_to(logical[0], DOWN, buff=0.25)
        arr = Arrow(phys.get_right(), logical[0].get_left(), buff=0.3, color=GOLD, stroke_width=6)
        phys_l = label("many physical qubits (some with errors)", 24, GREY_A).next_to(phys, DOWN, buff=0.3)
        with self.say("errors") as t:
            self.play(FadeOut(VGroup(hw, dec, dec_l)), run_time=0.6)
            self.set_chapter(8, "Error correction")
            self.play(LaggedStart(*[FadeIn(d) for d in phys], lag_ratio=0.02), FadeIn(phys_l), run_time=1.2)
            self.play(*[d.animate.set_color(RED_M) for d in bad], run_time=0.6)
            self.wait(rt(t.duration * 0.3 - 1.8, 0))
            self.play(GrowArrow(arr), FadeIn(logical), run_time=1.2)

        # ---- 10. Myths --------------------------------------------------------------------------------------------------------------------
        rows = VGroup(
            VGroup(stamp("MYTH", RED_M, 30), label("They try every answer and pick the best", 28, WHITE, BOLD)).arrange(RIGHT, buff=0.4),
            VGroup(stamp("FACT", GREEN_M, 30), label("They use interference to boost the right answer", 26, GREY_A)).arrange(RIGHT, buff=0.4),
            VGroup(stamp("MYTH", RED_M, 30), label("They will replace your laptop", 28, WHITE, BOLD)).arrange(RIGHT, buff=0.4),
            VGroup(stamp("FACT", GREEN_M, 30), label("For everyday tasks, ordinary computers win", 26, GREY_A)).arrange(RIGHT, buff=0.4),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 0.1)
        with self.say("myths") as t:
            self.play(FadeOut(VGroup(phys, logical, arr, phys_l, self.chap)), run_time=0.6)
            self.chap = None
            for r in rows:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=rt(t.duration * 0.2))

        # ---- Ending -----------------------------------------------------------------------------------------------------------------------
        endr = VGroup(VGroup(label("bits", 36, WHITE, BOLD), label("= switches", 30, GREY_A)).arrange(RIGHT, buff=0.25),
                      VGroup(label("qubits", 36, GOLD, BOLD), label("= arrows", 30, GREY_A)).arrange(RIGHT, buff=0.25),
                      label("superposition · entanglement · interference", 30, BLUE_M, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("end") as t:
            self.play(FadeOut(rows), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in endr], lag_ratio=0.4), run_time=rt(t.duration * 0.6))
        self.outro()

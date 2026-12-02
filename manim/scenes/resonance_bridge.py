"""The Bridge That Fell In Step: resonance (Broughton 1831, Millennium Bridge 2000,
and the Tacoma Narrows myth).

    manim resonance_bridge.py ResonanceBridge      # English (Kokoro af_heart)
    manim resonance_bridge.py ResonanceBridgeAR    # Arabic  (Edge ar-SA-HamedNeural)
    python ../tools/finish_video.py ../../videos/<name>.mp4 \
        --clips media/videos/resonance_bridge/1920p30/<Scene>.mp4 \
        --srt   media/videos/resonance_bridge/1920p30/<Scene>.srt  [--font Tajawal-Bold.ttf --caption-size 0.066]

All words live in resonance_strings.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService
from resonance_strings import STRINGS

GOLD_ = "#FFC94D"
WOOD = "#A1887F"
STEEL = "#7F8C8D"
WATER = "#1B4F72"
CAP = dict(max_subcaption_len=36)

D = 0.4                 # deck height
XL, XR, TOW = -4.0, 4.0, 2.6
STEP_W = 2 * PI * 0.9   # step (and bridge) rhythm, rad/s


def rt(x, lo=0.3):
    return max(lo, x)


def fit(m, w=8.4):
    return m.scale_to_fit_width(w) if m.width > w else m


def disp(x, A, ph):
    return A * np.sin(PI * (x - XL) / (XR - XL)) * np.sin(ph)


def soldier(color=WHITE):
    head = Circle(0.075, color=color, fill_opacity=1, stroke_width=0)
    body = Line(ORIGIN, DOWN * 0.24, stroke_width=4, color=color).next_to(head, DOWN, buff=0)
    hip = body.get_end()
    legs = VGroup(Line(hip, hip + [-0.08, -0.2, 0]), Line(hip, hip + [0.08, -0.2, 0])).set_stroke(color, 4)
    rifle = Line(body.get_start() + [0.09, 0.12, 0], body.get_start() + [0.09, -0.16, 0], stroke_width=2.5, color=GREY_B)
    return VGroup(head, body, legs, rifle)


SOLDIER = soldier()


def bridge(T, A, n=10, march=0.55, people=True):
    """Suspension bridge with a deck bending in its first mode, plus a marching column."""
    ph = STEP_W * T
    xs = np.linspace(XL, XR, 61)
    deck = VMobject(stroke_color=WOOD, stroke_width=12).set_points_as_corners(
        [np.array([x, D + disp(x, A, ph), 0]) for x in xs])
    cable_y = lambda x: D + 0.5 + 2.1 * (x / TOW) ** 2
    cable = ParametricFunction(lambda u: np.array([u, cable_y(u), 0]), t_range=[-TOW, TOW], color=STEEL, stroke_width=5)
    side = VGroup(Line([-TOW, D + 2.6, 0], [XL, D + 0.1, 0]), Line([TOW, D + 2.6, 0], [XR, D + 0.1, 0])).set_stroke(STEEL, 5)
    hangers = VGroup(*[Line([x, cable_y(x), 0], [x, D + disp(x, A, ph), 0], stroke_width=2, color=GREY_C)
                       for x in np.arange(-2.4, 2.41, 0.4)])
    towers = VGroup(*[Rectangle(width=0.3, height=3.9, fill_color="#5D6D7E", fill_opacity=1, stroke_width=0)
                      .move_to([x, D + 0.8, 0]) for x in (-TOW, TOW)])
    troops = VGroup()
    if people:
        span = XR - XL - 0.4
        for i in range(n):
            x = XL + 0.2 + ((0.55 * i + march * T) % span)
            s = SOLDIER.copy()
            bob = 0.05 * abs(np.sin(ph))
            s.move_to([x, D + disp(x, A, ph) + 0.07 + bob, 0], aligned_edge=DOWN)
            s.set_opacity(np.clip(min(x - XL, XR - x) / 0.5, 0, 1))
            troops.add(s)
    return VGroup(towers, side, cable, hangers, deck, troops)


def scenery():
    water = Rectangle(width=10, height=3.2, fill_color=WATER, fill_opacity=0.7, stroke_width=0)
    water.move_to([0, D - 0.9 - 1.6, 0])
    banks = VGroup(
        Polygon([-5, D + 0.1, 0], [XL + 0.2, D + 0.1, 0], [XL - 0.3, D - 2.5, 0], [-5, D - 2.5, 0]),
        Polygon([5, D + 0.1, 0], [XR - 0.2, D + 0.1, 0], [XR + 0.3, D - 2.5, 0], [5, D - 2.5, 0]),
    ).set_fill("#3E4A3D", 1).set_stroke(width=0)
    return VGroup(water, banks)


class ResonanceBridge(VoiceoverScene):
    LANG = "en"

    def voices(self):
        return KokoroService(voice="af_heart", speed=1.0)

    def narr(self, key):
        spoken, cap = self.S[key]
        return self.voiceover(text=spoken, subcaption=cap, **CAP)

    def T(self, text, **kw):
        # Manim's Text drops some short Arabic words (e.g. "رنين" renders empty);
        # MarkupText shapes them reliably, so use it for right-to-left languages.
        cls = MarkupText if self.S["rtl"] else Text
        return cls(text, **kw)

    def txt(self, key, size=40, **kw):
        return fit(self.T(self.S[key], font_size=size, **kw))

    def construct(self):
        S = self.S = STRINGS[self.LANG]
        Text.set_default(font=S["font"])
        self.set_speech_service(self.voices())
        T, A = ValueTracker(0), ValueTracker(0.03)

        # 1. Broughton, 1831 -----------------------------------------------------------
        title = fit(self.T(S["title"], font=S["title_font"], font_size=74, weight=HEAVY, color=GOLD_,
                         line_spacing=1.0)).move_to(UP * 6.3)
        place = VGroup(self.txt("place", 34, color=GREY_A), Text(S["year"], font="Inter", font_size=34, color=GREY_A))
        place.arrange(DOWN, buff=0.12).move_to(UP * 4.3)
        sc = scenery()
        br = always_redraw(lambda: bridge(T.get_value(), A.get_value()))
        with self.narr("n1") as t:
            self.play(Write(title), FadeIn(sc), FadeIn(br), run_time=1.2)
            self.play(FadeIn(place, shift=DOWN * 0.2), T.animate.increment_value(1.0), run_time=1.0, rate_func=linear)
            self.play(T.animate.increment_value(rt(t.duration - 2.2)), run_time=rt(t.duration - 2.2), rate_func=linear)

        # 2. Footsteps in rhythm --------------------------------------------------------
        def rings():
            ph = (STEP_W * T.get_value()) % PI / PI       # one beat per half bridge cycle
            g = VGroup()
            for s in br[5]:
                if s.get_fill_opacity() > 0.5:
                    g.add(Circle(0.08 + 0.35 * ph, stroke_color=GOLD_, stroke_width=3,
                                 stroke_opacity=0.9 * (1 - ph)).move_to(s.get_bottom()))
            return g

        pulse = always_redraw(rings)
        steps = self.txt("steps", 40, color=GOLD_).move_to(DOWN * 1.9)
        with self.narr("n2") as t:
            self.add(pulse)
            self.play(FadeIn(steps), T.animate.increment_value(rt(t.duration)), run_time=rt(t.duration), rate_func=linear)
        self.remove(pulse)

        # 3. Natural frequency: a swing ---------------------------------------------------
        piv, L = UP * 3.6, 3.0
        theta = ValueTracker(0)

        def swing():
            th = theta.get_value()
            end = piv + L * np.array([np.sin(th), -np.cos(th), 0])
            off = rotate_vector(RIGHT * 0.3, th)
            ropes = VGroup(Line(piv - off, end - off), Line(piv + off, end + off)).set_stroke(GREY_B, 4)
            seat = Rectangle(width=0.8, height=0.12, fill_color=WOOD, fill_opacity=1, stroke_width=0).rotate(th).move_to(end)
            kid = Circle(0.2, fill_color=GOLD_, fill_opacity=1, stroke_width=0).move_to(end + rotate_vector(UP * 0.4, th))
            return VGroup(ropes, seat, kid)

        frame = VGroup(Line(piv + LEFT * 1.8, piv + RIGHT * 1.8, stroke_width=8, color=STEEL),
                       Line(piv + LEFT * 1.8, piv + LEFT * 2.6 + DOWN * 4.0, stroke_width=8, color=STEEL),
                       Line(piv + RIGHT * 1.8, piv + RIGHT * 2.6 + DOWN * 4.0, stroke_width=8, color=STEEL))
        sw = always_redraw(swing)
        nat = self.txt("natural", 44, color=GOLD_).move_to(DOWN * 1.4)
        with self.narr("n3") as t:
            self.play(FadeOut(VGroup(br, sc, steps, place, title)), run_time=0.6)
            self.play(FadeIn(frame), FadeIn(sw), run_time=0.6)
            self.play(Write(nat), run_time=0.8)
            half = 0.75
            k = 0
            while (k + 1) * half < t.duration - 2.0:
                self.play(theta.animate.set_value(0.28 * (-1) ** k), run_time=half, rate_func=smooth)
                k += 1

        def push_arrow(direction=RIGHT, color=GREEN):
            th = theta.get_value()
            end = piv + L * np.array([np.sin(th), -np.cos(th), 0])
            return Arrow(end - direction * 1.3, end - direction * 0.3, color=color, stroke_width=10, buff=0)

        lbl_r = VGroup(self.txt("random", 42), self.txt("tiny", 34, color=GREY_B)).arrange(DOWN, buff=0.15).move_to(DOWN * 1.6)
        lbl_t = VGroup(self.txt("timed", 42, color=GREEN), self.txt("huge", 34, color=GREY_B)).arrange(DOWN, buff=0.15).move_to(DOWN * 1.6)
        with self.narr("n4") as t:
            self.play(FadeOut(nat), theta.animate.set_value(0), FadeIn(lbl_r), run_time=0.6)
            budget = t.duration * 0.42 - 0.6
            seq = [(0.1, LEFT), (-0.07, None), (0.12, RIGHT), (-0.05, LEFT), (0.08, None)]
            for v, push in seq:
                anims = [theta.animate.set_value(v)]
                if push is not None:
                    arr = push_arrow(push, RED)
                    self.add(arr)
                    anims.append(FadeOut(arr))
                self.play(*anims, run_time=rt(budget / len(seq), 0.25), rate_func=smooth)
            self.play(FadeOut(lbl_r), FadeIn(lbl_t), theta.animate.set_value(0), run_time=0.4)
            amps = [0.12, 0.2, 0.28, 0.36, 0.44, 0.52, 0.6, 0.68]
            half = rt((t.duration * 0.58 - 0.4) / len(amps), 0.3)
            for i, a in enumerate(amps):
                if i % 2 == 0:  # push forward from the back of the swing
                    arr = push_arrow(RIGHT, GREEN)
                    self.add(arr)
                    self.play(theta.animate.set_value(a), FadeOut(arr), run_time=half, rate_func=smooth)
                else:
                    self.play(theta.animate.set_value(-a), run_time=half, rate_func=smooth)

        # 4. Resonance curve -----------------------------------------------------------------
        axes = Axes(x_range=[0, 2, 0.5], y_range=[0, 7, 1], x_length=7, y_length=5, tips=False,
                    axis_config={"color": GREY_B, "stroke_width": 3}).move_to(UP * 1.2)
        xl = self.txt("x_axis", 32, color=GREY_B).next_to(axes, DOWN, buff=0.3)
        yl = self.txt("y_axis", 32, color=GREY_B).rotate(PI / 2).next_to(axes, LEFT, buff=0.15)
        f = lambda r: 1 / np.sqrt((1 - r ** 2) ** 2 + (2 * 0.08 * r) ** 2)
        curve = axes.plot(f, x_range=[0.02, 2, 0.005], color=GOLD_, stroke_width=6)
        natl = DashedLine(axes.c2p(1, 0), axes.c2p(1, 6.6), color=GREY_C, dash_length=0.12)
        nat2 = self.txt("natural", 28, color=GREY_A).next_to(axes.c2p(1, 0), DOWN, buff=0.9)
        r = ValueTracker(0.15)
        dot = always_redraw(lambda: Dot(axes.c2p(r.get_value(), f(r.get_value())), radius=0.13, color=WHITE))
        res = self.txt("resonance", 60, weight=HEAVY, color=GOLD_).move_to(axes.c2p(1, 7) + UP * 0.6)
        with self.narr("n5") as t:
            self.play(FadeOut(VGroup(frame, sw, lbl_t)), run_time=0.5)
            self.play(Create(axes), FadeIn(xl), FadeIn(yl), run_time=0.8)
            self.play(Create(curve), Create(natl), FadeIn(nat2), FadeIn(dot), run_time=1.2)
            self.play(r.animate.set_value(1.0), run_time=rt(t.duration * 0.5 - 2.5), rate_func=smooth)
            self.play(FadeIn(res, scale=1.5), Flash(dot.get_center(), color=GOLD_), run_time=0.6)

        # 5. Back to the bridge: resonance and collapse ---------------------------------------
        A.set_value(0.03)
        sc = scenery()
        br = always_redraw(lambda: bridge(T.get_value(), A.get_value()))
        place2 = VGroup(self.txt("place", 34, color=GREY_A), Text(S["year"], font="Inter", font_size=34, color=GREY_A))
        place2.arrange(DOWN, buff=0.12).move_to(UP * 5.0)
        with self.narr("n6") as t:
            dot.clear_updaters()
            self.play(FadeOut(VGroup(axes, xl, yl, curve, natl, nat2, dot, res)), run_time=0.5)
            self.play(FadeIn(sc), FadeIn(br), FadeIn(place2), run_time=0.6)
            grow = rt(t.duration * 0.85 - 1.1)
            self.play(T.animate.increment_value(grow), A.animate.set_value(0.6), run_time=grow, rate_func=linear)
            br.clear_updaters()
            towers, side, cable, hangers, deck, troops = br
            hinge = np.array([XL, D, 0])
            snap_pt = np.array([TOW, D, 0])
            snap = self.txt("snap", 70, weight=HEAVY, color=RED).move_to(snap_pt + UP * 3.4 + LEFT * 0.9)
            self.play(Flash(snap_pt, color=RED, line_length=0.5, num_lines=14, flash_radius=0.5),
                      FadeIn(snap, scale=2), run_time=0.3)
            self.play(Rotate(VGroup(deck, troops), angle=-0.42, about_point=hinge),
                      FadeOut(hangers), run_time=0.7, rate_func=rush_into)
            self.play(LaggedStart(*[s.animate.shift(DOWN * 1.6).set_opacity(0) for s in troops], lag_ratio=0.05),
                      run_time=0.8)

        # 6. Break step ------------------------------------------------------------------------
        nobody = self.txt("nobody", 46, weight=BOLD).move_to(UP * 5.6)
        sign_txt = Text("OFFICERS IN COMMAND OF TROOPS\nARE ORDERED TO BREAK STEP\nWHEN PASSING OVER THIS BRIDGE",
                        font="DejaVu Serif", font_size=30, weight=BOLD, color="#2B1D0E", line_spacing=1.2)
        sign_txt.scale_to_fit_width(6.6)
        board = RoundedRectangle(width=7.4, height=sign_txt.height + 0.9, corner_radius=0.12, fill_color="#EFE6CF",
                                 fill_opacity=1, stroke_color="#3E2C1C", stroke_width=8)
        posts = VGroup(*[Rectangle(width=0.22, height=2.0, fill_color="#3E2C1C", fill_opacity=1, stroke_width=0)
                         .next_to(board, DOWN, buff=0).shift(RIGHT * x) for x in (-2.6, 2.6)])
        sign = VGroup(posts, board, sign_txt.move_to(board)).move_to(UP * 2.4)
        where = self.txt("sign_place", 30, color=GREY_B).next_to(posts, DOWN, buff=0.25)
        extras = VGroup(where)
        if S["sign_tr"]:
            tr = self.txt("sign_tr", 34, color=GOLD_).next_to(where, DOWN, buff=0.35)
            extras.add(tr)
        with self.narr("n7") as t:
            self.play(FadeOut(VGroup(towers, side, cable, deck, troops, sc, snap, place2)), run_time=0.5)
            self.play(FadeIn(nobody, shift=DOWN * 0.2), run_time=0.6)
            self.wait(rt(t.duration * 0.45 - 1.1, 0))
            self.play(FadeIn(sign, shift=UP * 0.4), run_time=0.8)
            self.play(FadeIn(extras), run_time=0.6)

        # 7. Millennium Bridge, 2000 ---------------------------------------------------------------
        Tm, Sw, K = ValueTracker(0), ValueTracker(0.05), ValueTracker(0)
        W_SW = 2 * PI * 0.5
        rng = np.random.default_rng(3)
        n_p = 40
        px0 = rng.uniform(-4.4, 4.4, n_p)
        py0 = rng.uniform(-0.32, 0.32, n_p)
        phi = rng.uniform(0, TAU, n_p)
        dy = 1.0

        def mode(x):
            return np.sin(PI * (x + 4.6) / 9.2)

        def millennium():
            t_, s_, k_ = Tm.get_value(), Sw.get_value(), K.get_value()
            sway = s_ * np.sin(W_SW * t_)
            xs = np.linspace(-4.6, 4.6, 40)
            top = [np.array([x, dy + 0.5 + sway * mode(x), 0]) for x in xs]
            bot = [np.array([x, dy - 0.5 + sway * mode(x), 0]) for x in xs[::-1]]
            deck = Polygon(*top, *bot, fill_color="#B0B7BF", fill_opacity=1, stroke_color=WHITE, stroke_width=2)
            ppl = VGroup()
            for i in range(n_p):
                x = -4.4 + ((px0[i] + 4.4 + 0.25 * t_) % 8.8)
                own = 0.08 * np.sin(W_SW * t_ + phi[i] * (1 - k_))
                ppl.add(Dot([x, dy + py0[i] + sway * mode(x) + own, 0], radius=0.07,
                            color=interpolate_color(ManimColor(GREY_D), ManimColor("#2E4053"), k_)))
            return VGroup(deck, ppl)

        river = Rectangle(width=5.6, height=7.5, fill_color=WATER, fill_opacity=0.8, stroke_width=0).move_to(UP * dy)
        banks = VGroup(Rectangle(width=2, height=7.5).move_to(UP * dy + LEFT * 3.8),
                       Rectangle(width=2, height=7.5).move_to(UP * dy + RIGHT * 3.8)).set_fill("#566573", 1).set_stroke(width=0)
        mb = always_redraw(millennium)
        m_title = VGroup(self.txt("mill", 42, weight=BOLD, color=GOLD_),
                         Text(S["mill_year"], font="Inter", font_size=42, weight=BOLD, color=GOLD_)).arrange(DOWN, buff=0.15).move_to(UP * 6.2)
        topv = self.txt("top_view", 28, color=GREY_B).move_to(UP * 4.3)
        sway_l = self.txt("sway", 36).move_to(DOWN * 3.4)
        sync_l = self.txt("sync", 36, color=GOLD_).move_to(DOWN * 3.4)
        damp_l = self.txt("dampers", 40, weight=BOLD, color=GREEN).move_to(DOWN * 3.4)
        with self.narr("n8") as t:
            self.play(FadeOut(VGroup(nobody, sign, extras)), run_time=0.5)
            self.play(FadeIn(VGroup(river, banks)), FadeIn(mb), FadeIn(m_title), FadeIn(topv), run_time=0.8)
            run = rt(t.duration - 1.3)
            self.play(Tm.animate.increment_value(run), Sw.animate.set_value(0.18), FadeIn(sway_l), run_time=run, rate_func=linear)
        with self.narr("n9") as t:
            a = rt(t.duration * 0.6)
            self.play(Tm.animate.increment_value(a), K.animate.set_value(1), Sw.animate.set_value(0.55),
                      FadeOut(sway_l), FadeIn(sync_l), run_time=a, rate_func=linear)
            b = rt(t.duration * 0.4)
            self.play(Tm.animate.increment_value(b), Sw.animate.set_value(0.03), K.animate.set_value(0.2),
                      FadeOut(sync_l), FadeIn(damp_l), run_time=b, rate_func=linear)

        # 8. Tacoma Narrows: not resonance ----------------------------------------------------------
        Tt = ValueTracker(0)
        t_title = VGroup(self.txt("tacoma", 48, weight=BOLD, color=GOLD_),
                         Text(S["tacoma_year"], font="Inter", font_size=44, weight=BOLD, color=GOLD_)).arrange(DOWN, buff=0.15).move_to(UP * 6.0)
        deck_x = always_redraw(lambda: Rectangle(width=4.2, height=0.4, fill_color="#B0B7BF", fill_opacity=1,
                                                 stroke_width=0).rotate(0.42 * np.sin(2.4 * Tt.get_value())).move_to(UP * 1.6))
        winds = always_redraw(lambda: VGroup(*[
            Arrow(LEFT * 1.0, RIGHT * 0.2, color=BLUE_B, stroke_width=5, buff=0).move_to(
                [-4.2 + ((Tt.get_value() * 3 + j * 1.7) % 8.0), 1.6 + y, 0])
            for j, y in enumerate((-1.6, -0.6, 0.5, 1.4))]).set_opacity(0.8))
        res_q = self.txt("res_q", 50).move_to(DOWN * 1.4)
        cross = Cross(res_q, stroke_width=8, color=RED)
        flut = self.txt("flutter", 50, weight=BOLD, color=GOLD_).move_to(DOWN * 2.6)
        with self.narr("n10") as t:
            Tm.clear_updaters()
            self.play(FadeOut(VGroup(river, banks, mb, m_title, topv, damp_l)), run_time=0.5)
            self.play(FadeIn(t_title), FadeIn(deck_x), FadeIn(winds), FadeIn(res_q), run_time=0.6)
            a = rt(t.duration * 0.45 - 1.1)
            self.play(Tt.animate.increment_value(a), run_time=a, rate_func=linear)
            self.play(Create(cross), Tt.animate.increment_value(0.5), run_time=0.5, rate_func=linear)
            b = rt(t.duration * 0.55 - 0.5)
            self.play(FadeIn(flut, shift=UP * 0.2), Tt.animate.increment_value(b), run_time=b, rate_func=linear)

        # 9. Outro -----------------------------------------------------------------------------------
        A.set_value(0)
        sc = scenery()
        calm = always_redraw(lambda: bridge(T.get_value(), 0.0, n=3, march=0.35))
        outro = fit(self.T(S["outro"], font=S["title_font"], font_size=62, weight=HEAVY, color=GOLD_,
                         line_spacing=1.0)).move_to(UP * 5.4)
        brand = Text("The Science Lantern", font="Inter", font_size=46, weight=BOLD, color=GOLD_).move_to(DOWN * 4.4)
        with self.narr("n11") as t:
            deck_x.clear_updaters(); winds.clear_updaters()
            self.play(FadeOut(VGroup(t_title, deck_x, winds, res_q, cross, flut)), run_time=0.5)
            self.play(FadeIn(sc), FadeIn(calm), run_time=0.6)
            a = rt(t.duration * 0.55 - 1.1)
            self.play(T.animate.increment_value(a), run_time=a, rate_func=linear)
            self.play(Write(outro), T.animate.increment_value(1.2), run_time=1.2, rate_func=linear)
            b = rt(t.duration * 0.45 - 1.2)
            self.play(FadeIn(brand), T.animate.increment_value(b), run_time=b, rate_func=linear)
        self.play(T.animate.increment_value(1.5), run_time=1.5, rate_func=linear)


class ResonanceBridgeAR(ResonanceBridge):
    LANG = "ar"

    def voices(self):
        from edge_service import EdgeTTSService
        return EdgeTTSService(voice="ar-SA-HamedNeural", rate="+5%")

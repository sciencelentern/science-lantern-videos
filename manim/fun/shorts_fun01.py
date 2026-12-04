"""Fun Science 01: vertical Shorts (9:16, under 60 s) cut from the "Spoon vs Mug" episode.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_fun01.py ShortSpoonMug
    manim --config_file ../scenes/manim.cfg shorts_fun01.py ShortLiquidMetal
    python ../tools/finish_video.py OUT.mp4 --clips media/videos/shorts_fun01/1920p30/<Scene>.mp4 \
        --srt media/videos/shorts_fun01/1920p30/<Scene>.srt --fast --caption-size 0.055 \
        --watermark ../branding/watermark.png --wm-pos tl --wm-width 0.42

Layout (9 x 16 frame): keep the top-left corner (x < -0.6, y > 6.7) free for the watermark
and the bottom strip (y < -5.4) free for captions.
"""
from fun01_spoon_mug import *

FLOOR_Y = -1.2


def fitw_(m, w):
    return m.scale_to_fit_width(w) if m.width > w else m


class _Short(LectureScene):
    PORTRAIT = True
    CAP_LEN = 34

    def setup_lecture(self):
        super().setup_lecture()
        from kokoro_service import KokoroService
        self.set_speech_service(KokoroService(voice="af_heart", speed=1.05))

    def T(self, s, size=48, color=WHITE, weight=HEAVY):
        return Text(s, font="Inter", font_size=size, color=color, weight=weight)

    def headline(self, a, b, color=GOLD):
        g = VGroup(self.T(a, 64, WHITE), self.T(b, 64, color)).arrange(DOWN, buff=0.2)
        if g.width > 8.2:
            g.scale_to_fit_width(8.2)
        return g.move_to(UP * 5.3)

    def wipe(self, rtime=0.4):
        for m in self.mobjects:
            m.clear_updaters()
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=rtime)

    def follow(self):
        return VGroup(RoundedRectangle(width=7.2, height=1.1, corner_radius=0.3, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      fitw_(self.T("Follow for more everyday science", 34, BLACK), 6.6)).move_to(DOWN * 3.9)


class ShortSpoonMug(_Short):
    N = {
        "hook": "Drop a spoon and a mug on the floor. The spoon? Clink. The mug? Smash! Same fall. So why?",
        "zoom": "Zoom in a billion times. Everything is made of atoms, and atoms always hold on to each other.",
        "mug": "In the mug, atoms are plus and minus, locked in a strict checkerboard. Push one row a little, "
               "and plus meets plus. They hate that! They push apart, and… crack.",
        "spoon": "In the spoon, metal atoms share their electrons in one big sea. Push a row, and nobody fights. "
                 "The electron glue still holds, so the metal just bends.",
        "end": "Strict partners crack. Generous sharers bend. Follow for more everyday science!",
    }
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering, 10th ed., Wiley (2018)"]

    def construct(self):
        self.setup_lecture()
        T = self.T

        # hook ---------------------------------------------------------------------------------------------------
        head = self.headline("SPOON vs MUG", "why one bends, one breaks?")
        head[1].scale(0.6)
        head.arrange(DOWN, buff=0.25).move_to(UP * 5.2)
        floor = VGroup(Line(LEFT * 5, RIGHT * 5, stroke_color=GREY_B, stroke_width=4).move_to(UP * FLOOR_Y),
                       *[Line([x, FLOOR_Y, 0], [x - 0.35, FLOOR_Y - 0.5, 0], stroke_color=GREY_D, stroke_width=2) for x in np.arange(-4.5, 5, 0.9)])
        sp = spoon(LEFT * 2.2 + UP * 2.4).scale(0.9)
        mg = mug(RIGHT * 2.2 + UP * 2.4).scale(0.9)
        with self.say("hook") as t:
            self.play(FadeIn(head), FadeIn(floor), FadeIn(sp), FadeIn(mg), run_time=0.6)
            self.play(sp.animate.rotate(-PI / 2).move_to(LEFT * 2.2 + UP * (FLOOR_Y + 0.25)), run_time=0.6, rate_func=rate_functions.ease_in_quad)
            self.play(Rotate(sp.handle, -0.35, about_point=sp.handle.get_left()), FadeIn(T("bends", 44, GREEN_M).move_to(LEFT * 2.2 + DOWN * 2.4)), run_time=0.6)
            self.wait(rt(t.duration * 0.25 - 1.8, 0.05))
            self.play(mg.animate.move_to(RIGHT * 2.2 + UP * (FLOOR_Y + 0.75)), run_time=0.5, rate_func=rate_functions.ease_in_quad)
            sh = shards(RIGHT * 2.2 + UP * (FLOOR_Y + 0.75)).scale(0.9)
            self.remove(mg); self.add(sh)
            self.play(sh[0].animate.shift(LEFT * 0.7 + UP * 0.2).rotate(0.6), sh[1].animate.shift(RIGHT * 0.8 + UP * 0.1).rotate(-0.7),
                      sh[2].animate.shift(LEFT * 0.4).rotate(0.3), sh[3].animate.shift(RIGHT * 0.3).rotate(-0.2),
                      FadeIn(T("breaks", 44, RED_M).move_to(RIGHT * 2.2 + DOWN * 2.4)), run_time=0.5)
            self.play(GrowFromCenter(T("?", 160, GOLD).move_to(UP * 2.0)), run_time=0.5)

        # zoom -------------------------------------------------------------------------------------------------------
        c0 = UP * 0.6
        lens = Circle(0.3, stroke_color=GOLD, stroke_width=12).move_to(c0)
        cnt = T("× 1 000 000 000", 56, GOLD).move_to(UP * 4.9)
        grid = VGroup(*[buddy(0.38, METAL, None, c0 + np.array([-1.6 + i * 1.07, -1.6 + j * 1.07, 0])) for j in range(4) for i in range(4)])
        hands = VGroup()
        for j in range(4):
            for i in range(4):
                p = c0 + np.array([-1.6 + i * 1.07, -1.6 + j * 1.07, 0])
                if i < 3:
                    hands.add(Line(p + RIGHT * 0.38, p + RIGHT * 0.69, stroke_color=WHITE, stroke_width=6))
                if j < 3:
                    hands.add(Line(p + UP * 0.38, p + UP * 0.69, stroke_color=WHITE, stroke_width=6))
        with self.say("zoom") as t:
            self.wipe()
            self.play(GrowFromCenter(lens), FadeIn(cnt), run_time=0.5)
            self.play(lens.animate.scale(3.1 / 0.3), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(b, scale=0.4) for b in grid], lag_ratio=0.05), run_time=1.2)
            self.wait(rt(t.duration * 0.6 - 2.7, 0.05))
            self.play(Create(hands), run_time=0.8)

        # mug ----------------------------------------------------------------------------------------------------------
        a = 1.0
        cer = VGroup()
        for j in range(4):
            for i in range(6):
                plus = (i + j) % 2 == 0
                cer.add(buddy(0.34 if plus else 0.44, PLUS if plus else MINUS, "+" if plus else "−", np.array([-2.5 + i * a, -1.3 + j * a, 0])))
        mtag = VGroup(T("THE MUG", 60, MINUS), T("strict partners", 40, WHITE, BOLD)).arrange(DOWN, buff=0.2).move_to(UP * 5.2)
        top = VGroup(*[cer[j * 6 + i] for j in (2, 3) for i in range(6)])
        with self.say("mug") as t:
            self.wipe()
            self.play(FadeIn(mtag), LaggedStart(*[FadeIn(b, scale=0.4) for b in cer], lag_ratio=0.03), run_time=1.4)
            self.wait(rt(t.duration * 0.3 - 1.4, 0.05))
            self.play(top.animate.shift(RIGHT * a), run_time=0.8)
            anims, brows = [], VGroup()
            for k in range(6, 18):
                m, br = frown(cer[k])
                anims.append(Transform(cer[k].mouth, m)); brows.add(br)
            self.play(*anims, FadeIn(brows), run_time=0.5)
            self.wait(rt(t.duration * 0.25, 0.05))
            self.play(VGroup(top, VGroup(*brows[6:])).animate.shift(UP * 1.0 + RIGHT * 0.3).rotate(0.08), run_time=0.5)
            self.play(FadeIn(stamp("CRACK!", RED_M, 80).move_to(DOWN * 3.6), scale=1.4), run_time=0.4)

        # spoon --------------------------------------------------------------------------------------------------------
        mc = UP * 0.4
        pool = RoundedRectangle(width=7.0, height=4.6, corner_radius=0.35, fill_color=ELEC, fill_opacity=0.2, stroke_color=ELEC, stroke_width=4).move_to(mc)
        met = VGroup(*[buddy(0.36, METAL, None, mc + np.array([-2.5 + 1.0 * i, -1.5 + 1.0 * j, 0])) for j in range(4) for i in range(6)])
        rng = np.random.default_rng(6)
        es = VGroup(*[Dot(mc + np.array([rng.uniform(-3.3, 3.3), rng.uniform(-2.1, 2.1), 0]), radius=0.07, color=WHITE) for _ in range(60)])
        for d in es:
            d.v = rng.normal(0, 1, 2)

        def jig(m, dt):
            for d in m:
                d.v += rng.normal(0, 3.0, 2) * dt; d.v *= 0.97
                p = d.get_center() + np.array([d.v[0], d.v[1], 0]) * dt * 1.2
                if abs(p[0] - mc[0]) > 3.4: d.v[0] *= -1
                if abs(p[1] - mc[1]) > 2.2: d.v[1] *= -1
                p[0] = np.clip(p[0], mc[0] - 3.4, mc[0] + 3.4); p[1] = np.clip(p[1], mc[1] - 2.2, mc[1] + 2.2)
                d.move_to(p)

        stag = VGroup(T("THE SPOON", 60, METAL), T("shares its electrons", 40, WHITE, BOLD)).arrange(DOWN, buff=0.2).move_to(UP * 5.2)
        mtop = VGroup(*[met[j * 6 + i] for j in (2, 3) for i in range(6)])
        with self.say("spoon") as t:
            self.wipe()
            self.play(FadeIn(stag), LaggedStart(*[FadeIn(b, scale=0.4) for b in met], lag_ratio=0.03), run_time=1.2)
            es.add_updater(jig)
            self.add(es)
            self.play(FadeIn(pool), FadeIn(es), run_time=0.8)
            self.bring_to_front(met)
            self.wait(rt(t.duration * 0.35 - 2.0, 0.05))
            self.play(mtop.animate.shift(RIGHT * 1.0), run_time=1.2)
            self.play(FadeIn(stamp("BENDS!", GREEN_M, 80).move_to(DOWN * 3.6), scale=1.4), run_time=0.4)

        # end ------------------------------------------------------------------------------------------------------------
        rows = VGroup(VGroup(T("strict partners", 52, WHITE), T("CRACK", 64, RED_M)).arrange(DOWN, buff=0.15),
                      VGroup(T("generous sharers", 52, WHITE), T("BEND", 64, GREEN_M)).arrange(DOWN, buff=0.15)).arrange(DOWN, buff=0.9).move_to(UP * 2.2)
        with self.say("end") as t:
            self.wipe()
            self.play(FadeIn(rows[0], shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(rows[1], shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(self.follow(), shift=UP * 0.2), run_time=0.6)
        self.outro(hold=2.5)


class ShortLiquidMetal(_Short):
    N = {
        "hook": "One metal is liquid at room temperature. Another melts only at three times the temperature of lava. How?",
        "grip": "It's all about how tightly atoms hold hands. A weak grip lets go with a little heat. "
                "A strong grip needs a huge amount of heat to break.",
        "hg": "Mercury's atoms barely hold on. It melts at minus thirty-nine degrees, so it's liquid in your room.",
        "w": "Tungsten's atoms hold on like crazy. It melts at three thousand four hundred degrees, about three times "
             "hotter than lava. That's why it glowed inside old light bulbs.",
        "end": "Same idea, wildly different metals. Follow for more everyday science!",
    }
    CAPS = {"hg": "Mercury's atoms barely hold on. It melts at −39 °C, so it's liquid in your room.",
            "w": "Tungsten's atoms hold on like crazy. It melts at 3,422 °C, about 3× hotter than lava. "
                 "That's why it glowed inside old light bulbs."}
    SOURCES = ["Melting points: CRC Handbook of Chemistry and Physics, 97th ed. (2016)",
               "Basaltic lava: about 1,100–1,200 °C (USGS Volcano Hazards Program)"]

    def construct(self):
        self.setup_lecture()
        T = self.T

        # vertical thermometer on the right, labels on the left
        x0, y_lo, y_hi = 1.5, -4.4, 4.0
        def y_of(v):
            return y_lo + (v + 200) / 3800 * (y_hi - y_lo)
        tube = RoundedRectangle(width=0.7, height=y_hi - y_lo + 0.6, corner_radius=0.35, stroke_color=WHITE, stroke_width=4).move_to([x0, (y_hi + y_lo) / 2, 0])
        fill = ValueTracker(-200)
        col = always_redraw(lambda: Rectangle(width=0.44, height=max(0.01, y_of(fill.get_value()) - y_lo + 0.2), stroke_width=0,
                                              fill_color=interpolate_color(ManimColor(ELEC), ManimColor(RED_M), (fill.get_value() + 200) / 3800), fill_opacity=1)
                            .align_to([x0, y_lo - 0.2, 0], DOWN).set_x(x0))

        def mark(v, name, val, color):
            y = y_of(v)
            tick = Line([x0 - 0.55, y, 0], [x0 - 0.35, y, 0], stroke_color=WHITE, stroke_width=4)
            lab = VGroup(T(name, 44, color), T(val, 38, WHITE, BOLD)).arrange(DOWN, buff=0.08, aligned_edge=RIGHT).next_to(tick, LEFT, buff=0.25)
            return VGroup(tick, lab)

        head = self.headline("LIQUID METAL", "vs LAVA ×3")
        with self.say("hook") as t:
            self.play(FadeIn(head), run_time=0.6)
            drop = VGroup(Circle(0.5, fill_color=SILVER, fill_opacity=1, stroke_width=0), Triangle(fill_color=SILVER, fill_opacity=1, stroke_width=0).scale(0.45).shift(UP * 0.5)).move_to(LEFT * 2.0 + UP * 1.2)
            b = bulb(RIGHT * 2.0 + UP * 1.2).scale(1.8)
            self.play(FadeIn(drop, shift=DOWN * 0.3), run_time=0.6)
            self.wait(rt(t.duration * 0.4 - 1.2, 0.05))
            self.play(FadeIn(b, scale=0.6), run_time=0.6)
            self.play(Flash(b[0], color=GOLD, flash_radius=1.1), run_time=0.7)

        def pair(c, strong):
            a_, b_ = buddy(0.5, METAL, None, c + LEFT * 0.75), buddy(0.5, METAL, None, c + RIGHT * 0.75)
            link = Line(a_.get_right(), b_.get_left(), stroke_color=WHITE, stroke_width=14 if strong else 3)
            return VGroup(link, a_, b_)
        weak = pair(UP * 1.6, False)
        strong = pair(DOWN * 1.4, True)
        lw = T("weak grip", 44, ELEC).next_to(weak, UP, buff=0.35)
        ls = T("strong grip", 44, GOLD).next_to(strong, UP, buff=0.35)
        with self.say("grip") as t:
            self.wipe()
            self.play(FadeIn(weak), FadeIn(lw), run_time=0.6)
            self.play(weak[1].animate.shift(LEFT * 0.5), weak[2].animate.shift(RIGHT * 0.5), FadeOut(weak[0]), run_time=1.0)
            self.wait(rt(t.duration * 0.4 - 1.6, 0.05))
            self.play(FadeIn(strong), FadeIn(ls), run_time=0.6)
            self.play(Wiggle(strong, scale_value=1.05), run_time=1.2)

        m_hg = mark(-39, "Mercury", "−39 °C", SILVER)
        m_lv = mark(1100, "Lava", "~1 100 °C", ORANGE)
        m_w = mark(3422, "Tungsten", "3 422 °C", GOLD)
        th_head = T("MELTS AT…", 60, GOLD).move_to(UP * 5.5)
        with self.say("hg") as t:
            self.wipe()
            self.play(FadeIn(th_head), Create(tube), run_time=0.6)
            self.add(col)
            self.play(fill.animate.set_value(-39), run_time=1.0)
            self.play(FadeIn(m_hg, shift=LEFT * 0.2), run_time=0.6)
        with self.say("w") as t:
            self.play(fill.animate.set_value(1100), FadeIn(m_lv, shift=LEFT * 0.2), run_time=1.2)
            self.wait(rt(t.duration * 0.25, 0.05))
            self.play(fill.animate.set_value(3422), run_time=1.6)
            self.play(FadeIn(m_w, shift=LEFT * 0.2), run_time=0.6)
            br = Brace(VGroup(Line([x0 + 0.6, y_of(1100), 0], [x0 + 0.6, y_of(3422), 0])), RIGHT, color=GOLD)
            self.play(FadeIn(br), FadeIn(T("×3", 56, GOLD).next_to(br, RIGHT, buff=0.1)), run_time=0.6)
            self.play(FadeIn(bulb(LEFT * 2.9 + UP * 4.0).scale(1.3), scale=0.6), run_time=0.6)
        col.clear_updaters()

        with self.say("end") as t:
            self.wipe()
            self.play(FadeIn(VGroup(T("weak grip", 52, ELEC), T("→ liquid", 60, SILVER)).arrange(DOWN, buff=0.15).move_to(UP * 3.2), shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(VGroup(T("strong grip", 52, GOLD), T("→ 3× lava", 60, RED_M)).arrange(DOWN, buff=0.15).move_to(UP * 0.6), shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(self.follow(), shift=UP * 0.2), run_time=0.6)
        self.outro(hold=2.5)

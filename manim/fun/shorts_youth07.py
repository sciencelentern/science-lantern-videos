"""Youth-style Shorts, batch 7. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth07.py ShortGeminids

ShortGeminids  the Geminid meteor shower peaks the night of 13-14 Dec 2026 (narrated, EN)

Facts: peak night 13-14 Dec 2026, predicted peak ~05:44 UTC 14 Dec; first-quarter Moon only on 17 Dec, so the
crescent sets early -> dark skies (EarthSky, RMG). Up to ~120 meteors/h from a very dark site (EarthSky).
Parent body: asteroid 3200 Phaethon (~5 km), unusual since most showers come from comets (NASA).
Geminids hit the air at ~35 km/s (NASA: ~78,000 mph) and burn up roughly 80-100 km high.
"""
from youth_kit import *
from branding import play_outro

GREEN_ = "#2ED573"
BG_ = "#0E1117"


def streak(start, length=2.4, angle=-0.6, color=WHITE, width=6):
    d = np.array([np.cos(angle), np.sin(angle), 0])
    return Line(start, start + d * length, stroke_width=width).set_stroke(color=[color, BLACK])


class ShortGeminids(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "Next weekend, the sky is going to rain shooting stars. Up to a hundred and twenty an hour.",
        "when": "It's the Geminid meteor shower. Best night: December thirteenth to fourteenth. And this year the Moon "
                "is a thin crescent that sets early, so the sky stays dark.",
        "rock": "Here's the weird part. Most meteor showers come from comets. The Geminids come from a rocky asteroid "
                "called Phaethon, about five kilometres wide, that leaves a trail of dust around the Sun.",
        "burn": "Every December, Earth ploughs through that trail. Grains, most no bigger than sand, hit the air at "
                "thirty-five kilometres per second, and burn up about a hundred kilometres above your head.",
        "tips": "No telescope needed. Find a dark spot, give your eyes twenty minutes, and look up after midnight. "
                "Anywhere in the sky.",
        "end": "Count how many you see, and tell me in the comments! Follow for more space science!",
    }
    CAPS = {
        "when": "Peak: night of 13–14 Dec 2026. Crescent Moon sets early, so skies stay dark (EarthSky).",
        "rock": "Parent body: asteroid 3200 Phaethon, about 5 km across (NASA).",
        "burn": "About 35 km/s; meteors burn up roughly 80–100 km high (NASA).",
    }
    SOURCES = [
        "EarthSky, \"Geminid meteor shower 2026\": peak 13–14 Dec, up to ~120 meteors/hour, dark skies",
        "Royal Museums Greenwich, \"Geminid meteor shower: when and where to see it\"",
        "NASA Science, \"Geminids\": parent asteroid 3200 Phaethon, ~35 km/s (78,000 mph)",
        "Emoji: Microsoft Fluent Emoji (MIT)",
    ]

    def stars(self):
        rng = np.random.default_rng(21)
        n = 80
        return VGroup(*[Dot(np.array([x, y, 0]), radius=r, color=WHITE, fill_opacity=o) for x, y, r, o in
                        zip(rng.uniform(-4.3, 4.3, n), rng.uniform(-7.5, 7.5, n), rng.uniform(0.01, 0.035, n),
                            rng.uniform(0.3, 0.9, n))])

    def shower(self, n=6, y0=2.5, seed=3, rt=1.2):
        rng = np.random.default_rng(seed)
        ss = [streak(np.array([rng.uniform(-3.5, 2.0), rng.uniform(y0 - 2.5, y0 + 3.5), 0]),
                     rng.uniform(1.4, 2.8), -0.65 + rng.uniform(-0.1, 0.1)) for _ in range(n)]
        self.sfx("whoosh_air", -12)
        self.play(LaggedStart(*[Succession(Create(s, run_time=0.35), FadeOut(s, run_time=0.3)) for s in ss],
                              lag_ratio=0.25), run_time=rt)

    def construct(self):
        self.setup_lecture()
        st = self.stars()
        self.add(st)
        keep = (st,)
        with self.say("hook") as tr:
            self.shower(8, 3.0, 1, 1.6)
            self.slam("SHOOTING STAR RAIN", SKY, UP * 4.4, 74, sound="whoosh_fast")
            self.until(tr, 0.6)
            n = self.T("120 / hour", 110, SUN).move_to(DOWN * 1.0)
            self.fit(n)
            self.sfx("pop_hard", -8)
            self.play(FadeIn(n, scale=1.5), run_time=0.3)
            self.shake(n)
            self.shower(6, -2.5, 2, 1.2)
        self.wipe(keep=keep)

        with self.say("when") as tr:
            t = self.T("GEMINIDS", 96, SKY).move_to(UP * 4.6)
            self.pop(t, sound="whoosh_fast")
            d = self.chip("night of 13 → 14 Dec", SUN, BLACK, 50, UP * 2.6)
            self.pop(d, sound="pop_long")
            self.until(tr, 0.45)
            moon = VGroup(Circle(1.1, fill_color="#F4F1DE", fill_opacity=1, stroke_width=0),
                          Circle(1.1, fill_color=BG_, fill_opacity=1, stroke_width=0).shift(LEFT * 0.45)).move_to(DOWN * 0.6)
            self.play(FadeIn(moon, scale=0.4), run_time=0.4)
            self.sfx("pop_bubble", -8)
            cr = self.chip("thin crescent, sets early", GREEN_, BLACK, 40, DOWN * 2.6)
            self.pop(cr, sound=None)
            self.until(tr, 0.8)
            self.play(moon.animate.shift(DOWN * 5).set_opacity(0), run_time=0.8)
            self.slam("DARK SKY ✓", GREEN_, DOWN * 4.0, 72, sound="pop_long")
        self.wipe(keep=keep)

        with self.say("rock") as tr:
            c = self.T("most showers → comets", 52, GREY_A, BOLD).move_to(UP * 4.4)
            self.fit(c)
            self.pop(c, sound="pop_bubble")
            self.until(tr, 0.2)
            x = Line(c.get_left(), c.get_right(), stroke_color=HOT, stroke_width=8)
            self.sfx("pop_hard", -8)
            self.play(Create(x), run_time=0.3)
            ast = Polygon(*[np.array([np.cos(a) * r, np.sin(a) * r * 0.78, 0]) for a, r in
                            zip(np.linspace(0, TAU, 12, endpoint=False), [1.3, 1.15, 1.4, 1.2, 1.05, 1.35, 1.25, 1.1, 1.4, 1.2, 1.3, 1.1])],
                          fill_color="#6E6259", fill_opacity=1, stroke_color="#A39587", stroke_width=4).move_to(UP * 1.4)
            craters = VGroup(*[Circle(r, fill_color="#544A43", fill_opacity=1, stroke_width=0).move_to(ast.get_center() + p)
                               for r, p in [(0.22, LEFT * 0.4 + UP * 0.3), (0.15, RIGHT * 0.5 + DOWN * 0.2), (0.12, RIGHT * 0.1 + UP * 0.5)]])
            self.sfx("whoosh_air", -8)
            self.play(FadeIn(VGroup(ast, craters), scale=0.3), run_time=0.5)
            nm = self.T("asteroid PHAETHON", 64, SUN).move_to(DOWN * 0.9)
            self.fit(nm)
            self.play(FadeIn(nm, scale=1.3), run_time=0.3)
            self.until(tr, 0.6)
            w = self.chip("≈ 5 km wide", SKY, BLACK, 46, DOWN * 2.3)
            self.pop(w, sound="pop_long")
            self.until(tr, 0.8)
            trail = VGroup(*[Dot(ast.get_center() + RIGHT * (1.6 + 0.35 * i) + DOWN * (0.1 * i), radius=0.05 + 0.01 * (i % 3),
                                 color=GREY_B, fill_opacity=0.9 - 0.06 * i) for i in range(8)])
            self.play(LaggedStart(*[FadeIn(dt, scale=0.2) for dt in trail], lag_ratio=0.12), run_time=0.8)
            self.pop(self.chip("dust trail", GREY_A, BLACK, 40, DOWN * 3.7), sound="pop_bubble")
        self.wipe(keep=keep)

        with self.say("burn") as tr:
            e = self.emo("globe", 2.6).move_to(LEFT * 1.6 + UP * 2.4)
            self.pop(e, sound="whoosh_air")
            dust = VGroup(*[Dot(np.array([x, y, 0]), radius=0.05, color=GREY_B) for x, y in
                            zip(np.linspace(0.6, 3.8, 14), np.random.default_rng(4).uniform(1.4, 3.4, 14))])
            self.play(FadeIn(dust), run_time=0.3)
            self.play(e.animate.shift(RIGHT * 2.8), run_time=1.0)
            self.until(tr, 0.3)
            sand = self.chip("grain of sand", SUN, BLACK, 44, DOWN * 0.4)
            self.pop(sand, sound="pop_bubble")
            self.until(tr, 0.5)
            sp = self.T("35 km/s", 100, HOT).move_to(DOWN * 2.0)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(sp, scale=1.6), run_time=0.3)
            self.shake(sp)
            self.until(tr, 0.78)
            f = self.emo("fire", 1.3).move_to(DOWN * 4.0 + LEFT * 2.6)
            h = self.T("burns ≈ 100 km up", 50, SUN).next_to(f, RIGHT, buff=0.2)
            Group(f, h).move_to(DOWN * 4.0)
            if Group(f, h).width > 8.2:
                Group(f, h).scale(8.2 / Group(f, h).width)
            self.pop(f, h, sound="pop_long")
        self.wipe(keep=keep)

        with self.say("tips") as tr:
            rows = VGroup()
            for i, txt in enumerate(["no telescope", "dark spot", "20 min for your eyes", "after midnight"]):
                num = self.chip(str(i + 1), SKY, BLACK, 44, ORIGIN)
                tx = self.T(txt, 56, WHITE, BOLD).next_to(num, RIGHT, buff=0.3)
                rows.add(VGroup(num, tx))
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(UP * 1.2)
            self.fit(rows)
            fr = [0.0, 0.22, 0.42, 0.72]
            for r, f_ in zip(rows, fr):
                self.until(tr, f_)
                self.pop(r, sound="pop_bubble")
            eyes = self.emo("eyes", 1.6).move_to(DOWN * 3.0)
            self.pop(eyes, sound=None)
            self.shower(5, -2.0, 5, 1.0)
        self.wipe(keep=keep)

        with self.say("end") as tr:
            self.shower(6, 3.0, 9, 1.0)
            c = self.chip("how many did you see?", SUN, BLACK, 46, UP * 1.6)
            self.pop(c, sound="pop_long")
            self.until(tr, 0.5)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)

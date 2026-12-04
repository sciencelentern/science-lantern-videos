"""Youth-style Shorts, batch 4 (EN): trend-driven. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth04.py ShortBodyWrapped   (ShortStaticShock, ShortSnowWhite)

ShortBodyWrapped  "Wrapped" year-in-review format, for your body (December trend)
ShortStaticShock  why doorknobs shock you in winter
ShortSnowWhite    why snow is white when ice is clear
"""
from youth_kit import *

GREEN_ = "#1DB954"      # "wrapped" green
PURPLE_ = "#B388FF"


class ShortBodyWrapped(YouthShort):
    ACCENT = GREEN_
    N = {
        "hook": "Your apps have their year in review. So here's your body's 2026 Wrapped!",
        "heart": "Your heart beat about thirty-seven million times this year. Without a single day off.",
        "breath": "You took around eight million breaths.",
        "blink": "You blinked roughly six million times, about fifteen to twenty times every minute you were awake.",
        "hair": "Your hair grew about fifteen centimetres.",
        "skin": "And you shed tens of thousands of skin cells every minute. Most house dust is not you, though!",
        "sleep": "And if you slept eight hours a night, you spent about one hundred and twenty days asleep.",
        "end": "Top artist of the year? Your heart. Share this with someone who needs to sleep more!",
    }
    CAPS = {}
    SOURCES = [
        "American Heart Association: resting heart rate 60–100 bpm (≈70 bpm × 525,600 min ≈ 37 million)",
        "Cleveland Clinic, Vital signs: 12–20 breaths per minute at rest",
        "Doane, Am. J. Ophthalmol. 89, 507 (1980): spontaneous blink rate ≈ 15–20 per minute",
        "American Academy of Dermatology: hair grows about 15 cm (6 in) per year",
        "American Academy of Dermatology: we shed about 30,000–40,000 skin cells a minute",
        "Layton & Beamer, Environ. Sci. Technol. 43, 8199 (2009): most house dust comes from outdoors",
    ]

    def stat(self, emoji, number, label, color):
        e = self.emo(emoji, 2.0).move_to(UP * 2.2)
        n = self.fit(self.T(number, 120, color), 8.2).move_to(DOWN * 0.3)
        l = self.fit(self.T(label, 50, WHITE, BOLD), 8.0).move_to(DOWN * 1.8)
        return e, n, l

    def card(self, key, emoji, number, label, color):
        with self.say(key) as tr:
            e, n, l = self.stat(emoji, number, label, color)
            self.pop(e, sound="pop_long")
            self.sfx("whoosh_fast", -10)
            self.play(FadeIn(n, scale=1.6), run_time=0.3)
            self.play(FadeIn(l, shift=UP * 0.2), run_time=0.25)
            self.until(tr, 0.98)
        self.wipe(0.25)

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            cal = self.emo("calendar", 2.4).move_to(UP * 1.0)
            self.pop(cal, sound="pop_hard")
            self.slam("YOUR BODY", GREEN_, UP * 4.6, 110, sound="whoosh_fast")
            w = self.chip("2026 WRAPPED", GREEN_, BLACK, 60, DOWN * 1.8)
            self.until(tr, 0.6)
            self.pop(w, sound="pop_silly_cluster", gain=-8)
            self.shake(w)
        self.wipe()

        self.card("heart", "anatomical_heart", "≈ 37,000,000", "heartbeats", HOT)
        self.card("breath", "lungs", "≈ 8,000,000", "breaths", SKY)
        self.card("blink", "eye", "≈ 6,000,000", "blinks", SUN)
        self.card("hair", "scissors", "≈ 15 cm", "of new hair", PINK)
        self.card("skin", "sparkles", "30,000–40,000", "skin cells shed per minute", PURPLE_)
        self.card("sleep", "sleeping_face", "≈ 120 days", "asleep (8 h a night)", SKY)

        with self.say("end") as tr:
            tro = self.emo("trophy", 2.0).move_to(UP * 3.0)
            self.pop(tro, sound="pop_hard")
            t1 = self.T("TOP ARTIST", 60, GREEN_).move_to(UP * 1.2)
            h = self.emo("anatomical_heart", 1.6).move_to(DOWN * 0.4)
            self.play(FadeIn(t1, scale=1.5), run_time=0.3)
            self.pop(h, sound="pop_long")
            self.until(tr, 0.55)
            self.pop(self.follow(DOWN * 2.6), sound=None)
        self.outro(hold=1.8)


class ShortStaticShock(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "Why does every doorknob zap you in winter?",
        "rub": "Walking on a carpet rubs electrons off the floor and onto you. Your body slowly charges up, like a battery.",
        "volts": "How much? On a dry winter day, a walk across a carpet can charge you to around thirty-five thousand volts. "
                 "In humid summer air, only about fifteen hundred.",
        "why": "Why the difference? Humid air leaves a thin film of water on everything, and it quietly leaks your charge "
               "away. Dry winter air can't, so the charge builds up.",
        "zap": "Then you reach for a metal doorknob. Metal lets charge flow easily, so it all jumps across the gap in a tiny "
               "spark. You feel it once it's above about three thousand volts. It's harmless, because the current lasts "
               "only a split second.",
        "tip": "Pro tip: touch the doorknob with a key or a coin first. The spark hits the metal, not your finger!",
    }
    CAPS = {}
    SOURCES = [
        "ESD Association, \"Fundamentals of Electrostatic Discharge, Part 1\": walking across carpet ≈ 1,500 V "
        "(65–90% humidity) to 35,000 V (10–20%)",
        "ESD Association: discharges are felt from about 3,000 V",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            d = self.emo("door", 3.0).move_to(UP * 0.8 + LEFT * 0.8)
            self.pop(d, sound="pop_hard")
            z = self.emo("high_voltage", 1.8).move_to(UP * 0.6 + RIGHT * 1.8)
            self.until(tr, 0.5)
            self.pop(z, sound="whoosh_fast")
            self.shake(z)
            self.slam("ZAP!", SUN, UP * 4.6, 130, sound=None)
        self.wipe()

        with self.say("rub") as tr:
            floor = Rectangle(width=8.4, height=1.0, fill_color="#8E44AD", fill_opacity=0.6, stroke_width=0).move_to(DOWN * 2.2)
            ft = self.T("carpet", 40, GREY_B).next_to(floor, DOWN, buff=0.2)
            s = self.emo("socks", 1.8).move_to(DOWN * 1.0 + LEFT * 2.6)
            self.play(FadeIn(floor), FadeIn(ft), run_time=0.3)
            self.pop(s, sound="pop_long")
            elec = VGroup(*[self.T("−", 54, SKY).move_to(floor.get_center() + RIGHT * x + UP * 0.1)
                            for x in np.linspace(-3.4, 3.4, 9)])
            self.add(elec)
            self.until(tr, 0.3)
            self.play(s.animate.shift(RIGHT * 5.0), *[e.animate.move_to(UP * (0.6 + 0.5 * (i % 3)) + RIGHT * (i - 4) * 0.45)
                                                       for i, e in enumerate(elec)], run_time=1.4)
            bat = self.chip("you = charged up", SKY, BLACK, 46, UP * 3.6)
            self.pop(bat, sound="pop_silly_cluster", gain=-8)
        self.wipe()

        with self.say("volts") as tr:
            self.until(tr, 0.15)
            sn = self.emo("snowflake", 1.5).move_to(UP * 3.3 + LEFT * 2.6)
            w1 = self.T("35,000 V", 100, SUN).move_to(UP * 1.8)
            l1 = self.T("dry winter day", 44, WHITE, BOLD).next_to(w1, DOWN, buff=0.2)
            self.pop(sn, sound="pop_long")
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(w1, scale=1.5), FadeIn(l1), run_time=0.35)
            self.until(tr, 0.75)
            dr = self.emo("droplet", 1.3).move_to(DOWN * 1.2 + LEFT * 2.6)
            w2 = self.T("1,500 V", 80, SKY).move_to(DOWN * 1.9)
            l2 = self.T("humid summer air", 44, WHITE, BOLD).next_to(w2, DOWN, buff=0.2)
            self.pop(dr, sound="pop_bubble")
            self.play(FadeIn(w2), FadeIn(l2), run_time=0.3)
        self.wipe()

        with self.say("why") as tr:
            dr = self.emo("droplet", 2.2).move_to(UP * 2.0 + LEFT * 1.8)
            t = self.chip("water film leaks charge", SKY, BLACK, 40, UP * 0.0)
            self.pop(dr, sound="water_splash", gain=-12)
            self.pop(t, sound=None)
            self.until(tr, 0.6)
            ice = self.emo("cold_face", 2.0).move_to(DOWN * 2.2 + RIGHT * 1.2)
            t2 = self.chip("dry air: charge builds up", SUN, BLACK, 40, DOWN * 3.8)
            self.pop(ice, t2, sound="pop_long")
        self.wipe()

        with self.say("zap") as tr:
            hand = self.emo("hand_with_fingers_splayed", 2.2).move_to(UP * 1.0 + LEFT * 2.2)
            knob = Circle(radius=0.8, fill_color="#C9A227", fill_opacity=1, stroke_color="#7D6608", stroke_width=6).move_to(UP * 1.0 + RIGHT * 2.2)
            self.pop(hand, knob, sound="pop_long")
            self.play(hand.animate.shift(RIGHT * 2.2), run_time=0.6)
            spark = VMobject(stroke_color=SUN, stroke_width=10).set_points_as_corners(
                [hand.get_right() + LEFT * 0.1, hand.get_right() + RIGHT * 0.25 + UP * 0.25,
                 hand.get_right() + RIGHT * 0.4 + DOWN * 0.15, knob.get_left()])
            self.sfx("whoosh_light_pop", -4)
            self.play(Create(spark), run_time=0.12)
            self.play(FadeOut(spark), run_time=0.2)
            self.until(tr, 0.5)
            th = self.chip("felt above ~3,000 V", HOT, WHITE, 42, DOWN * 1.6)
            self.pop(th, sound=None)
            self.until(tr, 0.78)
            ok = self.chip("harmless: a split second", GREEN_, BLACK, 42, DOWN * 3.2)
            self.pop(ok, sound="pop_bubble")
        self.wipe()

        with self.say("tip") as tr:
            k = self.emo("key", 2.4).move_to(UP * 1.6)
            self.pop(k, sound="pop_hard")
            self.slam("PRO TIP", SUN, UP * 4.6, 100, sound=None)
            t = self.chip("touch metal with a key first", SUN, BLACK, 42, DOWN * 0.8)
            self.pop(t, sound=None)
            self.until(tr, 0.6)
            self.pop(self.follow(DOWN * 2.6), sound="pop_long")
        self.outro(hold=1.8)


class ShortSnowWhite(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "Ice is clear. So why is snow white?",
        "light": "Sunlight is a mix of all colours. When it hits a clear block of ice, most of it goes straight through.",
        "flakes": "But snow is millions of tiny ice crystals with air in between. Every crystal has lots of faces, and each "
                  "face bends and bounces the light a little.",
        "white": "After bouncing off thousands of faces, all the colours come back out together. And all colours mixed "
                 "together look white!",
        "blue": "Bonus: deep snow, or a big chunk of glacier ice, can look blue. Ice soaks up a tiny bit of red light, and "
                "over a long path you start to see it.",
    }
    CAPS = {}
    SOURCES = [
        "National Snow and Ice Data Center (NSIDC), \"Snow: Why is snow white?\"",
        "Warren, \"Optical properties of snow\", Rev. Geophys. Space Phys. 20, 67 (1982)",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            ice = self.emo("ice", 2.4).move_to(UP * 1.4 + LEFT * 1.8)
            sm = self.emo("snowman", 2.4).move_to(UP * 1.4 + RIGHT * 1.8)
            self.pop(ice, sound="pop_long")
            self.pop(sm, sound="pop_long")
            l1 = self.chip("clear", SKY, BLACK, 44).next_to(ice, DOWN, buff=0.3)
            l2 = self.chip("white?!", WHITE, BLACK, 44).next_to(sm, DOWN, buff=0.3)
            self.pop(l1, l2, sound=None)
            self.slam("WHY?", SKY, UP * 4.6, 120, sound="whoosh_fast")
        self.wipe()

        with self.say("light") as tr:
            sun = self.emo("sun", 1.8).move_to(UP * 3.4 + LEFT * 2.8)
            self.pop(sun, sound="pop_long")
            cols = [HOT, "#FF9F43", SUN, "#2ED573", SKY, PURPLE_]
            beam = VGroup(*[Line(LEFT * 3.6 + UP * (2.0 - 0.08 * i), RIGHT * 3.6 + DOWN * (0.6 + 0.08 * i),
                                 stroke_color=c, stroke_width=6) for i, c in enumerate(cols)])
            block = RoundedRectangle(width=2.0, height=2.6, corner_radius=0.2, fill_color=SKY, fill_opacity=0.18,
                                     stroke_color=SKY, stroke_width=4).move_to(UP * 0.7)
            self.play(FadeIn(block), run_time=0.3)
            self.play(Create(beam), run_time=0.9)
            t = self.chip("straight through", SKY, BLACK, 44, DOWN * 2.6)
            self.pop(t, sound=None)
        self.wipe()

        with self.say("flakes") as tr:
            rng = np.random.default_rng(4)
            flakes = VGroup()
            for _ in range(26):
                hexa = RegularPolygon(6, radius=rng.uniform(0.25, 0.5), stroke_color=SKY, stroke_width=4,
                                      fill_color=WHITE, fill_opacity=0.12).rotate(rng.uniform(0, 1))
                hexa.move_to(RIGHT * rng.uniform(-3.4, 3.4) + UP * rng.uniform(-1.8, 3.0))
                flakes.add(hexa)
            self.sfx("whoosh_air", -10)
            self.play(LaggedStart(*[FadeIn(f, scale=0.3) for f in flakes], lag_ratio=0.04), run_time=1.2)
            self.until(tr, 0.55)
            pts = [LEFT * 3.8 + UP * 2.6]
            for f in flakes[:7]:
                pts.append(f.get_center())
            ray = VMobject(stroke_color=SUN, stroke_width=6).set_points_as_corners(pts)
            self.play(Create(ray), run_time=1.4)
            t = self.chip("bounce, bounce, bounce…", SUN, BLACK, 42, DOWN * 3.2)
            self.pop(t, sound="boing", gain=-14)
        self.wipe()

        with self.say("white") as tr:
            cols = [HOT, "#FF9F43", SUN, "#2ED573", SKY, PURPLE_]
            dots = VGroup(*[Circle(radius=0.55, fill_color=c, fill_opacity=0.9, stroke_width=0) for c in cols]
                          ).arrange(RIGHT, buff=0.15).move_to(UP * 2.4)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.1), run_time=0.6)
            self.until(tr, 0.5)
            w = Circle(radius=1.3, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(DOWN * 0.6)
            self.sfx("pop_silly_cluster", -8)
            self.play(*[d.animate.move_to(w.get_center()).set_opacity(0) for d in dots], FadeIn(w), run_time=0.6)
            t = self.chip("all colours = WHITE", WHITE, BLACK, 48, DOWN * 3.0)
            self.pop(t, sound=None)
        self.wipe()

        with self.say("blue") as tr:
            gem = self.emo("ice", 2.6).move_to(UP * 1.6)
            self.pop(gem, sound="pop_long")
            self.slam("BONUS", SKY, UP * 4.6, 100, sound=None)
            t = self.chip("thick ice looks blue", SKY, BLACK, 44, DOWN * 0.6)
            self.pop(t, sound=None)
            self.until(tr, 0.55)
            r = self.chip("ice absorbs a bit of red", HOT, WHITE, 40, DOWN * 2.0)
            self.pop(r, sound=None)
            self.pop(self.follow(DOWN * 3.6), sound="pop_long")
        self.outro(hold=1.8)

"""Youth-style Shorts, batch 6. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth06.py ShortVoyagerLightDay
    manim --config_file ../scenes/manim.cfg shorts_youth06.py LightAge           (LightAgeAR)  <- no narration: EN + AR

ShortVoyagerLightDay  Voyager 1 is now one light-day from Earth (narrated, EN; NASA milestone of 18 Nov 2026)
LightAge(AR)          how old is the light you see? Moon, Sun, Voyager 1, Proxima, Andromeda (text only, EN and AR)

Numbers (checked with Python): 1 light-day = 299 792.458 km/s x 86 400 s = 2.59e10 km (= 173 AU, ~16.1 billion miles);
  Moon 384 400 km -> 1.3 s;  Sun 1 AU -> 499 s = 8 min 19 s;  Voyager 1 ~ 61 000 km/h (about 17 km/s)
"""
from youth_kit import *
from branding import play_outro

PURPLE_ = "#B388FF"
GREEN_ = "#2ED573"


def voyager(h=1.6):
    dish = Arc(radius=0.55, start_angle=PI * 1.15, angle=PI * 0.7, stroke_color=WHITE, stroke_width=6)
    dishf = Sector(radius=0.55, start_angle=PI * 1.15, angle=PI * 0.7, fill_color=GREY_B, fill_opacity=0.9, stroke_width=0)
    body = Square(0.34, fill_color=GREY_C, fill_opacity=1, stroke_color=WHITE, stroke_width=3).next_to(dish, UP, buff=-0.05)
    boom = Line(body.get_right(), body.get_right() + RIGHT * 1.1 + UP * 0.25, stroke_color=GREY_A, stroke_width=4)
    rtg = Line(body.get_left(), body.get_left() + LEFT * 0.8 + DOWN * 0.1, stroke_color=GREY_A, stroke_width=6)
    g = VGroup(dishf, dish, body, boom, rtg).rotate(PI)
    return g.scale_to_fit_height(h)


class ShortVoyagerLightDay(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "A spacecraft launched in nineteen seventy-seven is now so far away, that light needs a whole day to reach it.",
        "what": "On November eighteenth, twenty twenty-six, NASA's Voyager one became the first human-made object one "
                "light-day from Earth. That's about twenty-six billion kilometres.",
        "call": "So if engineers send it a command, it arrives a day later. And the answer? Another day. Two days, just "
                "to say hello.",
        "speed": "It's still flying at about sixty-one thousand kilometres per hour, powered by a slowly fading nuclear "
                 "battery. Most of its instruments are now switched off, to save power.",
        "record": "And on board, a golden record, with sounds and pictures of Earth, in case anyone ever finds it.",
        "end": "Forty-nine years, and still talking to us. Follow for more space science!",
    }
    CAPS = {
        "what": "18 Nov 2026: Voyager 1 is one light-day away, about 25.9 billion km (NASA).",
        "speed": "About 61,000 km/h (17 km/s). Power: a radioisotope generator, slowly fading.",
    }
    SOURCES = [
        "NASA, \"NASA's Voyager 1 makes history, reaching one light-day from Earth\" (18 Nov 2026)",
        "NASA Scientific Visualization Studio, \"How far away is Voyager 1? One light-day, explained\"",
        "NASA JPL, Voyager mission status and The Golden Record",
        "1 light-day = 299,792 km/s × 86,400 s ≈ 25.9 billion km",
    ]

    def construct(self):
        self.setup_lecture()
        stars = VGroup(*[Dot(np.array([x, y, 0]), radius=r, color=WHITE, fill_opacity=o) for x, y, r, o in
                         zip(np.random.default_rng(7).uniform(-4.3, 4.3, 70), np.random.default_rng(8).uniform(-7.5, 7.5, 70),
                             np.random.default_rng(9).uniform(0.01, 0.035, 70), np.random.default_rng(10).uniform(0.3, 0.9, 70))])
        self.add(stars)
        keep = (stars,)
        with self.say("hook") as tr:
            v = voyager(1.8).move_to(UP * 0.8)
            self.pop(v, sound="whoosh_air")
            self.slam("1977 → 1 LIGHT-DAY", SKY, UP * 4.4, 76, sound="whoosh_fast")
            self.until(tr, 0.55)
            ck = self.emo("timer_clock", 1.8).move_to(DOWN * 2.4 + LEFT * 1.6)
            t = self.T("24 h", 90, SUN).next_to(ck, RIGHT, buff=0.3)
            self.pop(ck, t, sound="pop_hard")
            self.shake(t)
        self.wipe(keep=keep)

        with self.say("what") as tr:
            cal = self.emo("calendar", 1.8).move_to(UP * 4.0 + LEFT * 2.2)
            d = self.T("18 Nov 2026", 64, SUN).next_to(cal, RIGHT, buff=0.3)
            self.pop(cal, d, sound="pop_long")
            e = self.emo("globe", 1.1).move_to(LEFT * 3.4 + UP * 0.8)
            v = voyager(0.9).move_to(RIGHT * 3.4 + UP * 0.8)
            line = DashedLine(e.get_right(), v.get_left(), stroke_color=SKY, stroke_width=5)
            self.until(tr, 0.2)
            self.play(FadeIn(e, scale=0.3), run_time=0.3)
            self.sfx("whoosh_air", -8)
            self.play(Create(line), FadeIn(v, shift=RIGHT * 0.3), run_time=1.0)
            first = self.chip("first ever", PINK, BLACK, 42, DOWN * 0.8)
            self.pop(first, sound="pop_bubble")
            self.until(tr, 0.72)
            km = self.T("≈ 26 billion km", 76, SKY).move_to(DOWN * 2.6)
            self.fit(km)
            self.sfx("pop_hard", -8)
            self.play(FadeIn(km, scale=1.5), run_time=0.3)
        self.wipe(keep=keep)

        with self.say("call") as tr:
            e = self.emo("globe", 1.4).move_to(LEFT * 3.0 + UP * 2.2)
            v = voyager(1.1).move_to(RIGHT * 3.0 + UP * 2.2)
            self.add(e, v)
            self.play(FadeIn(e), FadeIn(v), run_time=0.3)
            sig = Dot(e.get_right(), radius=0.16, color=SUN)
            self.sfx("whoosh_light_pop", -8)
            self.play(sig.animate.move_to(v.get_left()), run_time=1.2, rate_func=linear)
            d1 = self.chip("1 day", SUN, BLACK, 46, UP * 0.6)
            self.pop(d1, sound="pop_long")
            self.until(tr, 0.4)
            sig2 = Dot(v.get_left(), radius=0.16, color=GREEN_)
            self.sfx("whoosh_light_pop", -8)
            self.play(FadeOut(sig), sig2.animate.move_to(e.get_right()), run_time=1.2, rate_func=linear)
            d2 = self.chip("+1 day", GREEN_, BLACK, 46, DOWN * 0.8)
            self.pop(d2, sound="pop_long")
            self.until(tr, 0.75)
            self.slam("2 DAYS TO SAY HI", HOT, DOWN * 2.8, 70, sound="whoosh_fast")
        self.wipe(keep=keep)

        with self.say("speed") as tr:
            r = self.emo("rocket", 2.0).move_to(UP * 3.6)
            self.pop(r, sound="whoosh_fast")
            sp = self.T("61,000 km/h", 84, SKY).move_to(UP * 1.4)
            self.play(FadeIn(sp, scale=1.4), run_time=0.3)
            self.until(tr, 0.35)
            bolt = self.emo("high_voltage", 1.5).move_to(DOWN * 0.8 + LEFT * 2.6)
            bt = self.T("nuclear battery", 50, SUN, BOLD).next_to(bolt, RIGHT, buff=0.2)
            self.pop(bolt, bt, sound="pop_bubble")
            bar = Rectangle(width=6.0, height=0.6, stroke_color=WHITE, stroke_width=4).move_to(DOWN * 2.4)
            fill = Rectangle(width=5.8, height=0.45, fill_color=GREEN_, fill_opacity=1, stroke_width=0).move_to(bar)
            self.play(Create(bar), FadeIn(fill), run_time=0.3)
            self.play(fill.animate.stretch_to_fit_width(1.4).align_to(bar, LEFT).shift(RIGHT * 0.1).set_color(HOT), run_time=1.4)
            self.until(tr, 0.7)
            off = self.chip("most instruments: OFF", HOT, WHITE, 42, DOWN * 3.7)
            self.pop(off, sound="pop_long")
        self.wipe(keep=keep)

        with self.say("record") as tr:
            disc = VGroup(*[Circle(r, stroke_color="#D4AC0D", stroke_width=3) for r in np.linspace(0.3, 2.0, 9)],
                          Circle(2.05, fill_color="#B7950B", fill_opacity=0.9, stroke_width=0)).move_to(UP * 1.6)
            disc[-1].set_z_index(-1)
            self.sfx("whoosh_air", -8)
            self.play(FadeIn(disc, scale=0.3), run_time=0.5)
            self.play(Rotate(disc, angle=PI, run_time=1.2))
            gl = self.T("THE GOLDEN RECORD", 60, SUN).move_to(DOWN * 1.4)
            self.fit(gl)
            self.play(FadeIn(gl, scale=1.3), run_time=0.3)
            self.until(tr, 0.6)
            row = self.row(self.emo("speaker_high_volume", 1.2), self.emo("globe", 1.2), self.emo("person", 1.2)).move_to(DOWN * 3.2)
            self.pop(*row, sound="pop_bubble")
        self.wipe(keep=keep)

        with self.say("end") as tr:
            v = voyager(1.8).move_to(UP * 2.4)
            self.pop(v, sound="pop_hard")
            t = self.chip("49 years and counting", SKY, BLACK, 46, UP * 0.0)
            self.pop(t, sound=None)
            self.until(tr, 0.5)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)


# ================================================================ no narration: EN + AR
TXT = {
    "en": dict(q1="How old is the light", q2="you are seeing?", moon="the Moon", sun="the Sun", voy="Voyager 1",
               prox="nearest star", andr="Andromeda galaxy", s13="1.3 seconds", m8="8 minutes 20 s", d1="1 day",
               y42="4.2 years", my25="2.5 million years", end1="Looking far away", end2="= looking back in time",
               follow="Follow for more science!", heading="Sources", font="Inter"),
    "ar": dict(q1="كم عمر الضوء", q2="الذي تراه؟", moon="القمر", sun="الشمس", voy="فوياجر 1",
               prox="أقرب نجم", andr="مجرة أندروميدا", s13="1.3 ثانية", m8="8 دقائق و20 ثانية", d1="يوم واحد",
               y42="4.2 سنة", my25="2.5 مليون سنة", end1="النظر بعيدًا", end2="= النظر إلى الماضي",
               follow="تابعنا لمزيد من العلم!", heading="المصادر", font="Tajawal"),
}
SRC = {
    "en": ["Speed of light 299,792 km/s; Moon at 384,400 km → 1.3 s; Sun at 1 AU → 499 s (NASA)",
           "NASA, Voyager 1 one light-day from Earth (18 Nov 2026)",
           "NASA: Proxima Centauri ≈ 4.2 light-years; Andromeda ≈ 2.5 million light-years",
           "Emoji: Microsoft Fluent Emoji (MIT)"],
    "ar": ["سرعة الضوء 299,792 كم/ث؛ القمر على بعد 384,400 كم ← 1.3 ث؛ الشمس على بعد وحدة فلكية ← 499 ث (ناسا)",
           "ناسا: فوياجر 1 على بعد يوم ضوئي من الأرض (18 نوفمبر 2026)",
           "ناسا: بروكسيما قنطورس نحو 4.2 سنة ضوئية؛ أندروميدا نحو 2.5 مليون سنة ضوئية",
           "الرموز التعبيرية: Microsoft Fluent Emoji برخصة MIT"],
}


class LightAge(Scene):
    LANG = "en"

    def T(self, s, size=60, color=WHITE, weight=HEAVY):
        return Text(s, font=TXT[self.LANG]["font"], font_size=size, color=color, weight=weight)

    def fit(self, m, w=8.2):
        return m.scale_to_fit_width(w) if m.width > w else m

    def emo(self, name, h=1.6):
        return ImageMobject(str(EMOJI / f"{name}.png")).set_height(h)

    def sfx(self, name, gain=-16, offset=0.0):
        name = halal_sfx(name)
        if name is None:
            return
        p = SFX / f"{name}.mp3"
        if not p.exists():
            p = SFX / f"{name}.wav"
        if p.exists():
            self.add_sound(str(p), time_offset=offset, gain=gain)

    def chip_(self, text, color, size, pos):
        t = self.T(text, size, BLACK)
        box = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.45, corner_radius=0.25, fill_color=color, fill_opacity=1, stroke_width=0)
        return VGroup(box, t.move_to(box)).move_to(pos)

    def construct(self):
        L = TXT[self.LANG]
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=SKY, fill_opacity=0.035) for r in (6.5, 5.0, 3.6)]).move_to(UP * 1.0)
        rng = np.random.default_rng(3)
        stars = VGroup(*[Dot(np.array([rng.uniform(-4.3, 4.3), rng.uniform(-7.5, 7.5), 0]), radius=rng.uniform(0.01, 0.035), color=WHITE,
                             fill_opacity=rng.uniform(0.3, 0.9)) for _ in range(70)])
        self.add(glow, stars)

        eye = self.emo("eyes", 2.2).move_to(UP * 1.0)
        q1 = self.fit(self.T(L["q1"], 80, WHITE)).move_to(UP * 4.8)
        q2 = self.fit(self.T(L["q2"], 80, SKY)).move_to(UP * 3.7)
        self.sfx("whoosh_fast")
        self.play(FadeIn(q1, scale=1.5), run_time=0.3)
        self.play(FadeIn(q2, scale=1.5), run_time=0.3)
        self.sfx("pop_hard")
        self.play(FadeIn(eye, scale=0.3, rate_func=back_out), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(Group(eye, q1, q2)), run_time=0.3)

        steps = [("moon", None, L["moon"], L["s13"], "#D5D8DC"), ("sun", "sun", L["sun"], L["m8"], SUN),
                 ("voy", None, L["voy"], L["d1"], SKY), ("prox", "glowing_star", L["prox"], L["y42"], PINK),
                 ("andr", "sparkles", L["andr"], L["my25"], PURPLE_)]
        prev = None
        for k, (key, em, name, val, col) in enumerate(steps):
            if key == "moon":
                icon = VGroup(Circle(1.1, fill_color="#D5D8DC", fill_opacity=1, stroke_width=0),
                              *[Circle(r, fill_color="#AAB7B8", fill_opacity=1, stroke_width=0).move_to(np.array([x, y, 0])) for x, y, r in ((-0.4, 0.3, 0.2), (0.35, -0.2, 0.28), (0.1, 0.55, 0.12))])
                icon.move_to(UP * 2.0)
            elif key == "voy":
                icon = voyager(2.0).move_to(UP * 2.0)
            elif key == "andr":
                icon = VGroup(*[Ellipse(width=4.0 - 0.6 * i, height=1.4 - 0.2 * i, fill_color=PURPLE_, fill_opacity=0.18 + 0.12 * i, stroke_width=0) for i in range(5)]).rotate(0.4).move_to(UP * 2.0)
            else:
                icon = self.emo(em, 2.4).move_to(UP * 2.0)
            step = self.T(f"{k + 1}/5", 40, GREY_B, BOLD).move_to(UP * 5.4)
            nm = self.fit(self.T(name, 64, col)).move_to(DOWN * 0.5)
            arrow = self.T("↓", 60, WHITE).move_to(DOWN * 1.6)
            v = self.fit(self.T(val, 90, WHITE), 8.4).move_to(DOWN * 2.9)
            if prev is not None:
                self.play(FadeOut(prev, shift=LEFT * 0.6), run_time=0.3)
            self.sfx("pop_hard")
            self.play(FadeIn(icon, scale=0.3, rate_func=back_out), FadeIn(step), run_time=0.4)
            self.play(FadeIn(nm, shift=UP * 0.2), run_time=0.3)
            self.wait(0.6)
            self.sfx("whoosh_fast")
            self.play(FadeIn(arrow), FadeIn(v, scale=1.6), run_time=0.35)
            self.wait(2.4)
            prev = Group(icon, step, nm, arrow, v)
        self.play(FadeOut(prev, shift=LEFT * 0.6), run_time=0.3)

        e1 = self.fit(self.T(L["end1"], 76, WHITE)).move_to(UP * 2.2)
        e2 = self.fit(self.T(L["end2"], 76, SKY)).move_to(UP * 0.9)
        ex = self.emo("exploding_head", 2.2).move_to(DOWN * 1.6)
        fl = self.chip_(L["follow"], SUN, 42, DOWN * 3.9)
        self.sfx("whoosh_fast")
        self.play(FadeIn(e1, scale=1.4), run_time=0.3)
        self.play(FadeIn(e2, scale=1.4), run_time=0.3)
        self.sfx("pop_silly_cluster", -14)
        self.play(FadeIn(ex, scale=0.3, rate_func=back_out), run_time=0.4)
        self.wait(1.4)
        self.sfx("pop_long")
        self.play(FadeIn(fl, scale=0.3, rate_func=back_out), run_time=0.35)
        self.wait(1.6)
        play_outro(self, SRC[self.LANG], portrait=True, hold=6.0, heading=L["heading"], font=L["font"], rtl=self.LANG == "ar")


class LightAgeAR(LightAge):
    LANG = "ar"

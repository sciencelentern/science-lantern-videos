"""Youth-style Shorts, batch 5. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth05.py ShortPruneFingers   (ShortBreathSteam)
    manim --config_file ../scenes/manim.cfg shorts_youth05.py SunEarths           (SunEarthsAR)  <- no narration: EN + AR

ShortPruneFingers  why fingers wrinkle in the bath (narrated, EN)
ShortBreathSteam   why you can see your breath in winter (narrated, EN)
SunEarths(AR)      how many Earths fit inside the Sun? (text only, sound effects, EN and AR)
"""
from youth_kit import *
from branding import play_outro

PURPLE_ = "#B388FF"
GREEN_ = "#2ED573"


class ShortPruneFingers(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "Why do your fingers turn into raisins in the bath?",
        "myth": "Most people think the skin just soaks up water and swells. But that's not the whole story.",
        "nerve": "It's actually your nervous system at work. After a few minutes in water, nerves tell the tiny blood "
                 "vessels under your fingertips to tighten. The skin above gets pulled down into wrinkles.",
        "proof": "The proof? If the nerves to a finger are cut, that finger stays smooth. Doctors have even used "
                 "wrinkling to test whether nerves are working.",
        "why": "But why would your body do this on purpose? One idea: wrinkles work like the treads on a tyre, helping "
               "you grip wet things. Some experiments found that. Others didn't. Scientists are still arguing!",
        "end": "So next bath, look at your fingers: that's your brain doing it. Follow for more weird body science!",
    }
    CAPS = {}
    SOURCES = [
        "Lewis & Pickering, Clin. Sci. 2, 149 (1936): no wrinkling in denervated fingers",
        "Wilder-Smith, Clin. Auton. Res. 14, 125 (2004): water immersion wrinkling as a test of sympathetic function",
        "Kareklas, Nettle & Smulders, Biol. Lett. 9, 20120999 (2013): wrinkled fingers handled wet objects faster",
        "Haseleu et al., PLoS ONE 9, e84949 (2014): found no grip advantage",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            b = self.emo("bathtub", 3.0).move_to(UP * 0.6)
            self.pop(b, sound="water_splash", gain=-12)
            self.slam("RAISIN FINGERS?", SKY, UP * 4.4, 84, sound="whoosh_fast")
            h = self.emo("hand_with_fingers_splayed", 1.8).move_to(DOWN * 2.6)
            self.until(tr, 0.55)
            self.pop(h, sound="pop_long")
            self.shake(h)
        self.wipe()

        with self.say("myth") as tr:
            d = self.emo("droplet", 2.0).move_to(UP * 2.2)
            m = self.chip("skin soaks up water?", SKY, BLACK, 46, ORIGIN)
            self.pop(d, sound="pop_bubble")
            self.pop(m, sound=None)
            self.until(tr, 0.6)
            x = self.T("NOT THE WHOLE STORY", 54, HOT).move_to(DOWN * 2.0)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(x, scale=1.6), run_time=0.3)
            self.shake(x)
        self.wipe()

        with self.say("nerve") as tr:
            br = self.emo("brain", 2.0).move_to(UP * 3.6 + LEFT * 2.2)
            self.pop(br, sound="pop_hard")
            sig = Arrow(UP * 2.6 + LEFT * 1.4, UP * 0.9 + RIGHT * 0.3, buff=0, color=SUN, stroke_width=10)
            t1 = self.T("nerve signal", 40, SUN, BOLD).next_to(sig, RIGHT, buff=0.1).shift(UP * 0.4)
            self.sfx("whoosh_light_pop", -8)
            self.play(GrowArrow(sig), FadeIn(t1), run_time=0.5)
            # skin cross-section: flat line -> wavy line as vessels tighten
            flat = FunctionGraph(lambda x: 0, x_range=[-3.6, 3.6], color="#F5CBA7", stroke_width=14).move_to(DOWN * 0.6)
            vess = VGroup(*[Circle(0.32, stroke_color=HOT, stroke_width=8).move_to(DOWN * 1.5 + RIGHT * x) for x in (-2.4, -0.8, 0.8, 2.4)])
            vl = self.T("blood vessels", 38, HOT, BOLD).move_to(DOWN * 2.6)
            self.play(Create(flat), FadeIn(vess), FadeIn(vl), run_time=0.6)
            self.until(tr, 0.45)
            wavy = FunctionGraph(lambda x: 0.28 * np.cos(x * PI / 1.6 + PI), x_range=[-3.6, 3.6], color="#F5CBA7", stroke_width=14).move_to(DOWN * 0.75)
            self.sfx("squeaky_toy", -14)
            self.play(Transform(flat, wavy), *[v.animate.scale(0.45) for v in vess], run_time=1.0)
            w = self.chip("vessels tighten = wrinkles", SKY, BLACK, 40, DOWN * 3.7)
            self.pop(w, sound="pop_long")
        self.wipe()

        with self.say("proof") as tr:
            h = self.emo("hand_with_fingers_splayed", 2.4).move_to(UP * 2.0)
            self.pop(h, sound="pop_long")
            cut = self.chip("nerve cut = finger stays smooth", HOT, WHITE, 38, DOWN * 0.4)
            self.until(tr, 0.15)
            self.pop(cut, sound="whoosh_fast")
            self.until(tr, 0.6)
            doc = self.emo("magnifying_glass_tilted_left", 1.6).move_to(DOWN * 2.2 + LEFT * 2.4)
            t = self.T("a real nerve test", 46, SUN, BOLD).move_to(DOWN * 2.2 + RIGHT * 0.7)
            self.pop(doc, t, sound="pop_bubble")
        self.wipe()

        with self.say("why") as tr:
            q = self.emo("thinking_face", 2.0).move_to(UP * 3.4)
            self.pop(q, sound="pop_long")
            treads = VGroup(*[Line(UP * 0.5, DOWN * 0.5, stroke_color=GREY_B, stroke_width=10).move_to(RIGHT * (x * 0.45) + UP * 0.9) for x in range(-6, 7)])
            tl = self.T("like tyre treads?", 50, WHITE, BOLD).move_to(DOWN * 0.3)
            self.until(tr, 0.2)
            self.play(LaggedStart(*[Create(l) for l in treads], lag_ratio=0.05), FadeIn(tl), run_time=0.8)
            self.until(tr, 0.6)
            y = self.chip("some studies: yes", GREEN_, BLACK, 40, DOWN * 1.8)
            self.pop(y, sound="pop_bubble")
            self.until(tr, 0.72)
            n = self.chip("others: no", HOT, WHITE, 40, DOWN * 3.1)
            self.pop(n, sound="pop_bubble")
            self.until(tr, 0.86)
            self.slam("STILL DEBATED", SUN, UP * 1.0 + DOWN * 0.0, 70, sound="whoosh_fast")
        self.wipe()

        with self.say("end") as tr:
            br = self.emo("brain", 2.2).move_to(UP * 2.2)
            self.pop(br, sound="pop_hard")
            t = self.chip("your brain did that", SKY, BLACK, 46, UP * 0.0)
            self.pop(t, sound=None)
            self.until(tr, 0.5)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)


class ShortBreathSteam(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "Why can you see your breath when it's cold?",
        "warm": "The air in your lungs is warm, about thirty-five degrees, and full of invisible water vapour.",
        "cold": "When you breathe out into freezing air, that vapour cools down fast. Cold air can't hold as much water "
                "vapour as warm air.",
        "cloud": "So the extra vapour turns into millions of tiny water droplets. You just made a mini cloud! Real clouds "
                 "form in exactly the same way.",
        "summer": "On a warm day, the air can hold all that vapour, so your breath stays invisible. It usually shows up "
                  "once it's colder than about seven degrees, but humid days make it easier.",
        "end": "So every winter morning, you're a tiny cloud machine. Follow for more!",
    }
    CAPS = {}
    SOURCES = [
        "Library of Congress, Everyday Mysteries: \"Why can we see our breath in the cold?\"",
        "NOAA / National Weather Service JetStream: how clouds form (cooling to the dew point)",
        "Exhaled air is close to body temperature (≈ 32–35 °C) and nearly saturated with water vapour",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            f = self.emo("face_exhaling", 3.0).move_to(UP * 0.8)
            self.pop(f, sound="pop_hard")
            self.slam("BREATH SMOKE?", SKY, UP * 4.4, 90, sound="whoosh_air")
            s = self.emo("snowflake", 1.4).move_to(DOWN * 2.4 + LEFT * 2.0)
            c = self.emo("cloud", 1.6).move_to(DOWN * 2.4 + RIGHT * 2.0)
            self.until(tr, 0.5)
            self.pop(s, c, sound="pop_long")
        self.wipe()

        with self.say("warm") as tr:
            l = self.emo("lungs", 2.4).move_to(UP * 2.4)
            self.pop(l, sound="pop_long")
            t = self.T("≈ 35 °C", 110, HOT).move_to(DOWN * 0.1)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(t, scale=1.5), run_time=0.3)
            self.until(tr, 0.55)
            dots = VGroup(*[Dot(radius=0.06, color=SKY, fill_opacity=0.35).move_to(
                DOWN * 2.6 + RIGHT * np.random.uniform(-3, 3) + UP * np.random.uniform(-0.8, 0.8)) for _ in range(40)])
            v = self.chip("invisible water vapour", SKY, BLACK, 42, DOWN * 2.6)
            self.play(FadeIn(dots), run_time=0.3)
            self.pop(v, sound=None)
        self.wipe()

        with self.say("cold") as tr:
            f = self.emo("face_exhaling", 2.0).move_to(UP * 2.6 + LEFT * 2.4)
            cf = self.emo("cold_face", 1.6).move_to(UP * 2.6 + RIGHT * 2.4)
            self.pop(f, cf, sound="pop_long")
            th = self.emo("thermometer", 1.6).move_to(DOWN * 0.3 + LEFT * 2.6)
            t = self.T("cools down fast", 48, SKY, BOLD).move_to(DOWN * 0.3 + RIGHT * 0.9)
            self.sfx("whoosh_air", -8)
            self.play(FadeIn(th), FadeIn(t, shift=RIGHT * 0.3), run_time=0.4)
            self.until(tr, 0.5)
            bw = self.T("cold air holds", 44, WHITE, BOLD).move_to(DOWN * 2.2)
            bw2 = self.T("LESS water vapour", 56, HOT).move_to(DOWN * 3.2)
            self.play(FadeIn(bw), run_time=0.3)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(bw2, scale=1.5), run_time=0.3)
        self.wipe()

        with self.say("cloud") as tr:
            f = self.emo("face_exhaling", 2.0).move_to(UP * 1.4 + LEFT * 2.6)
            self.pop(f, sound="pop_long")
            drops = VGroup(*[Dot(radius=0.07, color=WHITE, fill_opacity=0.9).move_to(UP * 1.4 + LEFT * 1.4) for _ in range(60)])
            self.add(drops)
            targets = [UP * (1.4 + np.random.normal(0, 0.45)) + RIGHT * np.random.uniform(-0.8, 3.4) for _ in range(60)]
            self.sfx("whoosh_air", -6)
            self.play(*[d.animate.move_to(p) for d, p in zip(drops, targets)], run_time=0.9, rate_func=rate_functions.ease_out_cubic)
            m = self.chip("mini cloud!", SUN, BLACK, 54, DOWN * 0.8)
            self.pop(m, sound="pop_silly_cluster", gain=-8)
            self.until(tr, 0.6)
            c = self.emo("cloud", 2.0).move_to(DOWN * 2.8 + LEFT * 1.6)
            same = self.T("same physics", 44, WHITE, BOLD).move_to(DOWN * 2.8 + RIGHT * 1.3)
            self.pop(c, same, sound="pop_long")
        self.wipe()

        with self.say("summer") as tr:
            s = self.emo("sun", 2.0).move_to(UP * 3.0 + LEFT * 2.0)
            inv = self.T("invisible", 50, SUN, BOLD).move_to(UP * 3.0 + RIGHT * 1.4)
            self.pop(s, sound="pop_long")
            self.play(FadeIn(inv), run_time=0.3)
            self.until(tr, 0.45)
            t = self.fit(self.T("below ≈ 7 °C", 100, SKY), 8.0).move_to(DOWN * 0.3)
            sn = self.emo("snowflake", 1.4).move_to(DOWN * 2.0)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(t, scale=1.5), run_time=0.3)
            self.pop(sn, sound="pop_bubble")
            self.until(tr, 0.8)
            h = self.chip("humid days: even easier", SKY, BLACK, 40, DOWN * 3.5)
            self.pop(h, sound=None)
        self.wipe()

        with self.say("end") as tr:
            f = self.emo("face_exhaling", 2.2).move_to(UP * 2.4)
            c = self.emo("cloud", 1.6).move_to(UP * 2.6 + RIGHT * 2.4)
            self.pop(f, c, sound="pop_hard")
            t = self.chip("tiny cloud machine", SKY, BLACK, 50, UP * 0.2)
            self.pop(t, sound=None)
            self.until(tr, 0.5)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)


# ================================================================ no narration: EN + AR
TXT = {
    "en": dict(q1="How many Earths", q2="fit inside the Sun?", scale="to scale", earth="Earth", sun="the Sun",
               across="Earths fit across the Sun", vol="volume grows as the cube", eq="109 × 109 × 109",
               total="Earths fit inside!", packed="packed as solid balls (with gaps):", packed2="≈ 960,000",
               med="and the Sun is only a medium-sized star", follow="Follow for more science!",
               heading="Sources", font="Inter"),
    "ar": dict(q1="كم كرة أرضية", q2="تتسع داخل الشمس؟", scale="بالمقياس الحقيقي", earth="الأرض", sun="الشمس",
               across="كرة أرضية على عرض الشمس", vol="الحجم يكبر بالتكعيب", eq="109 × 109 × 109",
               total="كرة أرضية تتسع بداخلها!", packed="لو رُصّت ككرات صلبة (مع فراغات):", packed2="≈ 960,000",
               med="والشمس مجرد نجم متوسط الحجم", follow="تابعنا لمزيد من العلم!",
               heading="المصادر", font="Tajawal"),
}
SRC = {
    "en": ["NASA Science, Sun facts: radius ≈ 696,000 km, about 109 × Earth's",
           "NASA Science, Earth facts: mean radius ≈ 6,371 km",
           "Volume ratio 109³ ≈ 1.3 million; densest packing of equal spheres fills 74 % → ≈ 960,000",
           "Emoji: Microsoft Fluent Emoji (MIT)"],
    "ar": ["ناسا: نصف قطر الشمس نحو 696,000 كم، أي قرابة 109 أضعاف نصف قطر الأرض",
           "ناسا: متوسط نصف قطر الأرض نحو 6,371 كم",
           "نسبة الحجم 109³ ≈ 1.3 مليون؛ أكثف رصّ للكرات المتساوية يملأ 74% ← نحو 960,000",
           "الرموز التعبيرية: Microsoft Fluent Emoji برخصة MIT"],
}


class SunEarths(Scene):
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

    def wipe(self, rtime=0.3):
        if self.mobjects:
            self.play(*[FadeOut(m, shift=LEFT * 0.6) for m in self.mobjects], run_time=rtime)

    def construct(self):
        L = TXT[self.LANG]
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=SUN, fill_opacity=0.035) for r in (6.5, 5.0, 3.6)]).move_to(UP * 1.0)

        # 1. question
        s = self.emo("sun", 3.4).move_to(UP * 1.4 + RIGHT * 1.2)
        e = self.emo("globe", 1.2).move_to(UP * 0.4 + LEFT * 2.4)
        q1 = self.fit(self.T(L["q1"], 84, WHITE)).move_to(UP * 5.0)
        q2 = self.fit(self.T(L["q2"], 84, SUN)).move_to(UP * 3.9)
        self.add(glow)
        self.sfx("whoosh_fast")
        self.play(FadeIn(q1, scale=1.5), run_time=0.3)
        self.play(FadeIn(q2, scale=1.5), run_time=0.3)
        self.sfx("pop_hard")
        self.play(FadeIn(s, scale=0.3, rate_func=back_out), run_time=0.4)
        self.sfx("pop_long")
        self.play(FadeIn(e, scale=0.3, rate_func=back_out), run_time=0.35)
        self.wait(1.8)
        self.play(FadeOut(Group(s, e, q1, q2)), run_time=0.3)

        # 2. to scale
        R = 3.7
        sun = Circle(R, stroke_width=0, fill_color="#FFB020", fill_opacity=1).move_to(UP * 0.2)
        sun.set_sheen(-0.4, DR)
        tag = self.chip_(L["scale"], SUN, 44, UP * 5.0)
        r_e = R / 109
        earth = Dot(radius=r_e, color=SKY).move_to(sun.get_top() + UP * 0.9)
        ring = Circle(0.22, stroke_color=SKY, stroke_width=5).move_to(earth)
        el = self.T(L["earth"], 44, SKY, BOLD).next_to(ring, RIGHT, buff=0.2)
        sl = self.T(L["sun"], 56, BLACK).move_to(sun)
        self.sfx("whoosh_air")
        self.play(FadeIn(tag), GrowFromCenter(sun), run_time=0.8)
        self.play(FadeIn(sl), run_time=0.3)
        self.wait(0.4)
        self.sfx("pop_bubble")
        self.play(FadeIn(earth), Create(ring), FadeIn(el), run_time=0.5)
        self.play(ring.animate.scale(0.6), run_time=0.4)
        self.play(ring.animate.scale(1 / 0.6), run_time=0.4)
        self.wait(1.4)

        # 3. 109 across
        row = VGroup(*[Dot(radius=r_e * 1.6, color=SKY).move_to(sun.get_left() + RIGHT * (r_e * 2 * (k + 0.5))) for k in range(109)])
        cnt = ValueTracker(0)
        num = always_redraw(lambda: self.T(f"{int(round(cnt.get_value()))}", 120, SKY).move_to(DOWN * 4.7).set_z_index(5))
        self.play(FadeOut(sl), FadeOut(el), FadeOut(ring), run_time=0.3)
        self.add(num)
        for k in range(10):
            self.sfx("tick_soft", -10, offset=k * 0.3)
        self.play(LaggedStart(*[FadeIn(d, scale=3) for d in row], lag_ratio=0.03), cnt.animate.set_value(109), run_time=3.0, rate_func=linear)
        num.clear_updaters()
        acr = self.fit(self.T(L["across"], 50, WHITE, BOLD), 8.4).next_to(num, DOWN, buff=0.25)
        self.sfx("pop_long")
        self.play(FadeIn(acr, shift=UP * 0.2), run_time=0.35)
        self.wait(2.2)
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not glow])), run_time=0.3)

        # 4. cube
        v1 = self.fit(self.T(L["vol"], 54, WHITE, BOLD)).move_to(UP * 4.2)
        cube = Cube(side_length=2.6, fill_color=SKY, fill_opacity=0.35, stroke_color=SKY, stroke_width=3).rotate(0.6, UP).rotate(0.4, RIGHT).move_to(UP * 1.4)
        eq = Text(L["eq"], font="Inter", font_size=80, color=SUN, weight=HEAVY).move_to(DOWN * 1.6)
        self.play(FadeIn(v1), run_time=0.3)
        self.sfx("whoosh_fast")
        self.play(Create(cube), run_time=0.8)
        self.sfx("pop_hard")
        self.play(FadeIn(eq, scale=1.4), run_time=0.35)
        self.wait(2.0)
        big = ValueTracker(109)
        bn = always_redraw(lambda: Text(f"{int(big.get_value()):,}", font="Inter", font_size=130, color=SUN, weight=HEAVY).move_to(DOWN * 1.6))
        self.play(FadeOut(cube), FadeOut(v1), run_time=0.3)
        self.remove(eq)
        self.add(bn)
        for k in range(8):
            self.sfx("tick_soft", -10, offset=k * 0.28)
        self.play(big.animate.set_value(1_295_029), run_time=2.4, rate_func=rate_functions.ease_out_cubic)
        bn.clear_updaters()
        approx = Text("≈ 1,300,000", font="Inter", font_size=130, color=SUN, weight=HEAVY).move_to(DOWN * 1.6)
        self.fit(approx, 8.4)
        tot = self.fit(self.T(L["total"], 60, WHITE)).move_to(DOWN * 3.2)
        ee = self.emo("exploding_head", 2.6).move_to(UP * 2.2)
        self.sfx("pop_silly_cluster", -14)
        self.play(Transform(bn, approx), FadeIn(ee, scale=0.3, rate_func=back_out), run_time=0.4)
        self.play(FadeIn(tot, scale=1.3), run_time=0.3)
        self.wait(2.6)
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not glow])), run_time=0.3)

        # 5. packing + medium star
        balls = VGroup(*[Circle(0.42, fill_color=SKY, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(
            np.array([(i + 0.5 * (j % 2)) * 0.86 - 2.6, j * 0.75 + 1.6, 0])) for j in range(4) for i in range(7)])
        p1 = self.fit(self.T(L["packed"], 46, WHITE, BOLD), 8.4).move_to(UP * 0.2 + DOWN * 0.4)
        p2 = Text(L["packed2"], font="Inter", font_size=110, color=SKY, weight=HEAVY).move_to(DOWN * 1.8)
        self.sfx("pop_long")
        self.play(LaggedStart(*[FadeIn(b, scale=0.3) for b in balls], lag_ratio=0.03), run_time=1.0)
        self.play(FadeIn(p1), run_time=0.3)
        self.sfx("pop_hard")
        self.play(FadeIn(p2, scale=1.4), run_time=0.35)
        self.wait(2.6)
        self.play(FadeOut(Group(balls, p1, p2)), run_time=0.3)

        st = self.emo("glowing_star", 2.4).move_to(UP * 2.0)
        md = self.fit(self.T(L["med"], 52, WHITE, BOLD), 8.4).move_to(DOWN * 0.2)
        fl = self.chip_(L["follow"], SUN, 42, DOWN * 2.2)
        self.sfx("pop_hard")
        self.play(FadeIn(st, scale=0.3, rate_func=back_out), run_time=0.4)
        self.play(FadeIn(md, shift=UP * 0.2), run_time=0.35)
        self.wait(1.2)
        self.sfx("pop_long")
        self.play(FadeIn(fl, scale=0.3, rate_func=back_out), run_time=0.35)
        self.wait(1.6)
        play_outro(self, SRC[self.LANG], portrait=True, hold=6.0, heading=L["heading"], font=L["font"], rtl=self.LANG == "ar")

    def chip_(self, text, color, size, pos):
        t = self.T(text, size, BLACK)
        box = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.45, corner_radius=0.25, fill_color=color, fill_opacity=1, stroke_width=0)
        return VGroup(box, t.move_to(box)).move_to(pos)


class SunEarthsAR(SunEarths):
    LANG = "ar"

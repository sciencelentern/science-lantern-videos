"""Youth-style Shorts, batch 9. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth09.py ShortHotChocolate

ShortHotChocolate  the "hot chocolate effect": tap a cup after stirring in powder, the tone starts low and rises.
  Facts: Crawford, "The hot chocolate effect", Am. J. Phys. 50, 398-404 (1982): gas bubbles lower the speed
  of sound in the liquid, so the resonant tone drops (about one octave in a mug, nearly three in a tall
  cylinder) and climbs back as the bubbles rise out. Seen also with instant coffee, salt in water, beer (Bragg).
ShortShivering     why we shiver: the hypothalamus triggers fast, involuntary muscle contractions that make heat.
  Facts: peak shivering heat production about 4-5 times resting metabolic rate (Eyolfson et al., Eur. J. Appl.
  Physiol. 84, 100 (2001); National Academies, "Nutritional Needs in Cold and High-Altitude Environments",
  ch. 9 (1996)); Haman & Blondin, Temperature 4, 217 (2017).
"""
from youth_kit import *


class ShortHotChocolate(YouthShort):
    ACCENT = HOT
    N = {
        "hook": "Try this tonight. Stir hot chocolate powder into hot milk, then tap the bottom of the cup with a spoon. "
                "Listen. The tone starts low… and keeps rising.",
        "why": "When you stir in the powder, tons of tiny air bubbles get trapped in the liquid.",
        "sound": "Bubbles make the liquid squishy, so sound travels through it much more slowly. "
                 "Slower sound means a lower tone.",
        "rise": "Then the bubbles float up and pop at the surface. Fewer bubbles, faster sound, higher tone. "
                "In a mug it can drop about one octave. In a tall glass, almost three!",
        "name": "A physicist named Frank Crawford studied it in 1982 and called it the hot chocolate effect. "
                "It works with instant coffee too.",
        "end": "So your cup is literally telling you how many bubbles are inside. Follow for more kitchen science!",
    }
    CAPS = {}
    SOURCES = [
        "F. S. Crawford, \"The hot chocolate effect\", Am. J. Phys. 50, 398–404 (1982)",
        "Crawford's preprint (OSTI 1090455): about one octave in a mug, nearly three in a tall cylinder",
        "Wikipedia, \"Hot chocolate effect\": overview and history",
    ]

    def cup(self, h=2.4):
        return self.emo("hot_beverage", h)

    def bubbles(self, center, w=2.2, hgt=1.4, n=40, seed=3):
        rng = np.random.default_rng(seed)
        return VGroup(*[Circle(radius=rng.uniform(0.04, 0.1), stroke_color=WHITE, stroke_width=2, fill_opacity=0)
                        .move_to(center + RIGHT * rng.uniform(-w / 2, w / 2) + UP * rng.uniform(-hgt / 2, hgt / 2))
                        for _ in range(n)])

    def wave(self, freq, color, y):
        return FunctionGraph(lambda x: 0.35 * np.sin(freq * x), x_range=[-3.6, 3.6], color=color,
                             stroke_width=6).move_to(UP * y)

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            c = self.cup(2.6).move_to(UP * 1.0)
            self.pop(c, sound="pop_long")
            self.slam("TAP THE CUP", HOT, UP * 4.4, 92, sound="whoosh_air")
            self.until(tr, 0.45)
            s = self.emo("spoon", 1.4).move_to(UP * 1.0 + RIGHT * 2.4).rotate(0.5)
            self.play(FadeIn(s, shift=LEFT * 0.4), run_time=0.3)
            for _ in range(3):
                self.sfx("tick_soft", -4)
                self.play(s.animate.shift(LEFT * 0.25), run_time=0.12)
                self.play(s.animate.shift(RIGHT * 0.25), run_time=0.12)
            self.until(tr, 0.75)
            ar = Arrow(DOWN * 3.4 + LEFT * 2.0, DOWN * 1.6 + RIGHT * 1.7, buff=0, stroke_width=10, color=SUN)
            lo = self.T("low", 46, SKY, BOLD).next_to(ar.get_start(), LEFT, buff=0.15)
            hi = self.T("HIGH", 52, SUN, BOLD).next_to(ar.get_end(), RIGHT, buff=0.15)
            self.sfx("whoosh_fast", -8)
            self.play(GrowArrow(ar), FadeIn(lo), run_time=0.6)
            self.play(FadeIn(hi, scale=1.4), run_time=0.3)
        self.wipe()

        with self.say("why") as tr:
            glass = RoundedRectangle(width=3.0, height=3.6, corner_radius=0.25, stroke_color=WHITE, stroke_width=5,
                                     fill_color="#6B3E26", fill_opacity=0.9).move_to(DOWN * 0.2)
            self.play(FadeIn(glass), run_time=0.4)
            b = self.bubbles(glass.get_center(), 2.5, 3.0, 70)
            self.sfx("liquid_bubble", -6)
            self.play(LaggedStart(*[FadeIn(x, scale=0.3) for x in b], lag_ratio=0.02), run_time=1.2)
            t = self.chip("tiny air bubbles", SKY, BLACK, 50, UP * 3.6)
            self.pop(t, sound="pop_bubble")
            self.bub_glass = VGroup(glass, b)
        self.wipe()

        with self.say("sound") as tr:
            t = self.fit(self.T("bubbles = squishy liquid", 52, WHITE), 7.4).move_to(UP * 4.2)
            self.play(FadeIn(t), run_time=0.3)
            sp = self.chip("sound: SLOWER", SKY, BLACK, 52, UP * 2.6)
            self.pop(sp, sound="pop_bubble")
            self.until(tr, 0.55)
            w = self.wave(2.0, SKY, 0.4)
            self.play(Create(w), run_time=0.8)
            lo = self.chip("lower tone", SKY, BLACK, 56, DOWN * 1.6)
            self.pop(lo, sound="pop_hard")
        self.wipe()

        with self.say("rise") as tr:
            glass = RoundedRectangle(width=3.0, height=3.6, corner_radius=0.25, stroke_color=WHITE, stroke_width=5,
                                     fill_color="#6B3E26", fill_opacity=0.9).move_to(UP * 1.6)
            b = self.bubbles(glass.get_center(), 2.5, 3.0, 60, seed=5)
            self.add(glass, b)
            self.sfx("liquid_bubble", -8)
            self.play(LaggedStart(*[x.animate.move_to([x.get_x(), glass.get_top()[1] - 0.12, 0]).set_opacity(0)
                                    for x in b], lag_ratio=0.02), run_time=1.6)
            w1 = self.wave(2.0, SKY, -1.4)
            self.play(Create(w1), run_time=0.4)
            self.play(Transform(w1, self.wave(6.0, SUN, -1.4)), run_time=0.8)
            self.until(tr, 0.6)
            m = self.chip("mug: ~1 octave", HOT, BLACK, 46, DOWN * 3.0)
            self.pop(m, sound="pop_bubble")
            self.until(tr, 0.85)
            g = self.chip("tall glass: ~3 octaves!", SUN, BLACK, 46, DOWN * 4.2)
            self.pop(g, sound="pop_hard")
        self.wipe()

        with self.say("name") as tr:
            n = self.emo("nerd_face", 2.0).move_to(UP * 2.4)
            self.pop(n, sound="pop_long")
            t = self.chip("Frank Crawford, 1982", WHITE, BLACK, 48, UP * 0.4)
            self.pop(t, sound=None)
            self.until(tr, 0.3)
            e = self.fit(self.T("“the hot chocolate effect”", 50, HOT, BOLD), 7.4).move_to(DOWN * 1.0)
            self.play(FadeIn(e, scale=1.3), run_time=0.4)
            self.until(tr, 0.75)
            c = self.chip("+ instant coffee ✓", LIME, BLACK, 46, DOWN * 2.6)
            self.pop(c, sound="pop_bubble")
        self.wipe()

        with self.say("end") as tr:
            c = self.cup(2.2).move_to(UP * 2.4)
            self.pop(c, sound="pop_long")
            t = self.chip("your cup counts bubbles", SUN, BLACK, 50, UP * 0.2)
            self.pop(t, sound="pop_hard")
            self.until(tr, 0.6)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)


class ShortShivering(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "You step into the cold, and your body starts shaking all by itself. You didn't decide that. So who did?",
        "boss": "Your brain did. A small region called the hypothalamus works like a thermostat. "
                "When it senses your body cooling down, it hits the emergency button.",
        "shake": "That button is shivering: your muscles tighten and relax many times every second, without you choosing it.",
        "heat": "Muscles that work make heat. At full power, shivering can make about four to five times more heat "
                "than your body makes at rest.",
        "first": "Before that, your body tries cheaper tricks: it narrows the blood vessels in your skin to keep heat inside, "
                 "and you get goosebumps.",
        "end": "So shivering isn't weakness. It's your body's built-in heater switching on. Follow for more body science!",
    }
    CAPS = {}
    SOURCES = [
        "Eyolfson et al., \"Measurement and prediction of peak shivering intensity in humans\", Eur. J. Appl. Physiol. 84, 100–106 (2001): about 5× resting metabolic rate",
        "National Academies, Nutritional Needs in Cold and in High-Altitude Environments, ch. 9 (1996): 4- to 5-fold increase",
        "Haman & Blondin, \"Shivering thermogenesis in humans\", Temperature 4, 217–226 (2017)",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            f = self.emo("cold_face", 2.8).move_to(UP * 0.8)
            self.pop(f, sound="pop_hard")
            self.slam("WHY DO WE SHIVER?", SKY, UP * 4.4, 82, sound="whoosh_air")
            self.play(Wiggle(f, scale_value=1.05, rotation_angle=0.05 * TAU, n_wiggles=8), run_time=1.0)
            self.until(tr, 0.7)
            q = self.emo("thinking_face", 1.5).move_to(DOWN * 2.6)
            self.pop(q, sound="pop_bubble")
        self.wipe()

        with self.say("boss") as tr:
            b = self.emo("brain", 2.4).move_to(UP * 2.4)
            self.pop(b, sound="pop_long")
            h = self.chip("hypothalamus", SUN, BLACK, 52, UP * 0.4)
            self.pop(h, sound=None)
            self.until(tr, 0.35)
            th = self.emo("thermometer", 1.6).move_to(DOWN * 1.6 + LEFT * 1.6)
            self.pop(th, sound="pop_bubble")
            t = self.T("= thermostat", 52, WHITE).next_to(th, RIGHT, buff=0.3)
            self.play(FadeIn(t), run_time=0.3)
            self.until(tr, 0.75)
            a = self.emo("warning", 1.4).move_to(DOWN * 3.6)
            self.pop(a, sound="pop_hard")
        self.wipe()

        with self.say("shake") as tr:
            m = self.emo("flexed_biceps", 2.6).move_to(UP * 1.4)
            self.pop(m, sound="pop_long")
            self.play(Wiggle(m, scale_value=1.08, rotation_angle=0.04 * TAU, n_wiggles=12), run_time=1.4)
            t = self.chip("tighten · relax · repeat", SKY, BLACK, 46, DOWN * 1.2)
            self.pop(t, sound="pop_bubble")
            self.until(tr, 0.7)
            n = self.chip("automatic!", LIME, BLACK, 52, DOWN * 2.6)
            self.pop(n, sound="pop_hard")
        self.wipe()

        with self.say("heat") as tr:
            f = self.emo("fire", 1.6).move_to(UP * 3.9)
            self.pop(f, sound="pop_long")
            base = 0.9
            bars = VGroup(
                Rectangle(width=1.6, height=base, fill_color=SKY, fill_opacity=1, stroke_width=0),
                Rectangle(width=1.6, height=base * 4.5, fill_color=HOT, fill_opacity=1, stroke_width=0),
            ).arrange(RIGHT, buff=1.4, aligned_edge=DOWN).move_to(DOWN * 0.3)
            l1 = self.T("rest", 42, SKY).next_to(bars[0], DOWN, buff=0.2)
            l2 = self.T("shivering", 42, HOT).next_to(bars[1], DOWN, buff=0.2)
            self.play(GrowFromEdge(bars[0], DOWN), FadeIn(l1), run_time=0.5)
            self.until(tr, 0.5)
            self.sfx("whoosh_fast", -8)
            self.play(GrowFromEdge(bars[1], DOWN), FadeIn(l2), run_time=0.9)
            x = self.chip("4–5×", SUN, BLACK, 64, bars[1].get_top() + UP * 0.6 + RIGHT * 0.0)
            self.pop(x, sound="pop_hard")
        self.wipe()

        with self.say("first") as tr:
            t = self.T("cheaper tricks first:", 54, WHITE).move_to(UP * 4.2)
            self.play(FadeIn(t), run_time=0.3)
            d = self.chip("skin vessels narrow", HOT, BLACK, 46, UP * 2.4)
            self.pop(d, sound="pop_bubble")
            hd = self.emo("hand_with_fingers_splayed", 1.8).move_to(UP * 0.4)
            self.pop(hd, sound=None)
            self.until(tr, 0.7)
            g = self.chip("goosebumps", SKY, BLACK, 52, DOWN * 1.8)
            self.pop(g, sound="pop_hard")
        self.wipe()

        with self.say("end") as tr:
            t1 = self.fit(self.T("shivering ≠ weakness", 56, WHITE), 7.4).move_to(UP * 2.8)
            self.play(FadeIn(t1), run_time=0.3)
            self.until(tr, 0.35)
            t2 = self.chip("= your built-in heater", HOT, BLACK, 52, UP * 1.0)
            self.pop(t2, sound="pop_hard")
            self.until(tr, 0.65)
            self.pop(self.follow(DOWN * 2.0), sound="pop_long")
        self.outro(hold=1.8)

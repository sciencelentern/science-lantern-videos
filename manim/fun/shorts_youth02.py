"""Youth-style Shorts, batch 2 (EN).

    cd manim/fun
    ../tools/fetch_assets.sh            # once per machine
    manim --config_file ../scenes/manim.cfg shorts_youth02.py ShortOnion   (ShortPopcorn, ShortBrainFreeze,
                                                                          ShortKnuckles, ShortVoice)
"""
from youth_kit import *

PURPLE_ = "#B388FF"
ORANGE_ = "#FF9F43"


def dots_in(box, n, color, seed=0, r=0.09):
    rng = np.random.default_rng(seed)
    w, h = box.width * 0.4, box.height * 0.4
    return VGroup(*[Dot(box.get_center() + RIGHT * rng.uniform(-w, w) + UP * rng.uniform(-h, h), radius=r, color=color)
                    for _ in range(n)])


class ShortOnion(YouthShort):
    ACCENT = PURPLE_
    N = {
        "hook": "Cutting an onion makes you cry. And that's no accident: it's a trap!",
        "cells": "Inside an onion, two chemicals are kept in separate rooms. Cutting smashes the walls, and they mix.",
        "gas": "An enzyme turns them into an irritating gas called syn-propanethial-S-oxide. Yes, really.",
        "eyes": "The gas floats up into your eyes and pokes the nerves there, so your eyes flood with tears to wash it away.",
        "tip": "Pro tip: chill the onion first, and use a sharp knife. Less gas, fewer tears!",
    }
    CAPS = {"gas": "An enzyme turns them into an irritating gas called syn-propanethial-S-oxide. Yes, really."}
    SOURCES = ["Imai et al., \"An onion enzyme that makes the eyes water\", Nature 419, 685 (2002)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            onion = self.emo("onion", 3.2).move_to(UP * 0.8)
            self.pop(onion, sound="pop_hard")
            knife = self.emo("kitchen_knife", 2.2).move_to(UP * 3.6 + RIGHT * 2.6).rotate(-0.4)
            self.add(knife)
            self.play(knife.animate.move_to(UP * 1.2 + RIGHT * 0.4), run_time=0.45, rate_func=rate_functions.ease_in_quad)
            cry = self.emo("loudly_crying_face", 1.8).move_to(DOWN * 2.6 + LEFT * 2.2)
            self.pop(cry, sound=None)
            self.shake(cry)
            self.until(tr, 0.6)
            self.slam("IT'S A TRAP!", PURPLE_, UP * 4.9, 104, sound="drum_joke_accent")
        self.wipe()

        with self.say("cells") as tr:
            a = Rectangle(width=3.2, height=3.0, stroke_color=PURPLE_, stroke_width=6).move_to(LEFT * 1.6 + UP * 0.6)
            b = Rectangle(width=3.2, height=3.0, stroke_color=LIME, stroke_width=6).move_to(RIGHT * 1.6 + UP * 0.6)
            wall = Line(a.get_corner(UR), a.get_corner(DR), stroke_color=WHITE, stroke_width=10)
            da, db = dots_in(a, 14, PURPLE_, 1), dots_in(b, 14, LIME, 2)
            self.play(Create(a), Create(b), run_time=0.5)
            self.add(wall)
            self.play(FadeIn(da), FadeIn(db), run_time=0.3)
            rooms = self.T("separate rooms", 52, WHITE).move_to(UP * 4.3)
            self.play(FadeIn(rooms, shift=UP * 0.2), run_time=0.3)
            self.until(tr, 0.5)
            knife = self.emo("kitchen_knife", 1.8).move_to(UP * 4.0).rotate(-PI / 2)
            self.add(knife)
            self.sfx("splat", -6)
            self.play(knife.animate.move_to(DOWN * 1.6), FadeOut(wall), run_time=0.4)
            self.remove(knife)
            rng = np.random.default_rng(5)
            box = VGroup(a, b)
            self.play(*[d.animate.move_to(box.get_center() + RIGHT * rng.uniform(-2.8, 2.8) + UP * rng.uniform(-1.2, 1.2))
                        for d in [*da, *db]], run_time=0.9)
            mix = self.chip("THEY MIX", PURPLE_, BLACK, 50, DOWN * 2.9)
            self.pop(mix, sound="pop_long")
        self.wipe()

        with self.say("gas") as tr:
            name = self.fit(self.chip("syn-propanethial-S-oxide", LIME, BLACK, 40), 8.4).move_to(UP * 4.2)
            gas_lab = self.T("an irritating gas", 46, LIME).next_to(name, DOWN, buff=0.35)
            rng = np.random.default_rng(8)
            gas = VGroup(*[Circle(rng.uniform(0.15, 0.35), stroke_width=0, fill_color=LIME, fill_opacity=0.35).move_to(
                DOWN * 2.2 + RIGHT * rng.uniform(-2.5, 2.5) + UP * rng.uniform(-0.6, 0.6)) for _ in range(18)])
            onion = self.emo("onion", 2.0).move_to(DOWN * 3.6)
            self.pop(onion, sound=None)
            self.sfx("liquid_bubble", -8)
            self.play(FadeIn(gas, lag_ratio=0.05), run_time=0.8)
            self.play(*[g.animate.shift(UP * rng.uniform(1.5, 3.2)) for g in gas], run_time=1.4)
            self.pop(name, sound="pop_long")
            self.play(FadeIn(gas_lab), run_time=0.25)
            self.until(tr, 0.82)
            eye = self.emo("face_with_rolling_eyes", 1.6).move_to(RIGHT * 2.7 + DOWN * 3.3)
            self.pop(eye, sound="drum_joke_accent", gain=-9)
        self.wipe()

        with self.say("eyes") as tr:
            eyes = self.emo("eyes", 2.4).move_to(UP * 3.4)
            self.pop(eyes, sound="pop_long")
            rng = np.random.default_rng(3)
            gas = VGroup(*[Circle(rng.uniform(0.15, 0.3), stroke_width=0, fill_color=LIME, fill_opacity=0.4).move_to(
                DOWN * 3.2 + RIGHT * rng.uniform(-2.2, 2.2)) for _ in range(14)])
            self.add(gas)
            self.play(*[g.animate.move_to(eyes.get_center() + RIGHT * rng.uniform(-1.2, 1.2) + DOWN * 0.4) for g in gas],
                      run_time=1.4)
            nerves = self.chip("pokes the nerves", HOT, WHITE, 42, UP * 0.9)
            self.pop(nerves, sound="pop_hard")
            self.shake(eyes)
            self.play(FadeOut(gas), run_time=0.3)
            self.until(tr, 0.62)
            tears = VGroup(*[Circle(0.13, stroke_width=0, fill_color=SKY, fill_opacity=0.9).move_to(
                eyes.get_center() + RIGHT * x + DOWN * 0.7) for x in (-0.55, 0.55, -0.6, 0.6, -0.5, 0.5)])
            self.sfx("water_splash", -10)
            self.play(LaggedStart(*[t.animate.shift(DOWN * rng.uniform(2.5, 4.0)) for t in tears], lag_ratio=0.12),
                      run_time=1.0)
            cry = self.emo("loudly_crying_face", 1.6).move_to(DOWN * 3.3 + RIGHT * 2.4)
            self.pop(cry, sound=None)
        self.wipe()

        with self.say("tip") as tr:
            r1 = self.row(self.emo("cold_face", 1.5), self.T("chill it", 64, SKY))
            r2 = self.row(self.emo("kitchen_knife", 1.5), self.T("sharp knife", 64, WHITE))
            Group(r1, r2).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to(UP * 2.6)
            self.pop(r1, sound="pop_long")
            self.pop(r2, sound="pop_long")
            self.until(tr, 0.6)
            ok = self.chip("fewer tears", LIME, BLACK, 52, DOWN * 0.6)
            self.pop(ok, sound="ding_correct")
            self.pop(self.follow(DOWN * 3.4), sound=None)
        self.outro(hold=1.8)


class ShortPopcorn(YouthShort):
    ACCENT = SUN
    N = {
        "hook": "Every popcorn kernel is a tiny pressure bomb.",
        "inside": "Inside its hard shell, there's soft starch and a little drop of water.",
        "steam": "Heat it, and the water turns into steam. But the shell won't let it out, "
                 "so the pressure climbs to about nine times normal air pressure.",
        "pop": "At around 180 degrees, the shell bursts, and the starch puffs into a fluffy foam that sets instantly.",
        "sound": "And that pop sound? It's the steam escaping, not the shell cracking.",
    }
    CAPS = {"pop": "At around 180 °C, the shell bursts, and the starch puffs into a fluffy foam that sets instantly."}
    SOURCES = ["Hoseney, Zeleznak & Abdelrahman, \"Mechanism of popcorn popping\", J. Cereal Sci. 1, 43 (1983)",
               "Virot & Ponomarenko, \"Popcorn: critical temperature, jump and sound\", J. R. Soc. Interface 12, 20141247 (2015)"]

    def kernel(self):
        hull = Ellipse(width=3.6, height=4.6, fill_color="#E8A33D", fill_opacity=1, stroke_color="#8A5A12", stroke_width=10)
        starch = Ellipse(width=2.8, height=3.6, fill_color="#FFF3D6", fill_opacity=1, stroke_width=0).move_to(hull)
        water = Circle(0.42, fill_color=SKY, fill_opacity=1, stroke_width=0).move_to(hull.get_center() + DOWN * 0.6)
        return VGroup(hull, starch, water).move_to(UP * 0.6)

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            corn = self.emo("ear_of_corn", 2.6).move_to(UP * 0.8 + LEFT * 1.6)
            self.pop(corn, sound="pop_hard")
            pc = self.emo("popcorn", 2.6).move_to(UP * 0.8 + RIGHT * 1.6)
            self.pop(pc, sound="pop_silly_cluster")
            self.slam("PRESSURE BOMB", SUN, UP * 4.6, 96)
            bomb = self.emo("bomb", 1.6).move_to(DOWN * 2.6)
            self.pop(bomb, sound=None)
            self.shake(bomb)
        self.wipe()

        with self.say("inside") as tr:
            k = self.kernel()
            self.play(GrowFromCenter(k[0]), run_time=0.4)
            self.play(FadeIn(k[1]), run_time=0.3)
            l1 = self.T("hard shell", 44, SUN).move_to(UP * 3.9 + LEFT * 1.6)
            self.play(FadeIn(l1), run_time=0.2)
            self.until(tr, 0.45)
            l2 = self.T("starch", 44, "#FFF3D6").move_to(DOWN * 2.9 + LEFT * 2.0)
            self.play(FadeIn(l2), run_time=0.2)
            self.until(tr, 0.7)
            self.pop(k[2], sound="liquid_bubble")
            l3 = self.T("water", 44, SKY).move_to(DOWN * 2.9 + RIGHT * 2.0)
            self.play(FadeIn(l3), run_time=0.2)
        self.play(FadeOut(VGroup(l1, l2, l3)), run_time=0.25)

        with self.say("steam") as tr:
            fire = Group(*[self.emo("fire", 1.2).move_to(DOWN * 3.3 + RIGHT * x) for x in (-1.3, 0, 1.3)])
            self.pop(*fire, sound="fire_whoosh")
            rng = np.random.default_rng(4)
            steam = VGroup(*[Circle(0.12, fill_color=WHITE, fill_opacity=0.9, stroke_width=0).move_to(k[2].get_center())
                             for _ in range(22)])
            self.add(steam)
            water = k[2]
            k.remove(water)
            self.play(FadeOut(water), *[s.animate.move_to(k.get_center() + RIGHT * rng.uniform(-1.1, 1.1) + UP * rng.uniform(-1.4, 1.4))
                                       for s in steam], run_time=0.9)
            sl = self.T("steam!", 48, WHITE).move_to(UP * 4.0 + LEFT * 2.0)
            self.play(FadeIn(sl), run_time=0.2)
            self.until(tr, 0.42)
            # pressure gauge
            g = VGroup(Arc(radius=1.1, start_angle=PI, angle=-PI, stroke_color=GREY_B, stroke_width=10),
                       Text("0", font="Inter", font_size=26, color=GREY_B).move_to(LEFT * 1.1 + DOWN * 0.3),
                       Text("×9", font="Inter", weight=HEAVY, font_size=30, color=HOT).move_to(RIGHT * 1.15 + DOWN * 0.3))
            g.move_to(UP * 4.2 + RIGHT * 2.2)
            needle = Line(ORIGIN, LEFT * 0.95, stroke_color=HOT, stroke_width=8).shift(g[0].get_arc_center())
            self.play(FadeIn(g), FadeIn(needle), run_time=0.3)
            self.sfx("drum_roll", -14)
            self.play(Rotate(needle, -PI * 0.97, about_point=g[0].get_arc_center()),
                      *[s.animate.shift(RIGHT * rng.uniform(-0.12, 0.12)) for s in steam], run_time=1.6)
            p9 = self.chip("9× air pressure", HOT, WHITE, 44, DOWN * 2.2)
            self.pop(p9, sound=None)
            self.shake(VGroup(k, steam), 0.08, 10, 0.6)

        with self.say("pop") as tr:
            t = self.chip("180 °C", HOT, WHITE, 56, UP * 5.3 + RIGHT * 1.2)
            self.pop(t, sound="pop_hard")
            self.until(tr, 0.28)
            self.play(FadeOut(Group(sl, g, needle, p9, *fire)), run_time=0.2)
            left_h = k[0].copy()
            self.sfx("pop_hard", -2)
            self.sfx("boing", -8)
            foam = VGroup(*[Circle(r, fill_color="#FFF8E7", fill_opacity=1, stroke_color="#E8D9B0", stroke_width=3).move_to(
                k.get_center() + RIGHT * x + UP * y) for r, x, y in
                [(1.4, 0, 0), (1.1, -1.3, 0.8), (1.1, 1.3, 0.9), (1.0, -1.0, -1.2), (1.0, 1.2, -1.1), (0.9, 0, 1.6), (0.9, 0, -1.7)]])
            self.play(FadeOut(steam), FadeOut(k[1]), k[0].animate.scale(0.35).shift(DOWN * 2.6 + LEFT * 2.6).rotate(1.2),
                      GrowFromCenter(foam), run_time=0.45, rate_func=back_out)
            self.remove(left_h)
            fl = self.T("fluffy starch foam", 46, WHITE).move_to(DOWN * 3.8)
            self.play(FadeIn(fl), run_time=0.25)
            pcs = Group(*[self.emo("popcorn", 1.1).move_to(p) for p in (LEFT * 3.2 + UP * 3.2, RIGHT * 3.3 + UP * 2.6,
                                                                       RIGHT * 3.2 + DOWN * 1.8)])
            self.pop(*pcs, sound="pop_silly_cluster")
        self.wipe()

        with self.say("sound") as tr:
            sp = self.emo("speaker_high_volume", 2.0).move_to(UP * 4.2)
            self.pop(sp, sound="pop_long")
            r1 = self.row(self.T("shell cracking", 54, GREY_B), self.emo("cross_mark", 1.2))
            r2 = self.row(self.T("steam escaping", 54, WHITE), self.emo("check_mark_button", 1.2))
            Group(r1, r2).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(UP * 0.8)
            self.until(tr, 0.45)
            self.pop(r2, sound="ding_correct")
            self.pop(r1, sound=None)
            dash = self.emo("dashing_away", 1.6).move_to(DOWN * 2.0 + LEFT * 1.6)
            self.pop(dash, sound="whoosh_air")
            self.pop(self.follow(DOWN * 3.9), sound=None)
        self.outro(hold=1.8)


class ShortBrainFreeze(YouthShort):
    ACCENT = SKY
    N = {
        "hook": "Eat ice cream too fast and BAM: brain freeze! But your brain isn't actually freezing.",
        "cold": "The cold hits the roof of your mouth, and the blood vessels there quickly squeeze, then open wide again.",
        "nerve": "A big nerve there also carries pain from your forehead. So your brain gets confused and blames your head.",
        "fix": "The fix? Eat slower, or press your tongue on the roof of your mouth to warm it up.",
    }
    CAPS = {}
    SOURCES = ["Kaczorowski & Kaczorowski, \"Ice cream evoked headaches (ICE-H) study\", BMJ 325, 1445 (2002)",
               "Serrador et al., cerebral blood flow during brain freeze, FASEB J. 26 (2012), Experimental Biology abstract"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            ice = self.emo("soft_ice_cream", 3.0).move_to(UP * 0.8 + LEFT * 1.4)
            self.pop(ice, sound="pop_hard")
            cold = self.emo("cold_face", 2.2).move_to(UP * 0.8 + RIGHT * 1.9)
            self.pop(cold, sound="bass_hit", gain=-6)
            self.slam("BRAIN FREEZE!", SKY, UP * 4.7, 100, sound=None)
            self.shake(cold)
            self.until(tr, 0.62)
            br = self.emo("brain", 1.6).move_to(DOWN * 2.7 + LEFT * 1.6)
            nf = self.chip("not frozen", WHITE, BLACK, 42).next_to(br, RIGHT, buff=0.3)
            self.pop(br, nf, sound="drum_joke_accent", gain=-8)
        self.wipe()

        with self.say("cold") as tr:
            snow = self.emo("snowflake", 1.5).move_to(UP * 4.4 + LEFT * 2.6)
            ml = self.T("roof of your mouth", 42, SKY).next_to(snow, RIGHT, buff=0.3)
            self.pop(snow, sound="sparkle_magic", gain=-10)
            self.play(FadeIn(ml), run_time=0.2)
            top = Line(LEFT * 3.6, RIGHT * 3.6, stroke_color=HOT, stroke_width=8).shift(UP * 1.6)
            bot = Line(LEFT * 3.6, RIGHT * 3.6, stroke_color=HOT, stroke_width=8).shift(DOWN * 0.2)
            vl = self.T("blood vessel", 38, HOT).move_to(DOWN * 1.0)
            rng = np.random.default_rng(1)
            cells = VGroup(*[Circle(0.13, fill_color="#E53935", fill_opacity=1, stroke_width=0).move_to(
                RIGHT * x + UP * (0.7 + rng.uniform(-0.5, 0.5))) for x in np.linspace(-3.2, 3.2, 14)])
            self.play(Create(top), Create(bot), FadeIn(cells), FadeIn(vl), run_time=0.5)
            self.until(tr, 0.42)
            sq = self.chip("SQUEEZE", SKY, BLACK, 44, DOWN * 2.3 + LEFT * 1.6)
            self.sfx("squeaky_toy", -10)
            self.play(top.animate.shift(DOWN * 0.6), bot.animate.shift(UP * 0.6),
                      cells.animate.stretch(0.3, 1), FadeIn(sq), run_time=0.5)
            self.until(tr, 0.72)
            wd = self.chip("OPEN WIDE", HOT, WHITE, 44, DOWN * 3.5 + RIGHT * 1.2)
            self.sfx("boing", -10)
            self.play(top.animate.shift(UP * 1.1), bot.animate.shift(DOWN * 1.1),
                      cells.animate.stretch(3.0, 1), FadeIn(wd), run_time=0.5, rate_func=back_out)
        self.wipe()

        with self.say("nerve") as tr:
            head = Circle(2.7, stroke_color=GREY_B, stroke_width=6).move_to(UP * 1.2)
            mouth = Dot(head.get_center() + DOWN * 1.6 + RIGHT * 0.6, radius=0.18, color=SKY)
            fore = Dot(head.get_center() + UP * 1.7 + RIGHT * 0.9, radius=0.18, color=HOT)
            nerve = CubicBezier(mouth.get_center(), mouth.get_center() + LEFT * 1.8 + UP * 0.6,
                                fore.get_center() + LEFT * 1.8 + DOWN * 0.4, fore.get_center(),
                                stroke_color=SUN, stroke_width=8)
            self.play(Create(head), FadeIn(mouth), FadeIn(fore), run_time=0.4)
            lm = self.T("mouth", 36, SKY).next_to(mouth, RIGHT, buff=0.2)
            lf = self.T("forehead", 36, HOT).next_to(fore, RIGHT, buff=0.2)
            self.play(Create(nerve), FadeIn(lm), FadeIn(lf), run_time=0.7)
            nl = self.T("one big nerve", 46, SUN).move_to(UP * 4.8)
            self.play(FadeIn(nl), run_time=0.2)
            self.until(tr, 0.5)
            sig = Dot(radius=0.2, color=WHITE).move_to(mouth)
            self.sfx("whoosh_air", -10)
            self.play(MoveAlongPath(sig, nerve), run_time=0.8)
            self.play(Flash(fore, color=HOT, flash_radius=0.6), run_time=0.3)
            conf = self.emo("woozy_face", 1.5)
            ow = self.chip("\"my HEAD hurts!\"", HOT, WHITE, 40)
            Group(conf, ow).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.9)
            self.pop(conf, ow, sound="laugh_cartoon", gain=-10)
        self.wipe()

        with self.say("fix") as tr:
            r1 = self.row(self.emo("stopwatch", 1.5), self.T("eat slower", 64, WHITE))
            r2 = self.row(self.emo("tongue", 1.5), self.T("warm it up", 64, SKY))
            Group(r1, r2).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to(UP * 2.6)
            self.pop(r1, sound="pop_long")
            self.until(tr, 0.4)
            self.pop(r2, sound="pop_long")
            ok = self.emo("check_mark_button", 1.6).move_to(DOWN * 0.6)
            self.pop(ok, sound="ding_correct")
            self.pop(self.follow(DOWN * 3.4), sound=None)
        self.outro(hold=1.8)


class ShortKnuckles(YouthShort):
    ACCENT = ORANGE_
    N = {
        "hook": "That crack when you pop your knuckles? It's a bubble being born.",
        "fluid": "Your finger joints sit in a slippery fluid. Pull the joint apart, and the pressure drops so fast "
                 "that a gas bubble suddenly forms. Crack!",
        "mri": "Scientists actually filmed it happening, inside an MRI scanner.",
        "wait": "That's why you can't crack the same knuckle again for about twenty minutes.",
        "myth": "And arthritis? One doctor cracked the knuckles of only one hand for sixty years. "
                "The result: no arthritis in either hand.",
    }
    CAPS = {"wait": "That's why you can't crack the same knuckle again for about 20 minutes."}
    SOURCES = ["Kawchuk et al., \"Real-time visualization of joint cavitation\", PLoS ONE 10, e0119470 (2015)",
               "Unsworth, Dowson & Wright, Ann. Rheum. Dis. 30, 348 (1971)",
               "Unger, \"Does knuckle cracking lead to arthritis of the fingers?\", Arthritis Rheum. 41, 949 (1998)"]

    def joint(self):
        b1 = RoundedRectangle(width=1.4, height=3.0, corner_radius=0.6, fill_color="#F5F0E6", fill_opacity=1, stroke_width=0)
        b2 = b1.copy()
        b1.move_to(UP * 2.6)
        b2.move_to(DOWN * 1.0)
        cap = Ellipse(width=3.0, height=2.0, fill_color=SKY, fill_opacity=0.35, stroke_color=SKY, stroke_width=5).move_to(UP * 0.8)
        return VGroup(cap, b1, b2)

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            fist = self.emo("raised_fist", 3.0).move_to(UP * 0.8)
            self.pop(fist, sound="pop_hard")
            self.slam("CRACK!", ORANGE_, UP * 4.6, 120)
            self.shake(fist)
            self.until(tr, 0.55)
            bub = Circle(0.9, stroke_color=SKY, stroke_width=8, fill_color=SKY, fill_opacity=0.15).move_to(DOWN * 2.6 + LEFT * 1.6)
            bl = self.chip("a BUBBLE?!", SKY, BLACK, 46).next_to(bub, RIGHT, buff=0.3)
            self.sfx("pop_bubble", -6)
            self.play(GrowFromCenter(bub), FadeIn(bl), run_time=0.4, rate_func=back_out)
        self.wipe()

        with self.say("fluid") as tr:
            j = self.joint()
            self.play(FadeIn(j[1:], shift=UP * 0.2), FadeIn(j[0]), run_time=0.5)
            fl = self.T("slippery fluid", 44, SKY).move_to(UP * 0.8 + RIGHT * 0.0)
            fl.next_to(j[0], RIGHT, buff=0.1).shift(LEFT * 0.2)
            self.fit(fl, 3.2)
            fl.move_to(DOWN * 3.4)
            self.play(FadeIn(fl), run_time=0.2)
            self.until(tr, 0.38)
            pull = self.T("PULL", 54, ORANGE_).move_to(UP * 4.9)
            self.play(FadeIn(pull), j[1].animate.shift(UP * 0.5), j[2].animate.shift(DOWN * 0.5),
                      j[0].animate.stretch(1.35, 1), run_time=0.6)
            pd = self.T("pressure drops", 44, WHITE).move_to(DOWN * 4.2)
            self.play(FadeIn(pd), run_time=0.2)
            self.until(tr, 0.86)
            bub = Circle(0.55, stroke_color=WHITE, stroke_width=6, fill_color=WHITE, fill_opacity=0.2).move_to(j[0])
            self.sfx("pop_hard", -3)
            self.play(GrowFromCenter(bub), Flash(j[0], color=ORANGE_, flash_radius=1.6), run_time=0.3, rate_func=back_out)
            self.slam("CRACK!", ORANGE_, UP * 0.8 + RIGHT * 2.6, 70, sound=None)
        self.wipe()

        with self.say("mri") as tr:
            ring = Annulus(inner_radius=1.9, outer_radius=2.9, fill_color=GREY_D, fill_opacity=1, stroke_color=GREY_B,
                           stroke_width=4).move_to(UP * 0.9)
            hand = self.emo("hand_with_fingers_splayed", 2.0).move_to(ring)
            self.play(FadeIn(ring, scale=0.8), run_time=0.35)
            self.pop(hand, sound="pop_long")
            lab = self.chip("filmed inside an MRI", ORANGE_, BLACK, 44, UP * 4.9)
            self.pop(lab, sound="ding_correct", gain=-10)
            cam = self.emo("microscope", 1.4).move_to(DOWN * 3.0 + LEFT * 2.4)
            yr = self.T("2015 study", 42, GREY_A).next_to(cam, RIGHT, buff=0.3)
            self.pop(cam, sound=None)
            self.play(FadeIn(yr), run_time=0.2)
        self.wipe()

        with self.say("wait") as tr:
            sw = self.emo("stopwatch", 2.6).move_to(UP * 2.6)
            self.pop(sw, sound="pop_long")
            big = self.T("~20 min", 110, ORANGE_).move_to(DOWN * 0.3)
            self.play(FadeIn(big, scale=1.5), run_time=0.3)
            bar_bg = RoundedRectangle(width=6.4, height=0.6, corner_radius=0.3, stroke_color=GREY_B, stroke_width=4).move_to(DOWN * 2.3)
            bar = RoundedRectangle(width=0.01, height=0.5, corner_radius=0.25, fill_color=LIME, fill_opacity=1,
                                   stroke_width=0).move_to(bar_bg.get_left() + RIGHT * 0.05, aligned_edge=LEFT)
            self.add(bar_bg, bar)
            rl = self.T("reloading…", 40, LIME).move_to(DOWN * 3.3)
            self.play(FadeIn(rl), bar.animate.stretch_to_fit_width(6.3, about_edge=LEFT), run_time=2.0)
        self.wipe()

        with self.say("myth") as tr:
            h1 = self.emo("hand_with_fingers_splayed", 2.0).move_to(LEFT * 2.0 + UP * 2.6)
            h2 = self.emo("hand_with_fingers_splayed", 2.0).move_to(RIGHT * 2.0 + UP * 2.6)
            h2.stretch(-1, 0)
            self.pop(h1, h2, sound="pop_long")
            l1 = self.T("cracked", 40, ORANGE_).next_to(h1, UP, buff=0.25)
            l1b = self.T("60 years", 40, ORANGE_).next_to(h1, DOWN, buff=0.25)
            l2 = self.T("never", 40, GREY_B).next_to(h2, UP, buff=0.25)
            self.play(FadeIn(l1), FadeIn(l1b), FadeIn(l2), run_time=0.3)
            self.until(tr, 0.68)
            res = self.chip("NO arthritis in either hand", LIME, BLACK, 40, DOWN * 1.0)
            self.fit(res, 8.2)
            c1 = self.emo("check_mark_button", 1.0).next_to(l1b, DOWN, buff=0.2)
            c2 = self.emo("check_mark_button", 1.0).move_to([h2.get_x(), c1.get_y(), 0])
            self.pop(res, c1, c2, sound="level_complete", gain=-9)
            self.pop(self.follow(DOWN * 3.6), sound=None)
        self.outro(hold=1.8)


class ShortVoice(YouthShort):
    ACCENT = PINK
    N = {
        "hook": "Why does your voice sound so weird in recordings?",
        "two": "When you talk, you hear yourself in two ways: through the air, and through the bones of your skull.",
        "bones": "Bone carries the deep, low sounds better. So inside your head, your voice sounds richer and deeper.",
        "rec": "A recording only catches the sound through the air. And that's the voice everyone else hears. Sorry!",
    }
    CAPS = {}
    SOURCES = ["Stenfelt & Goode, \"Bone-conducted sound: physiological and clinical aspects\", "
               "Otology & Neurotology 26, 1245 (2005)"]

    def bars(self, heights, color, x0):
        return VGroup(*[RoundedRectangle(width=0.42, height=h, corner_radius=0.1, fill_color=color, fill_opacity=1,
                                         stroke_width=0).move_to(RIGHT * (x0 + 0.55 * i) + DOWN * 1.6, aligned_edge=DOWN)
                        for i, h in enumerate(heights)])

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            ph = self.emo("mobile_phone", 2.6).move_to(UP * 0.8 + LEFT * 1.6)
            self.pop(ph, sound="pop_hard")
            ff = self.emo("face_screaming_in_fear", 2.2).move_to(UP * 0.8 + RIGHT * 1.8)
            self.pop(ff, sound="bass_hit", gain=-6)
            self.slam("THAT'S ME?!", PINK, UP * 4.6, 108, sound=None)
            self.shake(ff)
        self.wipe()

        with self.say("two") as tr:
            sk = self.emo("skull", 3.4).move_to(UP * 0.6 + LEFT * 0.6)
            ear = self.emo("ear", 1.4).move_to(UP * 0.6 + RIGHT * 2.9)
            self.pop(sk, sound="pop_long")
            self.pop(ear, sound=None)
            mouth = sk.get_center() + DOWN * 1.0 + RIGHT * 0.6
            air = ArcBetweenPoints(mouth, ear.get_center() + DOWN * 0.3, angle=PI * 0.8, stroke_color=SKY, stroke_width=8)
            bone = Line(mouth, ear.get_center() + LEFT * 0.5, stroke_color=SUN, stroke_width=8)
            self.until(tr, 0.4)
            la = self.chip("through the AIR", SKY, BLACK, 40, DOWN * 3.3)
            self.play(Create(air), FadeIn(la), run_time=0.6)
            d1 = Dot(radius=0.18, color=SKY).move_to(mouth)
            self.play(MoveAlongPath(d1, air), run_time=0.6)
            self.until(tr, 0.7)
            lb = self.chip("through your BONES", SUN, BLACK, 40, UP * 4.6)
            self.play(Create(bone), FadeIn(lb), run_time=0.5)
            d2 = Dot(radius=0.18, color=SUN).move_to(mouth)
            self.sfx("drum_deep_impact", -18)
            self.play(MoveAlongPath(d2, bone), run_time=0.5)
        self.wipe()

        with self.say("bones") as tr:
            t1 = self.T("in your head", 50, SUN).move_to(UP * 4.6)
            self.play(FadeIn(t1), run_time=0.2)
            b = self.bars([0.6, 0.9, 1.3, 1.6, 1.8, 1.6, 1.2, 0.8, 0.5, 0.4, 0.3], PINK, -2.75)
            self.play(LaggedStart(*[GrowFromEdge(x, DOWN) for x in b], lag_ratio=0.05), run_time=0.6)
            low = self.T("LOW", 36, GREY_B).next_to(b[0], DOWN, buff=0.3)
            high = self.T("HIGH", 36, GREY_B).next_to(b[-1], DOWN, buff=0.3)
            self.play(FadeIn(low), FadeIn(high), run_time=0.2)
            self.until(tr, 0.35)
            self.sfx("bass_hit", -10)
            self.play(*[x.animate.stretch_to_fit_height(x.height * f, about_edge=DOWN)
                        for x, f in zip(b, [2.6, 2.4, 2.1, 1.8, 1.4, 1.1, 1, 1, 1, 1, 1])], run_time=0.6)
            boost = self.chip("low sounds boosted", SUN, BLACK, 40, UP * 3.2)
            self.pop(boost, sound=None)
            self.until(tr, 0.75)
            rich = self.T("richer + deeper", 52, WHITE).move_to(DOWN * 3.6)
            mic = self.emo("microphone", 1.4).next_to(rich, LEFT, buff=0.3)
            self.pop(rich, mic, sound="sparkle_magic", gain=-10)
        self.wipe()

        with self.say("rec") as tr:
            ph = self.emo("mobile_phone", 2.4).move_to(UP * 3.2 + LEFT * 1.8)
            self.pop(ph, sound="pop_long")
            la = self.chip("AIR only", SKY, BLACK, 44).next_to(ph, RIGHT, buff=0.4)
            self.pop(la, sound=None)
            self.until(tr, 0.42)
            eh = self.T("= what everyone hears", 48, WHITE).move_to(UP * 0.6)
            self.fit(eh, 8.2)
            self.play(FadeIn(eh, shift=UP * 0.2), run_time=0.3)
            self.until(tr, 0.8)
            sw = self.emo("anxious_face_with_sweat", 1.7).move_to(DOWN * 1.7 + LEFT * 1.5)
            sorry = self.chip("SORRY!", PINK, WHITE, 52).next_to(sw, RIGHT, buff=0.3)
            self.pop(sw, sorry, sound="trombone_fail", gain=-9)
            self.pop(self.follow(DOWN * 3.8), sound=None)
        self.outro(hold=1.8)

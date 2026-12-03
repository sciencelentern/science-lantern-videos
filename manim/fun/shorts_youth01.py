"""Youth-style Shorts, pilot batch (EN): fast hooks, 3D emoji, sound effects, music bed.

    cd manim/fun
    ../tools/fetch_assets.sh            # once per machine
    manim --config_file ../scenes/manim.cfg shorts_youth01.py ShortSpicyWater
    manim --config_file ../scenes/manim.cfg shorts_youth01.py ShortMentos
"""
from youth_kit import *


def bottle(h=4.2, color="#3B1F14", label=None):
    w = h * 0.36
    body = RoundedRectangle(width=w, height=h * 0.72, corner_radius=w * 0.28, fill_color=color, fill_opacity=1,
                            stroke_color=WHITE, stroke_width=3)
    shoulder = Polygon([-w / 2 + 0.05, 0, 0], [w / 2 - 0.05, 0, 0], [w * 0.16, h * 0.17, 0], [-w * 0.16, h * 0.17, 0],
                       fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    shoulder.next_to(body, UP, buff=-0.25)
    neck = Rectangle(width=w * 0.32, height=h * 0.12, fill_color=color, fill_opacity=1, stroke_color=WHITE,
                     stroke_width=3).next_to(shoulder, UP, buff=0)
    lab = Rectangle(width=w, height=h * 0.16, fill_color="#D32F2F", fill_opacity=1, stroke_width=0).move_to(body)
    g = VGroup(body, shoulder, neck, lab)
    if label:
        g.add(Text(label, font="Inter", weight=HEAVY, font_size=26, color=WHITE).move_to(lab))
    return g


class ShortSpicyWater(YouthShort):
    ACCENT = HOT
    N = {
        "hook": "Your tongue thinks it's on fire. It's lying to you.",
        "trick": "Chili peppers contain capsaicin. It plugs into your tongue's heat sensor, so your brain screams: FIRE!",
        "prank": "But nothing is burning. Your brain just got pranked.",
        "water": "So you grab water. Big mistake! Capsaicin is oily, and oil and water don't mix, so water just spreads it.",
        "milk": "Milk works better: its protein, casein, grabs the capsaicin and washes it away.",
        "end": "Skip the water. Grab the milk!",
    }
    CAPS = {}
    SOURCES = ["Caterina et al., Nature 389, 816 (1997): capsaicin activates the heat receptor TRPV1",
               "Nobel Prize in Physiology or Medicine 2021 (D. Julius, A. Patapoutian)",
               "Nolden, Lenart & Hayes, Physiology & Behavior 208, 112557 (2019): milk best reduces chili burn"]

    def construct(self):
        self.setup_lecture()

        # 1 · hook ------------------------------------------------------------------------------------------
        with self.say("hook") as tr:
            tongue = self.emo("tongue", 3.0).move_to(UP * 0.6)
            self.pop(tongue, sound="pop_hard")
            fires = [self.emo("fire", 1.5).move_to(UP * 0.6 + d) for d in (LEFT * 2.6 + UP * 1.4, RIGHT * 2.6 + UP * 1.4,
                                                                           LEFT * 2.2 + DOWN * 1.7, RIGHT * 2.2 + DOWN * 1.7)]
            self.sfx("fire_whoosh", -6)
            self.play(LaggedStart(*[FadeIn(f, scale=0.2, rate_func=back_out) for f in fires], lag_ratio=0.25),
                      run_time=0.9)
            t1 = self.slam("ON FIRE?!", HOT, UP * 4.8, 110)
            self.shake(tongue)
            self.wait(max(0.05, tr.duration * 0.62 - 2.0))
            liar = self.chip("IT'S LYING", SUN, BLACK, 48, DOWN * 3.6)
            self.pop(liar, sound="drum_joke_accent", gain=-6)
        self.wipe()

        # 2 · the trick ---------------------------------------------------------------------------------------
        with self.say("trick") as tr:
            pep = self.emo("hot_pepper", 2.2).move_to(LEFT * 2.4 + UP * 3.6)
            cap = self.T("capsaicin", 46, HOT).next_to(pep, RIGHT, buff=0.3)
            self.pop(pep, sound="pop_long")
            self.play(FadeIn(cap, shift=LEFT * 0.3), run_time=0.3)
            # the heat sensor: a socket with a notch; capsaicin is the key
            sock = VGroup(
                RoundedRectangle(width=3.6, height=1.6, corner_radius=0.3, fill_color="#2A3140", fill_opacity=1,
                                 stroke_color=SKY, stroke_width=5),
            ).move_to(DOWN * 0.9)
            notch = Square(0.7, fill_color=BLACK, fill_opacity=1, stroke_color=SKY, stroke_width=5).move_to(
                sock.get_top() + DOWN * 0.3)
            slab = self.T("HEAT SENSOR", 34, SKY).next_to(sock, DOWN, buff=0.3)
            sub = self.T("(TRPV1)", 28, GREY_B, BOLD).next_to(slab, DOWN, buff=0.12)
            self.play(FadeIn(VGroup(sock, notch), shift=UP * 0.3), FadeIn(slab), FadeIn(sub), run_time=0.5)
            key = Square(0.62, fill_color=HOT, fill_opacity=1, stroke_width=0).move_to(UP * 1.9)
            self.play(FadeIn(key, scale=0.3), run_time=0.3)
            self.wait(rt(tr.duration * 0.25, 0.1))
            self.sfx("coin", -8)
            self.play(key.animate.move_to(notch), run_time=0.6, rate_func=rate_functions.ease_in_back)
            self.play(sock[0].animate.set_fill(HOT, 1).set_stroke(SUN), Flash(notch, color=SUN, line_length=0.5,
                                                                            flash_radius=1.3), run_time=0.35)
            brain = self.emo("brain", 1.6).move_to(RIGHT * 2.3 + UP * 1.6)
            self.pop(brain, sound=None)
            self.wait(max(0.05, tr.duration - 4.3))
            fire_t = self.slam("FIRE!!!", HOT, UP * 1.6 + LEFT * 1.4, 100, sound="fire_whoosh", gain=-4)
            self.shake(brain, 0.15, 8, 0.45)
        self.wipe()

        # 3 · pranked -----------------------------------------------------------------------------------------
        with self.say("prank") as tr:
            th = self.emo("thermometer", 2.6).move_to(LEFT * 1.8 + UP * 2.0)
            x = self.emo("cross_mark", 1.4).move_to(th.get_center() + RIGHT * 1.0 + DOWN * 0.6)
            self.pop(th, sound="pop_long")
            self.pop(x, sound="pop_hard")
            nob = self.T("no real burn", 46, GREY_A).next_to(th, RIGHT, buff=0.5).shift(UP * 0.3)
            nob.set_x(max(nob.get_x(), 0.6))
            self.play(FadeIn(nob, shift=UP * 0.2), run_time=0.3)
            self.wait(max(0.05, tr.duration * 0.45))
            clown = self.emo("clown_face", 2.6).move_to(DOWN * 1.4)
            self.pop(clown, sound="laugh_cartoon", gain=-7)
            pr = self.chip("PRANKED", PINK, WHITE, 56, DOWN * 3.6)
            self.pop(pr, sound=None)
        self.wipe()

        # 4 · water spreads it ----------------------------------------------------------------------------------
        with self.say("water") as tr:
            cup = self.emo("droplet", 1.8).move_to(UP * 4.4 + LEFT * 2.2)
            wt = self.T("water", 50, SKY).next_to(cup, RIGHT, buff=0.3)
            self.pop(cup, sound="water_splash", gain=-8)
            self.play(FadeIn(wt), run_time=0.25)
            tongue = RoundedRectangle(width=7.0, height=4.2, corner_radius=2.0, fill_color="#E57373", fill_opacity=0.9,
                                      stroke_width=0).move_to(DOWN * 0.8)
            self.play(FadeIn(tongue), run_time=0.3)
            rng = np.random.default_rng(3)
            oil = VGroup(*[Circle(0.17, fill_color=HOT, fill_opacity=1, stroke_color=SUN, stroke_width=2).move_to(
                DOWN * 0.8 + RIGHT * rng.uniform(-0.6, 0.6) + UP * rng.uniform(-0.5, 0.5)) for _ in range(10)])
            olab = self.T("oily capsaicin", 34, SUN).next_to(tongue, UP, buff=0.2)
            self.play(FadeIn(oil, scale=0.4), FadeIn(olab), run_time=0.4)
            self.wait(rt(tr.duration * 0.2, 0.1))
            mistake = self.chip("BIG MISTAKE", HOT, WHITE, 50, UP * 3.15 + RIGHT * 1.3)
            self.pop(mistake, sound="trombone_fail", gain=-6)
            drops = VGroup(*[Circle(0.2, fill_color=SKY, fill_opacity=0.85, stroke_width=0).move_to(
                UP * 2.4 + RIGHT * rng.uniform(-2.5, 2.5)) for _ in range(9)])
            self.sfx("splash_cartoon", -8)
            self.play(LaggedStart(*[d.animate.move_to(DOWN * 0.8 + RIGHT * rng.uniform(-1.4, 1.4) + UP * rng.uniform(-0.8, 0.8))
                                    for d in drops], lag_ratio=0.08), run_time=0.8)
            self.wait(max(0.05, tr.duration * 0.25))
            self.play(*[o.animate.move_to(DOWN * 0.8 + RIGHT * rng.uniform(-3.0, 3.0) + UP * rng.uniform(-1.6, 1.6))
                        for o in oil], run_time=1.2, rate_func=rate_functions.ease_out_cubic)
            spread = self.T("…it just SPREADS", 50, SUN).move_to(DOWN * 4.1)
            self.play(FadeIn(spread, shift=UP * 0.2), run_time=0.3)
        self.wipe()

        # 5 · milk grabs it -------------------------------------------------------------------------------------
        with self.say("milk") as tr:
            milk = self.emo("glass_of_milk", 2.4).move_to(UP * 4.1 + LEFT * 2.0)
            mt = self.T("milk", 64, WHITE).next_to(milk, RIGHT, buff=0.4)
            self.pop(milk, sound="sparkle_magic", gain=-9)
            self.play(FadeIn(mt), run_time=0.25)
            tongue = RoundedRectangle(width=7.0, height=4.2, corner_radius=2.0, fill_color="#E57373", fill_opacity=0.9,
                                      stroke_width=0).move_to(DOWN * 0.6)
            rng = np.random.default_rng(7)
            oil = VGroup(*[Circle(0.17, fill_color=HOT, fill_opacity=1, stroke_color=SUN, stroke_width=2).move_to(
                DOWN * 0.6 + RIGHT * rng.uniform(-2.8, 2.8) + UP * rng.uniform(-1.5, 1.5)) for _ in range(10)])
            self.play(FadeIn(tongue), FadeIn(oil), run_time=0.35)
            grab = VGroup(*[Circle(0.36, fill_color=WHITE, fill_opacity=0.95, stroke_width=0).move_to(o.get_center() + RIGHT * 6.5)
                            for o in oil])
            lab = self.T("casein (milk protein)", 40, WHITE).move_to(UP * 1.95 + RIGHT * 1.3)
            self.play(FadeIn(lab, shift=UP * 0.2), run_time=0.3)
            self.wait(rt(tr.duration * 0.15, 0.1))
            self.sfx("pop_silly_cluster", -8)
            self.play(LaggedStart(*[g.animate.move_to(o) for g, o in zip(grab, oil)], lag_ratio=0.06), run_time=0.9)
            pairs = VGroup(*[VGroup(g, o) for g, o in zip(grab, oil)])
            self.sfx("whoosh_air", -8)
            self.play(LaggedStart(*[p.animate.shift(RIGHT * 9) for p in pairs], lag_ratio=0.05), run_time=1.0,
                      rate_func=rate_functions.ease_in_cubic)
            self.remove(pairs)
            ok = self.emo("check_mark_button", 1.6).move_to(DOWN * 0.6)
            self.pop(ok, sound="ding_correct", gain=-6)
        self.wipe()

        # 6 · end -----------------------------------------------------------------------------------------------
        with self.say("end") as tr:
            r1 = Group(self.emo("droplet", 1.5), self.T("water", 64, GREY_B), self.emo("cross_mark", 1.3)).arrange(RIGHT, buff=0.4)
            r2 = Group(self.emo("glass_of_milk", 1.5), self.T("milk", 64, WHITE), self.emo("check_mark_button", 1.3)).arrange(RIGHT, buff=0.4)
            Group(r1, r2).arrange(DOWN, buff=0.7).move_to(UP * 2.4)
            self.pop(r1, sound="piano_fail", gain=-9)
            self.pop(r2, sound="level_complete", gain=-8)
            face = self.emo("face_with_tears_of_joy", 1.9).move_to(DOWN * 1.3)
            self.pop(face, sound=None)
            self.pop(self.follow(DOWN * 3.7), sound="pop_long")
        self.outro(hold=1.8)


class ShortMentos(YouthShort):
    ACCENT = LIME
    N = {
        "hook": "Coke plus Mentos: BOOM! But it's not a chemical reaction.",
        "gas": "Soda is packed with carbon dioxide under pressure. It wants out, but bubbles need a place to start.",
        "zoom": "Zoom into a Mentos: it's covered in tiny bumps and pits. Perfect launch pads for bubbles.",
        "rush": "Thousands of bubbles form at once, and the gas blasts the soda up like a rocket.",
        "diet": "Diet soda works best: its sweetener lowers surface tension, so bubbles form faster. And heavy Mentos sink, fizzing all the way down.",
        "end": "No new chemicals. Just physics. Mind blown?",
    }
    CAPS = {}
    SOURCES = ["T.S. Coffey, \"Diet Coke and Mentos: What is really behind this physical reaction?\", "
               "Am. J. Phys. 76, 551 (2008)"]

    def fountain(self, base, h=6.0, n=36, color="#C08A5B", seed=1, rt_=1.1):
        rng = np.random.default_rng(seed)
        drops = VGroup(*[Circle(rng.uniform(0.08, 0.2), fill_color=color, fill_opacity=0.95, stroke_width=0).move_to(base)
                         for _ in range(n)])
        col = Polygon(base + LEFT * 0.16, base + RIGHT * 0.16, base + UP * h * 0.8 + RIGHT * 0.55, base + UP * h * 0.8 + LEFT * 0.55,
                      fill_color=color, fill_opacity=0.9, stroke_width=0)
        col.stretch_to_fit_height(0.01, about_edge=DOWN)
        self.add(col, drops)
        anims = [col.animate.stretch_to_fit_height(h * 0.8, about_edge=DOWN)]
        anims += [d.animate.move_to(base + UP * rng.uniform(0.4, 1.0) * h + RIGHT * rng.uniform(-0.9, 0.9)).set_opacity(0.85)
                  for d in drops]
        self.play(LaggedStart(*anims, lag_ratio=0.02), run_time=rt_, rate_func=rate_functions.ease_out_cubic)
        drops.add(col)
        return drops

    def construct(self):
        self.setup_lecture()

        # 1 · hook ------------------------------------------------------------------------------------------
        with self.say("hook") as tr:
            b = bottle(4.6, label="SODA").move_to(DOWN * 2.6)
            self.play(FadeIn(b, shift=UP * 0.4), run_time=0.3)
            candy = self.emo("candy", 1.2).move_to(UP * 5.2)
            self.add(candy)
            self.sfx("falling_whistle", -10)
            self.play(candy.animate.move_to(b[2].get_top() + UP * 0.2), run_time=0.55, rate_func=rate_functions.ease_in_quad)
            self.remove(candy)
            self.sfx("explosion_hit", -9)
            self.sfx("soda_pour_fizz", -8)
            boom = self.emo("collision", 2.4).move_to(b[2].get_top() + UP * 1.8)
            self.add(boom)
            drops = self.fountain(b[2].get_top(), 7.5, rt_=0.9)
            t = self.slam("BOOM!", LIME, UP * 5.0, 120, sound=None)
            self.wait(max(0.05, tr.duration * 0.42 - 2.3))
            self.play(FadeOut(drops), FadeOut(boom), FadeOut(t), run_time=0.25)
            no = self.chip("NOT a chemical reaction", HOT, WHITE, 46, UP * 4.9)
            head = self.emo("exploding_head", 2.0).move_to(UP * 2.4)
            self.pop(no, head, sound="drum_joke_accent", gain=-6)
        self.wipe()

        # 2 · gas under pressure --------------------------------------------------------------------------------
        with self.say("gas") as tr:
            b = bottle(6.0, label="SODA").move_to(DOWN * 0.8)
            self.play(FadeIn(b), run_time=0.3)
            body = b[0]
            rng = np.random.default_rng(4)
            gas = VGroup(*[Circle(0.07, fill_color=WHITE, fill_opacity=0.9, stroke_width=0).move_to(
                body.get_center() + RIGHT * rng.uniform(-0.85, 0.85) + UP * rng.uniform(-1.8, 1.8)) for _ in range(40)])
            self.play(FadeIn(gas, lag_ratio=0.03), run_time=0.6)
            co2 = self.T("CO₂ under pressure", 46, LIME).move_to(UP * 4.6)
            self.play(FadeIn(co2, shift=UP * 0.2), run_time=0.3)
            self.sfx("liquid_bubble", -8)
            for _ in range(2):
                self.play(*[g.animate.shift(RIGHT * rng.uniform(-0.08, 0.08) + UP * rng.uniform(-0.08, 0.08)) for g in gas],
                          run_time=0.25)
            self.wait(max(0.05, tr.duration * 0.35))
            think = self.emo("thinking_face", 1.8).move_to(RIGHT * 2.9 + UP * 2.4)
            where = self.chip("start where?", SUN, BLACK, 38, RIGHT * 1.9 + DOWN * 4.4)
            self.pop(think, where, sound="pop_long")
        self.wipe()

        # 3 · zoom into the Mentos ------------------------------------------------------------------------------
        with self.say("zoom") as tr:
            mic = self.emo("magnifying_glass_tilted_left", 1.6).move_to(LEFT * 2.8 + UP * 4.8)
            self.pop(mic, sound="whoosh_air")
            rng = np.random.default_rng(11)
            R, n = 2.9, 64
            pts = [np.array([np.cos(a), np.sin(a), 0]) * R * (1 + 0.07 * rng.uniform(-1, 1)) for a in np.linspace(0, TAU, n, endpoint=False)]
            mentos = Polygon(*pts, fill_color="#F4F1EA", fill_opacity=1, stroke_color=GREY_B, stroke_width=3).move_to(UP * 0.4)
            pits = VGroup(*[Circle(rng.uniform(0.08, 0.2), fill_color="#C9C3B6", fill_opacity=1, stroke_width=0).move_to(
                mentos.get_center() + rng.uniform(0, 0.85 * R) * np.array([np.cos(a), np.sin(a), 0]))
                for a in rng.uniform(0, TAU, 45)])
            self.sfx("whoosh_light_pop", -8)
            self.play(GrowFromCenter(mentos), run_time=0.5)
            self.play(FadeIn(pits, lag_ratio=0.02), run_time=0.5)
            lab = self.T("bumps & pits", 50, LIME).move_to(UP * 4.6 + RIGHT * 0.9)
            self.play(FadeIn(lab), run_time=0.25)
            self.wait(rt(tr.duration * 0.3, 0.1))
            bub = VGroup(*[Circle(0.16, stroke_color=SKY, stroke_width=4, fill_opacity=0).move_to(p.get_center())
                           for p in pits[:24]])
            pad = self.chip("bubble launch pads", SKY, BLACK, 38, DOWN * 3.9)
            self.sfx("pop_silly_cluster", -7)
            self.play(LaggedStart(*[GrowFromCenter(c) for c in bub], lag_ratio=0.05), FadeIn(pad), run_time=1.0)
            self.play(*[c.animate.scale(1.6).shift(UP * 0.5) for c in bub], run_time=0.5)
        self.wipe()

        # 4 · the rush --------------------------------------------------------------------------------------------
        with self.say("rush") as tr:
            b = bottle(5.0, label="SODA").move_to(DOWN * 2.4)
            self.add(b)
            rng = np.random.default_rng(5)
            body = b[0]
            bubbles = VGroup(*[Circle(rng.uniform(0.05, 0.12), stroke_color=WHITE, stroke_width=2, fill_opacity=0).move_to(
                body.get_bottom() + UP * 0.3 + RIGHT * rng.uniform(-0.7, 0.7)) for _ in range(50)])
            self.sfx("liquid_bubble", -6)
            self.play(LaggedStart(*[c.animate.move_to(b[2].get_center()) for c in bubbles], lag_ratio=0.015), run_time=1.0)
            self.remove(bubbles)
            self.sfx("fire_whoosh", -8)
            self.sfx("soda_pour_fizz", -9)
            drops = self.fountain(b[2].get_top(), 8.5, n=50, seed=9, rt_=1.2)
            rocket = self.emo("rocket", 1.8).move_to(RIGHT * 2.7 + UP * 3.4)
            self.pop(rocket, sound="whoosh_fast")
            k = self.chip("thousands at once", LIME, BLACK, 40, LEFT * 1.6 + UP * 5.3)
            self.pop(k, sound=None)
        self.wipe()

        # 5 · diet + heavy ----------------------------------------------------------------------------------------
        with self.say("diet") as tr:
            b1 = bottle(3.6, label="REG").move_to(LEFT * 2.1 + DOWN * 3.0)
            b2 = bottle(3.6, color="#2B2B2B", label="DIET").move_to(RIGHT * 2.1 + DOWN * 3.0)
            self.play(FadeIn(b1, shift=UP * 0.3), FadeIn(b2, shift=UP * 0.3), run_time=0.35)
            f1 = Rectangle(width=0.45, height=0.01, fill_color="#C08A5B", fill_opacity=0.9, stroke_width=0)
            f2 = f1.copy()
            f1.move_to(b1[2].get_top(), aligned_edge=DOWN)
            f2.move_to(b2[2].get_top(), aligned_edge=DOWN)
            self.add(f1, f2)
            self.sfx("soda_pour_fizz", -9)
            self.play(f1.animate.stretch_to_fit_height(3.6, about_edge=DOWN),
                      f2.animate.stretch_to_fit_height(6.6, about_edge=DOWN), run_time=1.0)
            win = self.emo("party_popper", 1.5).next_to(f2, LEFT, buff=0.25).shift(UP * 2.4)
            st = self.T("lower surface tension", 36, LIME).move_to(UP * 6.0 + RIGHT * 0.5)
            self.fit(st, 7.6)
            self.pop(win, sound="bell_achievement", gain=-9)
            self.play(FadeIn(st), run_time=0.3)
            self.wait(max(0.05, tr.duration * 0.45 - 2.0))
            self.play(FadeOut(VGroup(f1, f2, st)), FadeOut(win), FadeOut(b1), b2.animate.move_to(DOWN * 1.2).scale(1.4),
                      run_time=0.45)
            m = Circle(0.32, fill_color="#F4F1EA", fill_opacity=1, stroke_color=GREY_B, stroke_width=2).move_to(UP * 3.6)
            heavy = self.T("heavy → sinks fast", 40, SUN).move_to(UP * 4.9)
            self.play(FadeIn(m), FadeIn(heavy), run_time=0.3)
            trail = TracedPath(m.get_center, stroke_color=SKY, stroke_width=6, dissipating_time=0.6)
            self.add(trail)
            self.sfx("falling_whistle", -11)
            self.play(m.animate.move_to(b2[0].get_bottom() + UP * 0.45), run_time=1.0, rate_func=rate_functions.ease_in_quad)
            rng = np.random.default_rng(2)
            bub = VGroup(*[Circle(0.07, stroke_color=WHITE, stroke_width=2).move_to(
                b2[0].get_center() + RIGHT * rng.uniform(-0.6, 0.6) + UP * rng.uniform(-1.8, 1.8)) for _ in range(30)])
            self.play(FadeIn(bub, lag_ratio=0.03), run_time=0.5)
        self.wipe()

        # 6 · end -----------------------------------------------------------------------------------------------
        with self.say("end") as tr:
            r1 = Group(self.T("chemistry", 64, GREY_B), self.emo("cross_mark", 1.3)).arrange(RIGHT, buff=0.4)
            r2 = Group(self.T("physics", 64, WHITE), self.emo("check_mark_button", 1.3)).arrange(RIGHT, buff=0.4)
            Group(r1, r2).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(UP * 3.4)
            self.pop(r1, sound="piano_fail", gain=-9)
            self.pop(r2, sound="level_complete", gain=-8)
            head = self.emo("exploding_head", 2.4).move_to(DOWN * 0.6)
            self.pop(head, sound="explosion_hit", gain=-14)
            self.pop(self.follow(DOWN * 3.7), sound="pop_long")
        self.outro(hold=1.8)

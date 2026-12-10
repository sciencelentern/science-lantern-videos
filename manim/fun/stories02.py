"""Story Shorts, batch 2 (minimal stick-figure style). Calm narration (Edge voices), no music.

Facts / sources:
- Mild dehydration (~2 % body water loss) can impair attention, psychomotor skills and immediate memory, mostly
  studied with heat/exercise: Adan, "Cognitive performance and dehydration", J. Am. Coll. Nutr. 31, 71-78 (2012);
  Lieberman, "Hydration and cognition: a critical review", J. Am. Coll. Nutr. 26, 555S-561S (2007). Wording kept
  cautious ("peut", "ممكن").
- Light walking vs sitting lowers post-meal glucose and insulin: Buffey et al., Sports Med. 52, 1765-1787 (2022).
  Walking as soon as possible after a meal blunts the glucose peak more than exercising before it: meta-analysis on
  exercise timing, Sports Med. (2023), PMID 36715875.
"""
from story_kit import *


def glass(ink, level=0.8, h=1.1, w=0.7):
    cup = VMobject(stroke_color=ink, stroke_width=5).set_points_as_corners(
        [[-w / 2, h / 2, 0], [-w * 0.4, -h / 2, 0], [w * 0.4, -h / 2, 0], [w / 2, h / 2, 0]])
    wh = h * level
    water = Polygon([-w * 0.4, -h / 2, 0], [w * 0.4, -h / 2, 0],
                    [w * 0.4 + w * 0.1 * level, -h / 2 + wh, 0], [-w * 0.4 - w * 0.1 * level, -h / 2 + wh, 0],
                    fill_color="#4FA3D9", fill_opacity=0.85, stroke_width=0)
    return VGroup(water, cup)


class _Water(StoryShort):
    def construct(self):
        self.setup_lecture()
        L = self.LINES
        with self.say("hook") as tr:
            f = self.fig("stand")
            self.play(FadeIn(f, shift=UP * 0.2), run_time=0.4)
            self.show(*L["hook"])
            self.pose(f, "think", rt=0.5)
            self.play(f.animate.set_opacity(0.55), run_time=0.8)
        with self.say("cause") as tr:
            self.show(*L["cause"])
            g = glass(self.ink).move_to(RIGHT * 1.8 + UP * (GROUND + 0.6))
            self.play(FadeIn(g, shift=UP * 0.3), run_time=0.6)
            self.sfx("liquid_bubble")
            self.ripple(g.get_center(), n=2, r=1.2, color="#4FA3D9")
        self.clear_stage()

        with self.say("science") as tr:
            self.set_mood("cream", rt=0.6)
            f = self.fig("stand", -1.2)
            tank = RoundedRectangle(width=0.9, height=2.6, corner_radius=0.2, stroke_color=self.ink, stroke_width=5)
            tank.move_to(RIGHT * 1.6 + UP * (GROUND + 1.5))
            fill = Rectangle(width=0.8, height=2.5, fill_color="#4FA3D9", fill_opacity=0.9, stroke_width=0)
            fill.move_to(tank.get_bottom() + UP * 0.05, aligned_edge=DOWN)
            gl = glow(0.9).move_to(self.head_of(f))
            self.play(FadeIn(f), FadeIn(tank), FadeIn(fill), FadeIn(gl), run_time=0.5)
            self.show(*L["science"], size=68)
            self.until(tr, 0.25)
            self.play(fill.animate.stretch_to_fit_height(2.2, about_edge=DOWN), run_time=1.2)
            mark = Text("−2 %", font="Inter", weight=BOLD, font_size=44, color=ORANGE).next_to(tank, RIGHT, buff=0.25).align_to(fill, UP)
            self.play(FadeIn(mark, shift=LEFT * 0.2), run_time=0.4)
            self.sfx("pop_bubble")
            self.until(tr, 0.5)
            self.play(FadeOut(gl), f.animate.set_opacity(0.5), run_time=0.8)
            self.pose(f, "shrug", rt=0.5)
        self.clear_stage()

        with self.say("tip") as tr:
            self.set_mood("navy", rt=0.6)
            f = self.fig("stand")
            g = glass(self.ink).scale(0.7).move_to(self.head_of(f) + RIGHT * 0.9 + DOWN * 0.9)
            self.play(FadeIn(f), FadeIn(g), run_time=0.4)
            self.show(*L["tip"])
            self.until(tr, 0.2)
            self.pose(f, "think", rt=0.4)
            self.play(g.animate.move_to(self.head_of(f) + RIGHT * 0.45 + DOWN * 0.2).rotate(25 * DEGREES), run_time=0.6)
            self.sfx("liquid_bubble")
            self.play(g[0].animate.stretch_to_fit_height(0.05, about_edge=DOWN), run_time=1.0)
            self.play(FadeOut(g), run_time=0.2)
            self.pose(f, "up", rt=0.4, smile=True)
            gl = glow(1.0).move_to(self.head_of(f))
            self.play(FadeIn(gl), run_time=0.5)
            self.ripple(self.head_of(f), n=2, r=1.6)
        self.clear_stage()

        with self.say("end") as tr:
            self.set_mood("forest", rt=0.6)
            g = glass(self.ink, level=0.85).scale(1.3).move_to(UP * (GROUND + 0.9))
            gl = glow(1.6, n=12, op=0.06, color="#4FA3D9").move_to(g)
            self.play(FadeIn(gl), FadeIn(g, shift=UP * 0.3), run_time=0.6)
            self.show(*L["end"], size=84)
            self.ripple(g.get_center(), n=3, r=2.2, color="#4FA3D9", rt=1.6)
        self.wait(0.4)
        self.outro()


class StoryWaterAR(_Water):
    LANG = "ar"
    VOICE = "ar-EG-ShakirNeural"
    RATE = "-6%"
    FONT = "Cairo"
    N = {
        "hook": "حاسِس إِنَّك تَعْبان… ومِش مِرَكِّز؟",
        "cause": "ساعات كُلّ اللي ناقْصَك… شُوَيَّة مَيَّة.",
        "science": "لَوْ جِسْمَك خِسِر حَوالي اِتْنين في المِيَّة مِن المَيَّة اللي فيه، تَرْكيزَك وذاكْرِتَك القَصيرَة مُمْكِن يِقِلّوا. خُصوصًا في الحَرّ، أَوْ بَعْد الرِّياضَة.",
        "tip": "الحَلّ بَسيط: كُبّايَة مَيَّة… ومَتِسْتَنّاش لِحَدّ ما تِعْطَش أَوي.",
        "end": "اِشْرَب كُبّايَة دِلْوَقْتي… وقولّي حَسّيت بِفَرْق وَلّا لَأ.",
    }
    LINES = {
        "hook": ["*تعبان*؟", "ومش مركّز"],
        "cause": ["ناقصك", "*مية*"],
        "science": ["*٢٪* مية أقل", "تركيز أقل"],
        "tip": ["*كباية* مية"],
        "end": ["*دلوقتي*"],
    }
    SOURCES = ["Adan، J. Am. Coll. Nutr. 31، 71–78 (2012)",
               "Lieberman، J. Am. Coll. Nutr. 26، 555S–561S (2007)",
               "رسوم متحركة وصوت بأدوات الذكاء الاصطناعي"]


class StoryWaterFR(_Water):
    LANG = "fr"
    N = {
        "hook": "Tu te sens fatigué… et pas concentré ?",
        "cause": "Parfois, il te manque juste… un peu d'eau.",
        "science": "Perdre environ deux pour cent de l'eau de ton corps peut déjà diminuer ton attention et ta mémoire immédiate. "
                   "Surtout quand il fait chaud, ou après le sport.",
        "tip": "Le réflexe est simple : un verre d'eau… et n'attends pas d'avoir très soif.",
        "end": "Bois un verre maintenant… et dis-moi si tu sens la différence.",
    }
    LINES = {
        "hook": ["*Fatigué* ?", "pas concentré ?"],
        "cause": ["il te manque", "de l'*eau*"],
        "science": ["*2 %* d'eau en moins", "attention en baisse"],
        "tip": ["un *verre d'eau*"],
        "end": ["*maintenant*"],
    }
    SOURCES = ["Adan, J. Am. Coll. Nutr. 31, 71–78 (2012)",
               "Lieberman, J. Am. Coll. Nutr. 26, 555S–561S (2007)",
               "Animation et voix réalisées avec des outils d'IA"]


def bump(height, ink, color=ORANGE, x0=-3.2, x1=3.2, base=0.0):
    axis = Line([x0, base, 0], [x1, base, 0], stroke_width=3, color=ink).set_opacity(0.5)
    curve = ParametricFunction(lambda t: np.array([t, base + 0.25 + height * np.exp(-((t + 0.8) ** 2) / 1.2), 0]),
                               t_range=[x0, x1], stroke_width=8, color=color)
    return VGroup(axis, curve)


class _Walk(StoryShort):
    def walk(self, f, dx, steps=6, rt=2.4):
        for k in range(steps):
            new = stick("walk1" if k % 2 == 0 else "walk2", color=self.ink, scale=self.FIG)
            new.move_to(f.get_bottom() + RIGHT * dx / steps, aligned_edge=DOWN)
            self.play(Transform(f, new), run_time=rt / steps, rate_func=linear)

    def construct(self):
        self.setup_lecture()
        L = self.LINES
        with self.say("hook") as tr:
            sofa = VGroup(RoundedRectangle(width=2.6, height=0.55, corner_radius=0.15, fill_color=ORANGE, fill_opacity=0.85, stroke_width=0),
                          RoundedRectangle(width=2.6, height=0.9, corner_radius=0.15, fill_color=ORANGE, fill_opacity=0.55, stroke_width=0).shift(UP * 0.6 + RIGHT * 0.0)
                          ).move_to(UP * (GROUND + 0.55))
            s = self.fig("sit").move_to([-0.3, GROUND + 0.8, 0], aligned_edge=DOWN)
            self.play(FadeIn(sofa), FadeIn(s), run_time=0.5)
            self.show(*L["hook"])
            self.until(tr, 0.6)
            zs = Text("…", font="Inter", weight=BOLD, font_size=60, color=self.ink).move_to(self.head_of(s) + UR * 0.5)
            self.play(FadeIn(zs), run_time=0.4)
        self.clear_stage()

        with self.say("spike") as tr:
            self.show(*L["spike"])
            b = bump(3.0, self.ink).move_to(UP * 0.4)
            self.play(Create(b[0]), run_time=0.3)
            self.play(Create(b[1]), run_time=1.6, rate_func=linear)
            peak = Dot(b[1].point_from_proportion(0.37), radius=0.12, color=ORANGE)
            self.play(FadeIn(peak, scale=0.3), run_time=0.3)
            self.ripple(peak.get_center(), n=2, r=1.0)
        self.clear_stage()

        with self.say("walk") as tr:
            self.set_mood("cream", rt=0.6)
            f = self.fig("walk1", -3.0)
            self.play(FadeIn(f), run_time=0.3)
            self.show(*L["walk1"])
            self.walk(f, 3.0, steps=8, rt=3.0)
            self.until(tr, 0.55)
            self.show(*L["walk2"])
            gl = glow(1.1).move_to(f.get_center())
            self.play(FadeIn(gl), run_time=0.6)
            self.walk(f, 2.0, steps=6, rt=2.0)
        self.clear_stage()

        with self.say("tip") as tr:
            self.set_mood("navy", rt=0.6)
            self.show(*L["tip"])
            b1 = bump(3.0, self.ink, color=ORANGE).move_to(UP * 0.2)
            b2 = bump(1.6, self.ink, color="#7FD38A").move_to(UP * 0.2).align_to(b1, DOWN)
            self.play(Create(b1), run_time=1.0)
            self.until(tr, 0.35)
            self.play(TransformFromCopy(b1[1], b2[1]), b1[1].animate.set_opacity(0.3), run_time=1.2)
            lab1 = Text("assis" if self.LANG == "fr" else "قاعد", font=self.FONT, weight=BOLD, font_size=36,
                        color=ORANGE).move_to(UP * 3.0 + LEFT * 2.4)
            lab2 = Text("marche" if self.LANG == "fr" else "مشي", font=self.FONT, weight=BOLD, font_size=36,
                        color="#7FD38A").move_to(UP * 1.5 + RIGHT * 1.0)
            self.play(FadeIn(lab1), FadeIn(lab2), run_time=0.4)
            self.sfx("pop_bubble")
        self.clear_stage()

        with self.say("end") as tr:
            self.set_mood("forest", rt=0.6)
            figs = [self.fig("walk1", x) for x in (-3.4, -2.0, -0.6)]
            self.play(*[FadeIn(m) for m in figs], run_time=0.3)
            self.show(*L["end"], size=80)
            for k in range(8):
                anims = []
                for m in figs:
                    new = stick("walk2" if k % 2 == 0 else "walk1", color=self.ink, scale=self.FIG)
                    new.move_to(m.get_bottom() + RIGHT * 0.35, aligned_edge=DOWN)
                    anims.append(Transform(m, new))
                self.play(*anims, run_time=0.3, rate_func=linear)
            for m in figs:
                self.pose(m, "up", rt=0.2, smile=True)
            self.play(*[FadeIn(glow(0.6).move_to(self.head_of(m))) for m in figs], run_time=0.4)
        self.wait(0.4)
        self.outro()


class StoryWalkAR(_Walk):
    LANG = "ar"
    VOICE = "ar-EG-ShakirNeural"
    RATE = "-6%"
    FONT = "Cairo"
    N = {
        "hook": "بَعْد الأَكْل… بِتِتْرِمي عَلَى الكَنَبَة؟",
        "spike": "بَعْد الوَجْبَة، السُّكَّر في دَمَّك بِيِعْلَى.",
        "walk": "بَسّ مَشْيَة خَفيفَة بِتْقَلِّل الاِرْتِفاع دَه، مُقارْنَةً بِالقَعْدَة. لِإِنّ عَضَلاتَك بِتِسْتَعْمِل السُّكَّر دَه كَوَقود.",
        "tip": "والأَحْسَن إِنَّك تِتْمَشَّى بَعْد الأَكْل عَلَى طول… حَتَّى كام دَقيقَة بِيْفَرَّقوا.",
        "end": "جَرَّبْها النَّهارْدَه: عَشَر دَقايِق مَشْي بَعْد العَشا.",
    }
    LINES = {
        "hook": ["بعد *الأكل*", "على الكنبة؟"],
        "spike": ["*السكر*", "بيعلى"],
        "walk1": ["*مشية* خفيفة"],
        "walk2": ["العضلات", "*بتحرق* السكر"],
        "tip": ["*على طول*", "بعد الأكل"],
        "end": ["١٠ دقايق", "*مشي*"],
    }
    SOURCES = ["Buffey et al.، Sports Medicine 52، 1765–1787 (2022)",
               "Sports Medicine (2023)، توقيت الرياضة بعد الأكل، PMID 36715875",
               "رسوم متحركة وصوت بأدوات الذكاء الاصطناعي"]


class StoryWalkFR(_Walk):
    LANG = "fr"
    N = {
        "hook": "Après manger… tu t'affales sur le canapé ?",
        "spike": "Après un repas, le sucre dans ton sang monte.",
        "walk": "Mais une petite marche, même légère, fait baisser ce pic par rapport à rester assis. "
                "Tes muscles utilisent ce sucre comme carburant.",
        "tip": "Le mieux : marcher juste après le repas… même quelques minutes, ça compte.",
        "end": "Ce soir, essaie : dix minutes de marche après le dîner.",
    }
    LINES = {
        "hook": ["après *manger*", "le canapé ?"],
        "spike": ["le *sucre*", "monte"],
        "walk1": ["une petite *marche*"],
        "walk2": ["les muscles", "*brûlent* le sucre"],
        "tip": ["*juste après*", "le repas"],
        "end": ["10 min de", "*marche*"],
    }
    SOURCES = ["Buffey et al., Sports Medicine 52, 1765–1787 (2022)",
               "Sports Medicine (2023), méta-analyse sur le moment de l'exercice, PMID 36715875",
               "Animation et voix réalisées avec des outils d'IA"]

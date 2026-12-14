"""Story Shorts, batch 1 (minimal stick-figure style). Calm narration (Edge voices), no music.

Facts / sources:
- Smiles are copied automatically: Dimberg, Thunberg & Elmehed, "Unconscious facial reactions to emotional facial
  expressions", Psychological Science 11, 86-89 (2000): zygomatic (smile) muscle activity rises in response to happy
  faces even when they are not consciously seen. Dimberg & Thunberg, "Rapid facial reactions to emotional facial
  expressions", Scand. J. Psychol. 39, 39-45 (1998): responses within ~300-400 ms (well under a second).
- Hadith: "تبسُّمك في وجه أخيك لك صدقة", Sunan at-Tirmidhi 1956 (graded hasan).
- Sleep consolidates memory: Diekelmann & Born, "The memory function of sleep", Nat. Rev. Neurosci. 11, 114-126 (2010).
- Sleep duration: Hirshkowitz et al., National Sleep Foundation recommendations, Sleep Health 1, 40-43 (2015):
  7-9 h for young adults (18-25) and adults.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg stories01.py StorySmileAR
"""
from story_kit import *


class _Smile(StoryShort):
    def construct(self):
        self.setup_lecture()
        L = self.LINES
        with self.say("hook") as tr:
            f = self.fig("stand")
            self.play(FadeIn(f, shift=UP * 0.2), run_time=0.5)
            self.show(*L["hook"])
            self.pose(f, "think", rt=0.5)
            q = Text("?", font="Inter", weight=BOLD, font_size=60, color=ORANGE).move_to(self.head_of(f) + UR * 0.55)
            self.play(FadeIn(q, scale=0.3), run_time=0.3)
            self.sfx("pop_bubble")
        with self.say("free") as tr:
            self.show(*L["free"])
            self.play(FadeOut(q), run_time=0.2)
            self.pose(f, "shrug", rt=0.5)
            g = glow(0.9).move_to(f.get_center() + UP * 0.35)
            self.play(FadeIn(g), run_time=0.8)
            self.until(tr, 0.7)
            h = heart(0.32).move_to(f.get_center() + UP * 0.35)
            self.play(FadeIn(h, scale=0.3), run_time=0.4)
            self.sfx("pop_bubble")
        self.clear_stage()

        with self.say("mimic") as tr:
            self.set_mood("cream", rt=0.7)
            a = self.fig("stand", -1.5)
            b = self.fig("stand", 1.5)
            self.play(FadeIn(a), FadeIn(b), run_time=0.4)
            self.show(*L["mimic"])
            self.until(tr, 0.15)
            self.pose(a, "wave", rt=0.4, smile=True)
            ga = glow(1.0).move_to(self.head_of(a))
            self.play(FadeIn(ga), run_time=0.4)
            self.ripple(self.head_of(a), n=3, r=2.2)
            self.until(tr, 0.6)
            self.pose(b, "stand", rt=0.3, smile=True)
            gb = glow(1.0).move_to(self.head_of(b))
            self.play(FadeIn(gb), run_time=0.5)
            self.sfx("pop_bubble")
        with self.say("spread") as tr:
            self.show(*L["spread"])
            c = self.fig("stand", 3.6).set_opacity(0)
            self.add(c)
            self.play(VGroup(a, ga).animate.shift(LEFT * 1.0), VGroup(b, gb).animate.shift(LEFT * 0.9),
                      c.animate.set_opacity(1).shift(LEFT * 1.1), run_time=0.7)
            self.ripple(self.head_of(b), n=2, r=1.8)
            self.pose(c, "wave", rt=0.3, smile=True)
            gc = glow(1.0).move_to(self.head_of(c))
            self.play(FadeIn(gc), run_time=0.4)
            self.sfx("pop_bubble")
        self.clear_stage()

        with self.say("value") as tr:
            self.set_mood("forest", rt=0.9)
            a = self.fig("stand", -0.75, smile=True)
            b = self.fig("stand", 0.75, smile=True)
            g = glow(2.1, n=14, op=0.06).move_to((self.head_of(a) + self.head_of(b)) / 2 + DOWN * 0.3)
            self.play(FadeIn(a), FadeIn(b), FadeIn(g), run_time=0.8)
            self.show(*L["value1"], size=66)
            ring = DashedVMobject(Circle(radius=1.9, stroke_color=ORANGE, stroke_width=3), num_dashes=40).move_to(g)
            self.play(Create(ring), run_time=1.2)
            self.until(tr, 0.62)
            self.show(*L["value2"], size=88)
            self.ripple(g.get_center(), n=3, r=2.4, rt=1.6)
        self.clear_stage()

        with self.say("end") as tr:
            self.set_mood("cream", rt=0.6)
            figs = [self.fig("stand", x) for x in (-1.6, 0, 1.6)]
            self.play(*[FadeIn(m, shift=UP * 0.2) for m in figs], run_time=0.4)
            self.show(*L["end"])
            self.until(tr, 0.35)
            for m in figs:
                self.pose(m, "up", rt=0.25, smile=True)
            gl = [glow(0.6).move_to(self.head_of(m)) for m in figs]
            self.play(*[FadeIn(x) for x in gl], run_time=0.5)
            self.sfx("pop_bubble")
        self.wait(0.4)
        self.outro()


class StorySmileAR(_Smile):
    LANG = "ar"
    VOICE = "ar-EG-ShakirNeural"
    RATE = "-6%"
    FONT = "Cairo"
    N = {
        "hook": "تِعْرَف إيه أَرْخَص حاجَة في الدُّنْيا؟",
        "free": "حاجَة مِن غير فُلوس… ومِن غير أَيّ مَجْهود.",
        "mimic": "لَمّا حَدّ يِبْتِسِمْلَك، عَضَلات وِشَّك بِتْقَلِّد اِبْتِسامْتُه لِوَحْدَها… مِن غير ما تاخُد بالَك، وفي أَقَلّ مِن ثانْيَة.",
        "spread": "يَعْني الاِبْتِسامَة بِتِتْنِقِل مِن شَخْص لِلتّاني… زَيّ العَدْوَى، بَسّ عَدْوَى حِلْوَة.",
        "value": "ومِن أَكْتَر مِن أَلْف وأَرْبَعْمِيت سَنَة، النَّبِيّ صَلَّى اللهُ عَلَيْهِ وسَلَّم قال: تَبَسُّمُكَ في وَجْهِ أَخِيكَ لَكَ صَدَقَة.",
        "end": "جَرَّبْها النَّهارْدَه… واِبْتِسِم لِأَوِّل حَدّ تِقابْلُه.",
    }
    LINES = {
        "hook": ["*أرخص* حاجة؟"],
        "free": ["من غير", "*فلوس*"],
        "mimic": ["وشّك", "*بيقلّد*"],
        "spread": ["الابتسامة", "*بتتنقل*"],
        "value1": ["تبسُّمك في وجه أخيك"],
        "value2": ["لك *صدقة*"],
        "end": ["جرّبها", "*النهارده*"],
    }
    SOURCES = ["Dimberg, Thunberg & Elmehed، Psychological Science 11، 86–89 (2000)",
               "Dimberg & Thunberg، Scand. J. Psychol. 39، 39–45 (1998): رد فعل في أقل من ثانية",
               "سنن الترمذي، حديث 1956 (حسن)",
               "رسوم متحركة وصوت بأدوات الذكاء الاصطناعي"]


class StorySmileFR(_Smile):
    LANG = "fr"
    N = {
        "hook": "Quelle est la chose la moins chère du monde ?",
        "free": "Elle ne coûte rien. Pas un centime… et aucun effort.",
        "mimic": "Quand quelqu'un te sourit, les muscles de ton visage imitent son sourire tout seuls… "
                 "sans que tu t'en rendes compte, en moins d'une seconde.",
        "spread": "Un sourire, ça se transmet d'une personne à l'autre. Comme une contagion… mais une bonne.",
        "value": "C'est sans doute le cadeau le plus simple que tu puisses faire aujourd'hui. Et il ne s'use jamais.",
        "end": "Essaie aujourd'hui : souris à la première personne que tu croises.",
    }
    LINES = {
        "hook": ["La chose", "la *moins chère* ?"],
        "free": ["*0* centime"],
        "mimic": ["ton visage", "*imite*"],
        "spread": ["ça se", "*transmet*"],
        "value1": ["le cadeau"],
        "value2": ["le plus *simple*"],
        "end": ["Essaie", "*aujourd'hui*"],
    }
    SOURCES = ["Dimberg, Thunberg & Elmehed, Psychological Science 11, 86–89 (2000)",
               "Dimberg & Thunberg, Scand. J. Psychol. 39, 39–45 (1998) : réaction en moins d'une seconde",
               "Animation et voix réalisées avec des outils d'IA"]


class StorySmileEN(_Smile):
    LANG = "en"
    VOICE = "en-US-AndrewMultilingualNeural"
    RATE = "-4%"
    N = {
        "hook": "What's the cheapest thing in the world?",
        "free": "It costs nothing. Not a penny… and no effort at all.",
        "mimic": "When someone smiles at you, the muscles of your face copy their smile on their own… "
                 "without you even noticing, in less than a second.",
        "spread": "A smile passes from one person to the next. Like something contagious… but a good one.",
        "value": "It may be the simplest gift you can give today. And it never wears out.",
        "end": "Try it today: smile at the first person you meet.",
    }
    LINES = {
        "hook": ["The *cheapest*", "thing?"],
        "free": ["*0* cost"],
        "mimic": ["your face", "*copies*"],
        "spread": ["it", "*spreads*"],
        "value1": ["maybe"],
        "value2": ["the *simplest*"],
        "end": ["Try it", "*today*"],
    }
    SOURCES = ["Dimberg, Thunberg & Elmehed, Psychological Science 11, 86–89 (2000)",
               "Dimberg & Thunberg, Scand. J. Psychol. 39, 39–45 (1998): reaction in under one second",
               "Animation and voice made with AI tools"]


def desk(ink):
    top = Line(LEFT * 1.1, RIGHT * 1.1, stroke_width=6, color=ink).move_to(UP * (GROUND + 1.05))
    legs = VGroup(Line(top.get_left(), [top.get_left()[0], GROUND, 0]), Line(top.get_right(), [top.get_right()[0], GROUND, 0]))
    legs.set_stroke(ink, 5)
    lamp = VGroup(Line(top.get_right() + LEFT * 0.3, top.get_right() + LEFT * 0.3 + UP * 0.7, stroke_width=4, color=ink),
                  Polygon([-0.25, 0, 0], [0.25, 0, 0], [0.12, 0.25, 0], [-0.12, 0.25, 0], fill_color=ORANGE, fill_opacity=1,
                          stroke_width=0).move_to(top.get_right() + LEFT * 0.3 + UP * 0.8))
    book = Rectangle(width=0.6, height=0.12, fill_color=ORANGE, fill_opacity=1, stroke_width=0).next_to(top, UP, buff=0).shift(LEFT * 0.3)
    return VGroup(top, legs, lamp, book)


class _Sleep(StoryShort):
    def construct(self):
        self.setup_lecture()
        L = self.LINES
        with self.say("hook") as tr:
            f = self.fig("stand")
            bk = Rectangle(width=0.45, height=0.6, fill_color=ORANGE, fill_opacity=1, stroke_width=0)
            self.play(FadeIn(f, shift=UP * 0.2), run_time=0.4)
            self.show(*L["hook"])
            self.pose(f, "think", rt=0.4)
            bk.move_to(f.get_center() + RIGHT * 0.55 + UP * 0.2)
            self.play(FadeIn(bk, scale=0.3), run_time=0.3)
            self.sfx("pop_bubble")
        self.clear_stage()

        with self.say("night") as tr:
            self.set_mood("forest", rt=0.7)
            d = desk(self.ink).shift(RIGHT * 0.9)
            s = self.fig("sit", -0.9).shift(UP * 0.0)
            s.move_to([-0.6, GROUND + 0.55, 0], aligned_edge=DOWN)
            lg = glow(1.2, n=12, op=0.06).move_to(d[2][1])
            self.play(FadeIn(d), FadeIn(s), FadeIn(lg), run_time=0.6)
            self.show(*L["night"])
            moon = VGroup(Circle(radius=0.45, fill_color=LIGHT, fill_opacity=1, stroke_width=0),
                          Circle(radius=0.42, fill_color=FOREST, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.2 + UP * 0.1)
                          ).move_to(UP * 1.8 + RIGHT * 2.6)
            self.play(FadeIn(moon), run_time=0.5)
            self.until(tr, 0.6)
            clock = Text("3:00", font="Inter", weight=BOLD, font_size=44, color=ORANGE).move_to(UP * 1.8 + LEFT * 2.4)
            self.play(FadeIn(clock, scale=0.5), run_time=0.4)
            self.sfx("tick_soft")
        self.clear_stage()

        with self.say("brain") as tr:
            self.set_mood("navy", rt=0.6)
            body = stick("stand", color=self.ink, scale=1.3).rotate(-PI / 2)
            body.move_to([0.2, GROUND + 0.35, 0], aligned_edge=DOWN)
            pillow = RoundedRectangle(width=0.9, height=0.35, corner_radius=0.15, fill_color=self.ink, fill_opacity=0.35,
                                      stroke_width=0).next_to(body, RIGHT, buff=-0.45).align_to(body, DOWN).shift(DOWN * 0.05)
            bed = Line(LEFT * 2.0, RIGHT * 2.4, stroke_width=8, color=self.ink).move_to(UP * (GROUND + 0.3))
            self.play(FadeIn(bed), FadeIn(pillow), FadeIn(body), run_time=0.5)
            self.show(*L["brain1"])
            zs = VGroup(*[Text("z", font="Inter", weight=BOLD, font_size=30 + 10 * k, color=self.ink)
                          .move_to(body[1].get_center() + UP * (0.6 + 0.45 * k) + RIGHT * 0.3 * k) for k in range(3)])
            self.play(LaggedStart(*[FadeIn(z, shift=UP * 0.2) for z in zs], lag_ratio=0.3), run_time=1.0)
            self.until(tr, 0.45)
            self.show(*L["brain2"])
            head = body[1].get_center()
            dots = VGroup(*[Dot(radius=0.06, color=ORANGE).move_to(head + np.array([np.random.uniform(-3, 3), np.random.uniform(1.5, 3.5), 0]))
                            for _ in range(16)])
            self.play(FadeIn(dots), run_time=0.4)
            g = glow(0.8).move_to(head)
            self.play(dots.animate.move_to(head).scale(0.3), FadeIn(g), run_time=1.4)
            self.remove(dots)
            self.sfx("pop_bubble")
        self.clear_stage()

        with self.say("compare") as tr:
            self.set_mood("cream", rt=0.6)
            a = self.fig("stand", -1.6, smile=True)
            b = self.fig("stand", 1.6)
            self.play(FadeIn(a), FadeIn(b), run_time=0.4)
            self.show(*L["compare"])
            ga = glow(1.0).move_to(self.head_of(a))
            self.play(FadeIn(ga), run_time=0.5)
            self.pose(a, "up", rt=0.4, smile=True)
            self.until(tr, 0.55)
            self.play(b.animate.set_opacity(0.45), run_time=0.4)
            self.pose(b, "shrug", rt=0.4)
            q = Text("?", font="Inter", weight=BOLD, font_size=56, color=ORANGE).move_to(self.head_of(b) + UR * 0.5)
            self.play(FadeIn(q, scale=0.3), run_time=0.3)
        self.clear_stage()

        with self.say("end") as tr:
            self.show(*L["end"], size=84)
            figs = [self.fig("stand", x) for x in (-1.6, 0, 1.6)]
            self.play(*[FadeIn(m, shift=UP * 0.2) for m in figs], run_time=0.4)
            self.until(tr, 0.55)
            for m in figs:
                self.pose(m, "up", rt=0.25, smile=True)
            self.play(*[FadeIn(glow(0.6).move_to(self.head_of(m))) for m in figs], run_time=0.5)
            self.sfx("pop_bubble")
        self.wait(0.4)
        self.outro()


class StorySleepAR(_Sleep):
    LANG = "ar"
    VOICE = "ar-EG-ShakirNeural"
    RATE = "-6%"
    FONT = "Cairo"
    N = {
        "hook": "عايِز تِنْجَح في الاِمْتِحان الجاي؟",
        "night": "ناس كِتير بِتِسْهَر طول اللَّيْل تِذاكِر… وتُدْخُل الاِمْتِحان مِن غير ما تِنام.",
        "brain": "بَسّ العِلْم بِيْقول إِنّ النَّوْم مِش وَقْت ضايِع. وإِنْتَ نايِم، مُخَّك بِيْراجِع اللي ذاكِرْتُه… وبِيْثَبِّتُه في الذّاكْرَة.",
        "compare": "واللي بِيْنام بَعْد ما يِذاكِر، بِيِفْتِكِر أَحْسَن مِن اللي بِيِسْهَر اللَّيْل كُلُّه.",
        "end": "فَذاكِر كُوَيِّس… ونام مِن سَبَع لِتِسَع ساعات. وجَرَّبْها في الاِمْتِحان الجاي.",
    }
    LINES = {
        "hook": ["عايز *تنجح*؟"],
        "night": ["*سهر*", "طول الليل"],
        "brain1": ["وانت *نايم*"],
        "brain2": ["مخك *بيثبّت*", "اللي ذاكرته"],
        "compare": ["النوم =", "*ذاكرة* أقوى"],
        "end": ["من ٧ لـ ٩", "*ساعات* نوم"],
    }
    SOURCES = ["Diekelmann & Born، Nature Reviews Neuroscience 11، 114–126 (2010)",
               "Hirshkowitz et al.، Sleep Health 1، 40–43 (2015): من 7 إلى 9 ساعات للشباب",
               "رسوم متحركة وصوت بأدوات الذكاء الاصطناعي"]


class StorySleepFR(_Sleep):
    LANG = "fr"
    N = {
        "hook": "Tu veux réussir ton prochain examen ?",
        "night": "Beaucoup d'étudiants révisent toute la nuit… et arrivent à l'examen sans avoir dormi.",
        "brain": "Pourtant, le sommeil n'est pas du temps perdu. Pendant que tu dors, ton cerveau rejoue ce que tu as appris… "
                 "et le fixe dans ta mémoire.",
        "compare": "Ceux qui dorment après avoir révisé se souviennent mieux que ceux qui passent la nuit debout.",
        "end": "Alors révise bien… et dors entre sept et neuf heures. Essaie avant ton prochain examen !",
    }
    LINES = {
        "hook": ["*Réussir*", "ton examen ?"],
        "night": ["*Nuit blanche*"],
        "brain1": ["Quand tu *dors*"],
        "brain2": ["ton cerveau", "*révise*"],
        "compare": ["sommeil =", "*mémoire*"],
        "end": ["7 à 9", "*heures*"],
    }
    SOURCES = ["Diekelmann & Born, Nature Reviews Neuroscience 11, 114–126 (2010)",
               "Hirshkowitz et al., Sleep Health 1, 40–43 (2015) : 7 à 9 h pour les jeunes adultes",
               "Animation et voix réalisées avec des outils d'IA"]

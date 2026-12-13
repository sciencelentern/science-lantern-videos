"""Story Shorts, batch 3 (minimal stick-figure style). Calm narration (Edge voices), no music.
Arabic narration is fully diacritized for pronunciation; on-screen Arabic is shown without tashkeel (story_kit.plain).

Facts / sources:
- Testing effect: Roediger & Karpicke, "Test-enhanced learning: taking memory tests improves long-term retention",
  Psychological Science 17, 249-255 (2006). One week later, students who repeatedly recalled a passage remembered
  ~61 % vs ~40 % for students who only re-read it (Washington University press release, 2006); repeated studying
  made students MORE confident even though they remembered less.
"""
from story_kit import *


def book(ink, w=0.9, h=0.6):
    return VGroup(Rectangle(width=w, height=h, fill_color=ORANGE, fill_opacity=1, stroke_width=0),
                  Line(UP * h / 2, DOWN * h / 2, stroke_width=3, color=ink))


class _Recall(StoryShort):
    def construct(self):
        self.setup_lecture()
        L = self.LINES
        with self.say("hook") as tr:
            f = self.fig("think")
            b = book(self.ink).move_to(self.head_of(f) + RIGHT * 0.65 + DOWN * 0.75)
            self.play(FadeIn(f), FadeIn(b), run_time=0.4)
            self.show(*L["hook"])
            for k in range(3):
                self.play(b.animate.shift(UP * 0.12), run_time=0.15)
                self.play(b.animate.shift(DOWN * 0.12), run_time=0.15)
            self.until(tr, 0.6)
            dots = VGroup(*[Dot(radius=0.07, color=ORANGE).move_to(self.head_of(f) + np.array([np.random.uniform(-0.2, 0.2), np.random.uniform(-0.1, 0.2), 0]))
                            for _ in range(14)])
            self.add(dots)
            self.play(*[d.animate.shift(np.array([np.random.uniform(-3.5, 3.5), np.random.uniform(1.0, 3.0), 0])).set_opacity(0)
                        for d in dots], run_time=1.4)
            self.remove(dots)
            self.pose(f, "shrug", rt=0.4)
        with self.say("illusion") as tr:
            self.show(*L["illusion"], size=88)
            g = glow(1.0).move_to(self.head_of(f))
            self.play(FadeIn(g), run_time=0.5)
            self.until(tr, 0.55)
            self.play(FadeOut(g, scale=1.6), run_time=0.8)
        self.clear_stage()

        with self.say("test") as tr:
            self.set_mood("cream", rt=0.6)
            f = self.fig("think", -1.4)
            page = Rectangle(width=1.6, height=2.1, fill_color=WHITE, fill_opacity=1, stroke_color=self.ink, stroke_width=3)
            page.move_to(RIGHT * 1.6 + UP * (GROUND + 1.25))
            self.play(FadeIn(f), FadeIn(page), run_time=0.4)
            self.show(*L["test"])
            self.until(tr, 0.35)
            lines = VGroup(*[Line(LEFT * 0.55, RIGHT * (0.55 - 0.25 * (k % 2)), stroke_width=5, color=ORANGE)
                             .move_to(page.get_top() + DOWN * (0.35 + 0.3 * k)) for k in range(6)])
            for ln in lines:
                self.play(Create(ln), run_time=0.25)
            self.sfx("pop_bubble")
            g = glow(1.0).move_to(self.head_of(f))
            self.play(FadeIn(g), run_time=0.4)
            self.pose(f, "up", rt=0.4, smile=True)
        self.clear_stage()

        with self.say("data") as tr:
            self.set_mood("navy", rt=0.6)
            self.show(*L["data0"], size=60)
            base = GROUND + 0.1
            ax = Line([-3.0, base, 0], [3.0, base, 0], stroke_width=3, color=self.ink).set_opacity(0.6)
            b1 = Rectangle(width=1.6, height=4.0 * 0.40, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to([-1.3, base, 0], aligned_edge=DOWN)
            b2 = Rectangle(width=1.6, height=4.0 * 0.61, fill_color=ORANGE, fill_opacity=1, stroke_width=0).move_to([1.3, base, 0], aligned_edge=DOWN)
            self.play(Create(ax), run_time=0.3)
            self.until(tr, 0.35)
            self.play(GrowFromEdge(b1, DOWN), run_time=0.7)
            t1 = Text(self.PCT[0], font=self.FONT, weight=BOLD, font_size=50, color=GREY_B).next_to(b1, UP, buff=0.2)
            l1 = MarkupText(self.LAB[0], font=self.FONT, weight=BOLD, font_size=40, color=self.ink).next_to(b1, DOWN, buff=0.3)
            self.play(FadeIn(t1), FadeIn(l1), run_time=0.3)
            self.until(tr, 0.6)
            self.play(GrowFromEdge(b2, DOWN), run_time=0.8)
            t2 = Text(self.PCT[1], font=self.FONT, weight=BOLD, font_size=56, color=ORANGE).next_to(b2, UP, buff=0.2)
            l2 = MarkupText(self.LAB[1], font=self.FONT, weight=BOLD, font_size=40, color=self.ink).next_to(b2, DOWN, buff=0.3)
            self.play(FadeIn(t2), FadeIn(l2), run_time=0.3)
            self.sfx("pop_bubble")
            self.ripple(b2.get_top(), n=2, r=1.2)
        self.clear_stage()

        with self.say("end") as tr:
            self.set_mood("forest", rt=0.6)
            f = self.fig("stand")
            b = book(self.ink).move_to(RIGHT * 1.6 + UP * (GROUND + 0.3))
            self.play(FadeIn(f), FadeIn(b), run_time=0.4)
            self.show(*L["end"], size=80)
            self.play(b.animate.stretch(0.15, 0), run_time=0.4)
            self.sfx("pop_bubble")
            self.until(tr, 0.4)
            self.pose(f, "wave", rt=0.4, smile=True)
            g = glow(1.2).move_to(self.head_of(f))
            self.play(FadeIn(g), run_time=0.5)
            self.ripple(self.head_of(f), n=3, r=2.0)
        self.wait(0.4)
        self.outro()


class StoryRecallFR(_Recall):
    LANG = "fr"
    LAB = ("relire", "se tester")
    PCT = ("40 %", "61 %")
    N = {
        "hook": "Tu relis ton cours trois fois… et le jour de l'examen, tout s'envole ?",
        "illusion": "Relire donne l'impression de savoir. Mais c'est une illusion : ton cerveau reconnaît le texte… il ne le retrouve pas tout seul.",
        "test": "Le secret, c'est de te tester. Ferme le cahier, prends une feuille blanche, et écris tout ce dont tu te souviens.",
        "data": "Dans une expérience célèbre, une semaine plus tard, ceux qui s'étaient testés se souvenaient d'environ soixante et un pour cent du texte. "
                "Ceux qui avaient seulement relu : quarante pour cent.",
        "end": "Ce soir, ferme ton cours… et récite. C'est plus dur, mais c'est comme ça que ça rentre.",
    }
    LINES = {
        "hook": ["tu *relis*", "3 fois…"],
        "illusion": ["une *illusion*"],
        "test": ["*teste*-toi"],
        "data0": ["1 semaine plus tard"],
        "end": ["ferme le cours", "*récite*"],
    }
    SOURCES = ["Roediger & Karpicke, « Test-enhanced learning », Psychological Science 17, 249–255 (2006)",
               "Washington University in St. Louis (2006) : 61 % vs 40 % retenus après une semaine",
               "Animation et voix réalisées avec des outils d'IA"]


class StoryRecallAR(_Recall):
    LANG = "ar"
    VOICE = "ar-EG-ShakirNeural"
    RATE = "-6%"
    FONT = "Cairo"
    LAB = ("قراية", "اختبار")
    PCT = ("٤٠٪", "٦١٪")
    N = {
        "hook": "بِتِقْرا الدَّرْس تَلات مَرّات… ويوم الاِمْتِحان كُلُّه يِطير؟",
        "illusion": "القِرايَة بِتِدّيك إِحْساس إِنَّك فاهِم. بَسّ دَه خِداع: مُخَّك بِيِتْعَرَّف عَلَى الكَلام… لَكِن مِش بِيِفْتِكْرُه لِوَحْدُه.",
        "test": "السِّرّ إِنَّك تِخْتِبِر نَفْسَك. اِقْفِل الكَشْكول، وهات وَرَقَة فاضْيَة، واكْتِب كُلّ اللي فاكْرُه.",
        "data": "في تَجْرِبَة مَشْهورَة، بَعْد أُسْبوع، اللي اِخْتَبَروا نَفْسُهُم اِفْتَكَروا حَوالي واحِد وسِتّين في المِيَّة مِن النَّصّ. "
                "واللي قَرَوا بَسّ: أَرْبِعين في المِيَّة.",
        "end": "النَّهارْدَه بِاللَّيْل، اِقْفِل الكِتاب… وسَمَّع لِنَفْسَك. أَصْعَب شُوَيَّة، بَسّ كِدَه المَعْلومَة بِتِثْبَت.",
    }
    LINES = {
        "hook": ["بتقرا *تلات* مرات"],
        "illusion": ["*خداع*"],
        "test": ["*اختبر* نفسك"],
        "data0": ["بعد أسبوع"],
        "end": ["اقفل الكتاب", "*وسمع*"],
    }
    SOURCES = ["Roediger & Karpicke، Psychological Science 17، 249–255 (2006)",
               "Washington University in St. Louis (2006): ٦١٪ مقابل ٤٠٪ بعد أسبوع",
               "رسوم متحركة وصوت بأدوات الذكاء الاصطناعي"]


class StoryRecallEN(_Recall):
    LANG = "en"
    VOICE = "en-US-AndrewMultilingualNeural"
    RATE = "-4%"
    LAB = ("re-read", "self-test")
    PCT = ("40%", "61%")
    N = {
        "hook": "You re-read your notes three times… and on exam day, it's all gone?",
        "illusion": "Re-reading makes you feel like you know it. But that's an illusion: your brain recognises the text… "
                    "it can't pull it out on its own.",
        "test": "The secret is to test yourself. Close the notebook, grab a blank page, and write down everything you remember.",
        "data": "In a famous experiment, one week later, students who tested themselves remembered about sixty-one percent "
                "of the text. Students who only re-read it: forty percent.",
        "end": "Tonight, close your notes… and recite. It's harder, but that's how it sticks.",
    }
    LINES = {
        "hook": ["re-*reading*", "3 times…"],
        "illusion": ["an *illusion*"],
        "test": ["*test* yourself"],
        "data0": ["1 week later"],
        "end": ["close your notes", "*recite*"],
    }
    SOURCES = ["Roediger & Karpicke, \"Test-enhanced learning\", Psychological Science 17, 249–255 (2006)",
               "Washington University in St. Louis (2006): 61% vs 40% remembered after one week",
               "Animation and voice made with AI tools"]

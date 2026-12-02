"""Scientists of the Islamic Golden Age: one short (9:16) per scientist.

    cd manim/scenes
    manim golden_age.py IbnAlHaytham
    manim golden_age.py AlKhwarizmi
    manim golden_age.py AlBiruni
    python ../tools/finish_video.py ../../videos/<date>_<name>_EN.mp4 --clips media/videos/golden_age/1920p30/<Scene>.mp4 \
        --srt media/videos/golden_age/1920p30/<Scene>.srt --fast --caption-size 0.06 \
        --watermark ../branding/watermark.png --wm-pos tl --wm-width 0.42
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from lecture_kit import LectureScene, label, rt, GOLD, RED_M, GREEN_M, BLUE_M

SAND = "#E6C79C"


def arabic(txt, size=60, color=GOLD):
    return MarkupText(txt, font="Tajawal", font_size=size, color=color, weight=BOLD)


def name_card(en, ar, dates, place):
    a = arabic(ar, 84)
    e = Text(en, font_size=58, weight=HEAVY, color=WHITE)
    d = Text(dates, font_size=34, color=GREY_A)
    p = Text(place, font_size=30, color=GREY_B)
    orn = VGroup(Line(LEFT * 2.2, LEFT * 0.4, stroke_color=GOLD, stroke_width=3), Star(8, outer_radius=0.18, inner_radius=0.08, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                 Line(RIGHT * 0.4, RIGHT * 2.2, stroke_color=GOLD, stroke_width=3)).arrange(RIGHT, buff=0.15)
    g = VGroup(a, orn, e, d, p).arrange(DOWN, buff=0.3)
    for m in g:
        if m.width > 8.2:
            m.scale_to_fit_width(8.2)
    return g


def series_tag():
    return Text("SCIENTISTS OF THE GOLDEN AGE", font_size=26, weight=BOLD, color=GOLD).move_to(UP * 6.55)


def book(title_ar=None, color="#7E5109"):
    cover = RoundedRectangle(width=2.0, height=2.6, corner_radius=0.08, fill_color=color, fill_opacity=1, stroke_color=GOLD, stroke_width=3)
    spine = Rectangle(width=0.2, height=2.6, fill_color="#5D3A06", fill_opacity=1, stroke_width=0).next_to(cover, LEFT, buff=0)
    orn = Star(8, outer_radius=0.45, inner_radius=0.2, stroke_color=GOLD, stroke_width=3).move_to(cover.get_center() + UP * 0.3)
    g = VGroup(spine, cover, orn)
    if title_ar:
        g.add(arabic(title_ar, 30).scale_to_fit_width(1.6).move_to(cover.get_center() + DOWN * 0.7))
    return g


class GoldenShort(LectureScene):
    PORTRAIT = True
    CAP_LEN = 34


# ====================================================================================================================
class IbnAlHaytham(GoldenShort):
    N = {
        "n1": "Around a thousand years ago, in Cairo, a scholar named Ibn al-Haytham asked a simple question: how do we see?",
        "n2": "He was born around nine sixty-five in Basra, in today's Iraq, and later worked in Cairo. At the time, many "
              "thinkers believed that our eyes send out rays, which touch the objects we look at.",
        "n3": "Ibn al-Haytham argued the opposite: light travels from objects into the eye. And he didn't just argue. He tested it.",
        "n4": "In a darkened room with a tiny hole in one wall, light from outside forms an upside-down image on the "
              "opposite wall: a camera obscura. By moving lamps and screens, he showed that light travels in straight lines.",
        "n5": "His Book of Optics, written between about ten eleven and ten twenty-one, insisted that ideas must be checked "
              "by careful experiments and measurements. That's the heart of the scientific method.",
        "n6": "Translated into Latin, his work shaped European science for centuries, influencing thinkers like Roger Bacon "
              "and Johannes Kepler. In twenty fifteen, UNESCO celebrated a thousand years of his optics. "
              "This is The Science Lantern.",
    }
    CAPS = {"n2": "Born c. 965 in Basra (Iraq), worked in Cairo. Many then believed the eyes send out rays.",
            "n5": "His Book of Optics (c. 1011–1021) insisted on testing ideas by experiment: the heart of the scientific method.",
            "n6": "Translated into Latin, it influenced Roger Bacon and Kepler. UNESCO marked 1,000 years of his optics in 2015."}
    SOURCES = [
        "A. I. Sabra (trans.), The Optics of Ibn al-Haytham, Books I–III (Warburg Institute, 1989)",
        "D. C. Lindberg, Theories of Vision from al-Kindi to Kepler (Univ. of Chicago Press, 1976)",
        "J. Al-Khalili, Pathfinders: The Golden Age of Arabic Science (Allen Lane, 2010)",
        "UNESCO, International Year of Light 2015: '1001 Inventions and the World of Ibn al-Haytham'",
    ]

    def construct(self):
        self.setup_lecture()
        tag = series_tag()
        card = name_card("Ibn al-Haytham", "ابن الهيثم", "c. 965 – c. 1040", "Basra → Cairo").move_to(UP * 2.2)
        q = Text("How do we see?", font_size=62, weight=HEAVY, color=GOLD).move_to(DOWN * 2.6)
        with self.say("n1") as t:
            self.play(FadeIn(tag), FadeIn(card[0], scale=1.2), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in card[1:]], lag_ratio=0.25), run_time=1.4)
            self.wait(rt(t.duration * 0.6 - 2.4, 0))
            self.play(Write(q), run_time=1.0)

        # map: Basra -> Cairo
        cairo, basra = np.array([-2.4, 2.6, 0]), np.array([2.6, 3.4, 0])
        nile = VMobject(stroke_color=BLUE_M, stroke_width=5).set_points_smoothly([[-2.6, 0.6, 0], [-2.3, 1.6, 0], [-2.5, 2.6, 0], [-2.2, 3.6, 0]])
        tigris = VMobject(stroke_color=BLUE_M, stroke_width=5).set_points_smoothly([[1.2, 5.2, 0], [1.9, 4.3, 0], [2.6, 3.4, 0], [3.0, 2.8, 0]])
        pins = VGroup(*[VGroup(Dot(p, radius=0.14, color=GOLD), label(n, 30, WHITE, BOLD).next_to(p, d, buff=0.2))
                        for p, n, d in ((cairo, "Cairo", LEFT), (basra, "Basra", RIGHT))])
        trip = CurvedArrow(basra + LEFT * 0.2, cairo + RIGHT * 0.2, angle=0.5, color=GOLD, stroke_width=5)
        eye_c = np.array([-1.6, -2.4, 0])

        def eye(c):
            return VGroup(Ellipse(width=1.4, height=0.8, stroke_color=WHITE, stroke_width=4).move_to(c),
                          Circle(0.25, fill_color="#5D6D7E", fill_opacity=1, stroke_width=0).move_to(c + RIGHT * 0.15),
                          Dot(c + RIGHT * 0.15, radius=0.1, color=BLACK))

        tree = VGroup(Rectangle(width=0.25, height=0.8, fill_color="#6E2C00", fill_opacity=1, stroke_width=0),
                      Circle(0.6, fill_color=GREEN_M, fill_opacity=1, stroke_width=0).shift(UP * 0.7)).move_to(eye_c + RIGHT * 4.0 + UP * 0.2)
        e1 = eye(eye_c)
        rays_out = VGroup(*[Arrow(eye_c + RIGHT * 0.5, tree.get_center() + UP * y, buff=0.1, color=RED_M, stroke_width=4) for y in (0.5, 0, -0.4)])
        old_l = label("old idea: the eye sends out rays", 30, RED_M, BOLD).move_to(eye_c + UP * 1.7 + RIGHT * 1.5)
        with self.say("n2") as t:
            self.play(FadeOut(VGroup(card, q)), run_time=0.6)
            self.play(Create(nile), Create(tigris), FadeIn(pins), run_time=1.0)
            self.play(Create(trip), run_time=1.0)
            self.wait(rt(t.duration * 0.4 - 2.6, 0))
            self.play(FadeIn(e1), FadeIn(tree), run_time=0.6)
            self.play(LaggedStart(*[GrowArrow(r) for r in rays_out], lag_ratio=0.2), FadeIn(old_l), run_time=1.0)

        rays_in = VGroup(*[Arrow(tree.get_center() + UP * y, eye_c + RIGHT * 0.5, buff=0.1, color=GREEN_M, stroke_width=4) for y in (0.5, 0, -0.4)])
        x_old = Cross(rays_out, stroke_color=RED_M, stroke_width=6)
        new_l = label("Ibn al-Haytham: light enters the eye", 30, GREEN_M, BOLD).move_to(eye_c + DOWN * 1.5 + RIGHT * 1.5)
        tested = Text("…and he tested it.", font_size=46, weight=HEAVY, color=GOLD).move_to(DOWN * 4.6)
        with self.say("n3") as t:
            self.play(Create(x_old), run_time=0.6)
            self.play(FadeOut(rays_out), FadeOut(x_old), LaggedStart(*[GrowArrow(r) for r in rays_in], lag_ratio=0.2), FadeIn(new_l), run_time=1.2)
            self.wait(rt(t.duration * 0.6 - 1.8, 0))
            self.play(FadeIn(tested, shift=UP * 0.2), run_time=0.8)

        # camera obscura
        room = Rectangle(width=4.6, height=4.2, fill_color="#111318", fill_opacity=1, stroke_color=GREY_B, stroke_width=5).move_to(RIGHT * 1.6 + DOWN * 0.2)
        hole = room.get_left() + UP * 0.2
        gap = Line(hole + UP * 0.08, hole + DOWN * 0.08, stroke_color="#0E1117", stroke_width=10)
        candle_base = room.get_left() + LEFT * 2.2 + DOWN * 1.0
        candle = VGroup(Rectangle(width=0.35, height=1.2, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(candle_base + UP * 0.6),
                        Ellipse(width=0.25, height=0.5, fill_color="#F5B041", fill_opacity=1, stroke_width=0).move_to(candle_base + UP * 1.45))
        top_pt, bot_pt = candle_base + UP * 1.6, candle_base
        wall_x = room.get_right()[0] - 0.05

        def through(p):
            d = hole - p
            t_ = (wall_x - hole[0]) / d[0]
            return hole + d * t_

        img_top, img_bot = through(top_pt), through(bot_pt)
        image = candle.copy().scale(abs(img_top[1] - img_bot[1]) / 1.6).rotate(PI).move_to((img_top + img_bot) / 2 + LEFT * 0.25).set_opacity(0.85)
        rays_c = VGroup(Line(top_pt, img_top, stroke_color=GOLD, stroke_width=3), Line(bot_pt, img_bot, stroke_color=GOLD, stroke_width=3))
        co_l = VGroup(label("camera obscura", 36, GOLD, BOLD), label("light travels in straight lines", 28, WHITE)).arrange(DOWN, buff=0.15).move_to(UP * 3.6)
        flip_l = label("image: upside down", 26, GREY_A).next_to(room, DOWN, buff=0.3).shift(RIGHT * 0.6)
        with self.say("n4") as t:
            self.play(FadeOut(VGroup(nile, tigris, pins, trip, e1, tree, rays_in, old_l, new_l, tested)), run_time=0.6)
            self.play(FadeIn(room), FadeIn(gap), FadeIn(candle), FadeIn(co_l[0]), run_time=1.0)
            self.play(Create(rays_c), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(image), FadeIn(flip_l), run_time=1.0)
            self.wait(rt(t.duration * 0.2, 0))
            self.play(FadeIn(co_l[1]), run_time=0.8)

        # method cycle
        steps = ["observe", "hypothesis", "experiment", "conclude"]
        cyc_c = DOWN * 0.4
        nodes = VGroup()
        for i, s in enumerate(steps):
            a = PI / 2 - i * PI / 2
            p = cyc_c + 2.3 * np.array([np.cos(a), np.sin(a), 0])
            nodes.add(VGroup(RoundedRectangle(width=3.0, height=0.9, corner_radius=0.2, fill_color="#1A1F29", fill_opacity=1, stroke_color=GOLD, stroke_width=3).move_to(p),
                             label(s, 30, WHITE, BOLD).move_to(p)))
        arrows = VGroup(*[CurvedArrow(nodes[i][0].get_center() + (nodes[(i + 1) % 4][0].get_center() - nodes[i][0].get_center()) * 0.32,
                                      nodes[(i + 1) % 4][0].get_center() - (nodes[(i + 1) % 4][0].get_center() - nodes[i][0].get_center()) * 0.32,
                                      angle=-PI / 4, color=GOLD, stroke_width=4) for i in range(4)])
        bk = book("كتاب المناظر").scale(0.85).move_to(UP * 4.2)
        bk_l = label("Book of Optics, c. 1011–1021", 28, GREY_A).next_to(bk, DOWN, buff=0.2)
        meth = label("the scientific method", 38, GOLD, BOLD).move_to(DOWN * 4.0)
        with self.say("n5") as t:
            self.play(FadeOut(VGroup(room, gap, candle, image, rays_c, co_l, flip_l)), run_time=0.6)
            self.play(FadeIn(bk, shift=DOWN * 0.2), FadeIn(bk_l), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.3), run_time=rt(t.duration * 0.35))
            self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.25), run_time=1.2)
            self.play(FadeIn(meth), run_time=0.8)

        chain = VGroup(VGroup(book("كتاب المناظر").scale(0.55), label("Arabic, c. 1021", 24, GREY_A)).arrange(DOWN, buff=0.15),
                       VGroup(book(color="#4A235A").scale(0.55), label("Latin: De aspectibus", 24, GREY_A)).arrange(DOWN, buff=0.15)).arrange(RIGHT, buff=1.4).move_to(UP * 2.6)
        ch_ar = Arrow(chain[0].get_right(), chain[1].get_left(), buff=0.2, color=GOLD, stroke_width=5)
        names = VGroup(label("Roger Bacon", 32, WHITE, BOLD), label("Johannes Kepler", 32, WHITE, BOLD)).arrange(DOWN, buff=0.3).move_to(DOWN * 0.6)
        unesco = VGroup(label("UNESCO 2015", 40, GOLD, BOLD), label("1,000 years of his optics", 28, GREY_A)).arrange(DOWN, buff=0.12).move_to(DOWN * 3.4)
        with self.say("n6") as t:
            self.play(FadeOut(VGroup(bk, bk_l, nodes, arrows, meth)), run_time=0.6)
            self.play(FadeIn(chain[0]), run_time=0.6)
            self.play(GrowArrow(ch_ar), FadeIn(chain[1]), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in names], lag_ratio=0.4), run_time=rt(t.duration * 0.25))
            self.wait(rt(t.duration * 0.2, 0))
            self.play(FadeIn(unesco, scale=1.2), run_time=1.0)
        self.outro(hold=6.0)


# ====================================================================================================================
class AlKhwarizmi(GoldenShort):
    N = {
        "n1": "Every time you use an app, you rely on an idea named after a ninth-century scholar from Baghdad. His name was al-Khwarizmi.",
        "n2": "Muhammad ibn Musa al-Khwarizmi worked around eight twenty at the House of Wisdom in Baghdad, a great center "
              "of learning under the Caliph al-Ma'mun.",
        "n3": "He wrote a book on solving equations using two operations: al-jabr, meaning restoring, and al-muqabala, "
              "meaning balancing. From al-jabr, we get the word algebra.",
        "n4": "Here's one of his own examples: a square and ten of its roots make thirty-nine. Today we'd write x squared "
              "plus ten x equals thirty-nine. He solved it with geometry. Split the ten x into two rectangles, and complete "
              "the square by adding twenty-five. The big square is now sixty-four, so its side is eight, and x is three.",
        "n5": "He also wrote about the Indian number system, with place value and zero. When that book was translated into "
              "Latin, his name became Algoritmi, and that's where the word algorithm comes from.",
        "n6": "Algebra and algorithms: two foundations of modern science and computing, both tracing back to one scholar "
              "in Baghdad. This is The Science Lantern.",
    }
    CAPS = {"n2": "He worked around 820 at the House of Wisdom in Baghdad, under Caliph al-Ma'mun.",
            "n4": "His example: x² + 10x = 39. Split 10x into two rectangles, add 25: (x + 5)² = 64, so x + 5 = 8 and x = 3."}
    SOURCES = [
        "al-Khwarizmi, al-Kitab al-mukhtasar fi hisab al-jabr wa-l-muqabala (c. 820)",
        "R. Rashed (ed., trans.), Al-Khwarizmi: The Beginnings of Algebra (Saqi Books, 2009)",
        "J. J. O'Connor & E. F. Robertson, 'Al-Khwarizmi', MacTutor History of Mathematics (Univ. of St Andrews)",
        "J. Al-Khalili, Pathfinders: The Golden Age of Arabic Science (Allen Lane, 2010)",
    ]

    def construct(self):
        self.setup_lecture()
        tag = series_tag()
        card = name_card("al-Khwarizmi", "الخوارزمي", "c. 780 – c. 850", "Baghdad, House of Wisdom").move_to(UP * 2.4)
        phone = VGroup(RoundedRectangle(width=1.8, height=3.2, corner_radius=0.25, stroke_color=GREY_B, stroke_width=4),
                       *[RoundedRectangle(width=0.42, height=0.42, corner_radius=0.08, fill_color=c, fill_opacity=0.9, stroke_width=0)
                         for c in (BLUE_M, GOLD, GREEN_M, RED_M, GREY_B, BLUE_M)]).move_to(DOWN * 3.0)
        for i, ic in enumerate(phone[1:]):
            ic.move_to(phone[0].get_center() + np.array([(-0.5 + (i % 3) * 0.5), 0.6 - (i // 3) * 0.6, 0]))
        with self.say("n1") as t:
            self.play(FadeIn(tag), FadeIn(phone), run_time=0.8)
            self.wait(rt(t.duration * 0.55 - 0.8, 0))
            self.play(FadeIn(card[0], scale=1.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in card[1:]], lag_ratio=0.25), run_time=rt(t.duration * 0.3))

        # House of Wisdom
        arches = VGroup()
        for i in range(5):
            x = -3.2 + i * 1.6
            arches.add(VGroup(Line([x - 0.6, -1.2, 0], [x - 0.6, 0.4, 0]), Line([x + 0.6, -1.2, 0], [x + 0.6, 0.4, 0]),
                              Arc(radius=0.6, start_angle=0, angle=PI, arc_center=[x, 0.4, 0])).set_stroke(SAND, 5))
        roof = VGroup(Line([-4.0, 1.4, 0], [4.0, 1.4, 0], stroke_color=SAND, stroke_width=6), Line([-4.0, -1.2, 0], [4.0, -1.2, 0], stroke_color=SAND, stroke_width=6))
        dome = Arc(radius=1.2, start_angle=0, angle=PI, arc_center=[0, 1.4, 0], stroke_color=SAND, stroke_width=6)
        how = VGroup(arches, roof, dome).move_to(UP * 0.6)
        how_l = VGroup(label("House of Wisdom", 40, GOLD, BOLD), arabic("بيت الحكمة", 46, GREY_A), label("Baghdad, c. 820 · Caliph al-Ma'mun", 26, GREY_B)).arrange(DOWN, buff=0.18).move_to(DOWN * 2.6)
        with self.say("n2") as t:
            self.play(FadeOut(VGroup(card, phone)), run_time=0.6)
            self.play(Create(how), run_time=rt(t.duration * 0.45))
            self.play(FadeIn(how_l), run_time=1.0)

        # al-jabr -> algebra
        bk = book("الجبر").move_to(UP * 3.8)
        ops = VGroup(VGroup(arabic("الجبر", 64), label("al-jabr = restoring", 28, WHITE, BOLD)).arrange(DOWN, buff=0.15),
                     VGroup(arabic("المقابلة", 64), label("al-muqabala = balancing", 28, WHITE, BOLD)).arrange(DOWN, buff=0.15)).arrange(DOWN, buff=0.6).move_to(UP * 0.4)
        word = VGroup(arabic("الجبر", 70), Arrow(LEFT, RIGHT, color=GOLD, stroke_width=6), Text("algebra", font_size=64, weight=HEAVY, color=WHITE)).arrange(RIGHT, buff=0.4).move_to(DOWN * 3.2)
        with self.say("n3") as t:
            self.play(FadeOut(VGroup(how, how_l)), run_time=0.6)
            self.play(FadeIn(bk, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(ops[0]), run_time=rt(t.duration * 0.2))
            self.play(FadeIn(ops[1]), run_time=rt(t.duration * 0.2))
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeIn(word, shift=UP * 0.2), run_time=1.0)

        # completing the square: x^2 + 10x = 39
        eq = MathTex("x^2", "+", "10x", "=", "39", font_size=80).move_to(UP * 5.0)
        old = label("“a square and ten roots equal thirty-nine”", 26, GREY_A).next_to(eq, DOWN, buff=0.25)
        u = 0.5
        X, F = 3 * u, 5 * u
        o = np.array([-2.0, 2.3, 0])
        sq = Square(X, fill_color=BLUE_M, fill_opacity=0.7, stroke_color=WHITE, stroke_width=3).move_to(o + np.array([X / 2, -X / 2, 0]))
        r1 = Rectangle(width=F, height=X, fill_color=GREEN_M, fill_opacity=0.6, stroke_color=WHITE, stroke_width=3).move_to(o + np.array([X + F / 2, -X / 2, 0]))
        r2 = Rectangle(width=X, height=F, fill_color=GREEN_M, fill_opacity=0.6, stroke_color=WHITE, stroke_width=3).move_to(o + np.array([X / 2, -X - F / 2, 0]))
        corner = Square(F, fill_color=GOLD, fill_opacity=0.75, stroke_color=WHITE, stroke_width=3).move_to(o + np.array([X + F / 2, -X - F / 2, 0]))
        tx = VGroup(MathTex("x^2", font_size=40).move_to(sq), MathTex("5x", font_size=40).move_to(r1), MathTex("5x", font_size=40).move_to(r2), MathTex("25", font_size=40, color=BLACK).move_to(corner))
        side = BraceBetweenPoints(o + DOWN * (X + F), o, direction=LEFT)
        side_l = MathTex("x+5", font_size=40).next_to(side, LEFT, buff=0.1)
        steps = VGroup(MathTex(r"x^2 + 10x + 25 = 39 + 25", font_size=46), MathTex(r"(x+5)^2 = 64", font_size=52),
                       MathTex(r"x + 5 = 8", font_size=52), MathTex(r"x = 3", font_size=72, color=GOLD)).arrange(DOWN, buff=0.3).move_to(DOWN * 3.55)
        with self.say("n4") as t:
            self.play(FadeOut(VGroup(bk, ops, word)), run_time=0.6)
            self.play(Write(eq), FadeIn(old), run_time=1.4)
            self.wait(rt(t.duration * 0.2 - 2.0, 0))
            self.play(FadeIn(sq), FadeIn(tx[0]), run_time=0.7)
            self.play(FadeIn(r1), FadeIn(r2), FadeIn(tx[1]), FadeIn(tx[2]), run_time=rt(t.duration * 0.12))
            self.play(FadeIn(corner, scale=0.5), FadeIn(tx[3]), FadeIn(steps[0]), run_time=rt(t.duration * 0.12))
            self.play(GrowFromCenter(side), FadeIn(side_l), FadeIn(steps[1]), run_time=rt(t.duration * 0.12))
            self.play(FadeIn(steps[2]), run_time=rt(t.duration * 0.1))
            self.play(FadeIn(steps[3], scale=1.3), run_time=1.0)

        # algorithm
        lat = VGroup(book(color="#4A235A").scale(0.7), Text("Algoritmi de numero Indorum", font_size=30, slant=ITALIC, color=GREY_A)).arrange(DOWN, buff=0.2).move_to(UP * 3.6)
        chain = VGroup(arabic("الخوارزمي", 60), Arrow(UP, DOWN, color=GOLD, stroke_width=6), Text("Algoritmi", font_size=54, weight=BOLD, color=WHITE),
                       Arrow(UP, DOWN, color=GOLD, stroke_width=6), Text("algorithm", font_size=64, weight=HEAVY, color=GOLD)).arrange(DOWN, buff=0.2).move_to(DOWN * 0.9)
        nums = VGroup(Text("MMXXVI", font_size=40, color=GREY_B), Text("vs", font_size=30, color=GREY_B), Text("2026", font_size=48, weight=BOLD, color=WHITE)).arrange(RIGHT, buff=0.4).move_to(DOWN * 4.95)
        with self.say("n5") as t:
            self.play(FadeOut(VGroup(eq, old, sq, r1, r2, corner, tx, side, side_l, steps)), run_time=0.6)
            self.play(FadeIn(lat), FadeIn(nums), run_time=1.0)
            self.wait(rt(t.duration * 0.35 - 1.6, 0))
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in chain], lag_ratio=0.35), run_time=rt(t.duration * 0.45))

        final = VGroup(Text("algebra", font_size=70, weight=HEAVY, color=WHITE), Text("+", font_size=60, color=GOLD),
                       Text("algorithms", font_size=70, weight=HEAVY, color=WHITE)).arrange(DOWN, buff=0.3).move_to(UP * 1.2)
        fin2 = VGroup(arabic("الخوارزمي", 54), label("Baghdad, 9th century", 28, GREY_A)).arrange(DOWN, buff=0.15).move_to(DOWN * 2.6)
        with self.say("n6") as t:
            self.play(FadeOut(VGroup(lat, chain, nums)), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(f, scale=1.2) for f in final], lag_ratio=0.3), run_time=rt(t.duration * 0.4))
            self.play(FadeIn(fin2), run_time=1.0)
        self.outro(hold=6.0)


# ====================================================================================================================
class AlBiruni(GoldenShort):
    N = {
        "n1": "About a thousand years ago, a scholar measured the size of the Earth without traveling across it. His name was al-Biruni.",
        "n2": "Abu Rayhan al-Biruni was born in nine seventy-three in Khwarazm, in today's Uzbekistan. He wrote more than a "
              "hundred works, on astronomy, mathematics, geography, minerals, and the history of India.",
        "n3": "Earlier astronomers measured Earth by comparing two distant cities. Al-Biruni found a smarter way, using a single mountain.",
        "n4": "First, he measured the mountain's height, using angles sighted from two points on the plain below.",
        "n5": "Then he climbed to the top, and measured how far the horizon dipped below the horizontal. Because the line "
              "of sight just grazes the round Earth, it meets the radius at a right angle, and simple trigonometry gives "
              "the radius.",
        "n6": "His result was about six thousand three hundred and forty kilometers. The modern value is about six thousand "
              "three hundred and seventy. He was off by less than one percent. This is The Science Lantern.",
    }
    CAPS = {"n2": "Born 973 in Khwarazm (today's Uzbekistan). He wrote 100+ works: astronomy, math, geography, minerals, India.",
            "n5": "From the summit, he measured the dip of the horizon. The sight line touches Earth at a right angle → trigonometry gives R.",
            "n6": "His result: ≈ 6,340 km. Modern value: ≈ 6,371 km. Off by less than 1%."}
    SOURCES = [
        "al-Biruni, Kitab Tahdid Nihayat al-Amakin, trans. J. Ali: The Determination of the Coordinates of Positions for the "
        "Correction of Distances between Cities (American Univ. of Beirut, 1967)",
        "J. J. O'Connor & E. F. Robertson, 'Abu Arrayhan Muhammad ibn Ahmad al-Biruni', MacTutor History of Mathematics",
        "J. Al-Khalili, Pathfinders: The Golden Age of Arabic Science (Allen Lane, 2010)",
        "NASA Goddard Space Flight Center, Earth Fact Sheet: mean radius 6,371 km",
    ]

    def construct(self):
        self.setup_lecture()
        tag = series_tag()
        card = name_card("al-Biruni", "البيروني", "973 – c. 1050", "Khwarazm (today's Uzbekistan)").move_to(UP * 2.2)
        hook = VGroup(label("measuring the Earth", 44, GOLD, BOLD), label("from one mountain", 44, GOLD, BOLD)).arrange(DOWN, buff=0.12).move_to(DOWN * 2.8)
        with self.say("n1") as t:
            self.play(FadeIn(tag), FadeIn(hook), run_time=1.0)
            self.wait(rt(t.duration * 0.45 - 1.0, 0))
            self.play(FadeIn(card[0], scale=1.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in card[1:]], lag_ratio=0.25), run_time=rt(t.duration * 0.35))

        topics = VGroup(*[label(s, 34, WHITE, BOLD) for s in ("astronomy", "mathematics", "geography", "minerals", "history of India")]).arrange(DOWN, buff=0.35).move_to(DOWN * 0.2)
        works = label("100+ works", 50, GOLD, BOLD).move_to(UP * 3.6)
        with self.say("n2") as t:
            self.play(FadeOut(VGroup(card, hook)), FadeIn(works), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(tp, shift=RIGHT * 0.2) for tp in topics], lag_ratio=0.3), run_time=rt(t.duration * 0.6))

        # old way vs new way
        gc, gr = np.array([0, -2.0, 0]), 2.6
        earth = Circle(gr, fill_color="#1F618D", fill_opacity=1, stroke_color="#AED6F1", stroke_width=3).move_to(gc)
        a1, a2 = 70 * DEGREES, 110 * DEGREES
        c1, c2 = gc + gr * np.array([np.cos(a1), np.sin(a1), 0]), gc + gr * np.array([np.cos(a2), np.sin(a2), 0])
        cities = VGroup(Dot(c1, color=GOLD), Dot(c2, color=GOLD), ArcBetweenPoints(c1, c2, angle=40 * DEGREES, color=GOLD, stroke_width=5))
        old_l = label("before: two distant cities", 32, GREY_A, BOLD).move_to(UP * 3.4)
        mtn = Triangle(fill_color="#7E5109", fill_opacity=1, stroke_width=0).scale(0.5).move_to(gc + UP * (gr + 0.3))
        new_l = label("al-Biruni: one mountain", 38, GOLD, BOLD).move_to(UP * 3.4)
        with self.say("n3") as t:
            self.play(FadeOut(VGroup(works, topics)), run_time=0.6)
            self.play(FadeIn(earth), FadeIn(cities), FadeIn(old_l), run_time=1.0)
            self.wait(rt(t.duration * 0.4 - 1.6, 0))
            self.play(FadeOut(cities), Transform(old_l, new_l), GrowFromEdge(mtn, DOWN), run_time=1.0)

        # step 1: height by triangulation (flat close-up)
        base_y = -1.0
        plain = Line([-4.2, base_y, 0], [4.2, base_y, 0], stroke_color=GREEN_M, stroke_width=5)
        peak = np.array([2.2, base_y + 3.4, 0])
        mountain = Polygon([0.2, base_y, 0], peak, [4.2, base_y, 0], fill_color="#7E5109", fill_opacity=1, stroke_width=0)
        A, B = np.array([-3.4, base_y, 0]), np.array([-1.4, base_y, 0])
        sights = VGroup(Line(A, peak, stroke_color=GOLD, stroke_width=3), Line(B, peak, stroke_color=GOLD, stroke_width=3))
        angA = Angle(Line(A, A + RIGHT), Line(A, peak), radius=0.7, color=GOLD)
        angB = Angle(Line(B, B + RIGHT), Line(B, peak), radius=0.7, color=GOLD)
        obsr = VGroup(Dot(A, color=WHITE), Dot(B, color=WHITE), label("A", 28, WHITE, BOLD).next_to(A, DOWN, buff=0.15), label("B", 28, WHITE, BOLD).next_to(B, DOWN, buff=0.15))
        hbr = DashedLine(peak, [peak[0], base_y, 0], color=WHITE, dash_length=0.12)
        h_l = MathTex("h", font_size=48).next_to(hbr, RIGHT, buff=0.12)
        s1 = label("step 1: height from two angles", 34, GOLD, BOLD).move_to(UP * 4.2)
        with self.say("n4") as t:
            self.play(FadeOut(VGroup(earth, mtn, old_l)), run_time=0.6)
            self.play(Create(plain), FadeIn(mountain), FadeIn(s1), run_time=0.8)
            self.play(FadeIn(obsr), Create(sights), run_time=rt(t.duration * 0.3))
            self.play(Create(angA), Create(angB), Create(hbr), FadeIn(h_l), run_time=rt(t.duration * 0.3))

        # step 2: dip of the horizon
        oc, R = np.array([0, -2.5, 0]), 2.3
        circ = Circle(R, fill_color="#1F618D", fill_opacity=1, stroke_color="#AED6F1", stroke_width=3).move_to(oc)
        Hh = 1.5  # exaggerated mountain height
        top = oc + UP * (R + Hh)
        cos_t = R / (R + Hh)
        theta = np.arccos(cos_t)
        T = oc + R * np.array([np.sin(theta), np.cos(theta), 0])
        mtn2 = Polygon(oc + R * np.array([-0.18, 0.984, 0]), top, oc + R * np.array([0.18, 0.984, 0]), fill_color="#7E5109", fill_opacity=1, stroke_width=0)
        horiz = DashedLine(top, top + RIGHT * 3.6, color=WHITE, dash_length=0.12)
        sight = Line(top, T + (T - top) * 0.35, stroke_color=GOLD, stroke_width=5)
        dip = Angle(Line(top, top + RIGHT), Line(top, T), radius=1.1, color=GOLD, other_angle=True)
        dip_l = MathTex(r"\theta", font_size=46, color=GOLD).move_to(top + 1.45 * np.array([np.cos(-theta / 2), np.sin(-theta / 2), 0]))
        r1 = Line(oc, T, stroke_color=WHITE, stroke_width=3)
        r2 = Line(oc, top, stroke_color=WHITE, stroke_width=3)
        ra = RightAngle(Line(T, oc), Line(T, top), length=0.25, color=WHITE)
        R_l = MathTex("R", font_size=44).next_to(r1.get_center(), RIGHT, buff=0.1)
        h2_l = MathTex("h", font_size=44).next_to(oc + UP * (R + Hh / 2), LEFT, buff=0.15)
        s2 = label("step 2: the dip of the horizon", 34, GOLD, BOLD).move_to(UP * 5.4)
        form = VGroup(MathTex(r"\cos\theta = \frac{R}{R+h}", font_size=50), MathTex(r"R = \frac{h\cos\theta}{1-\cos\theta}", font_size=56, color=GOLD)).arrange(DOWN, buff=0.3).move_to(UP * 3.6)
        with self.say("n5") as t:
            self.play(FadeOut(VGroup(plain, mountain, sights, angA, angB, obsr, hbr, h_l, s1)), run_time=0.6)
            self.play(FadeIn(circ), FadeIn(mtn2), FadeIn(s2), run_time=0.8)
            self.play(Create(horiz), Create(sight), run_time=1.0)
            self.play(Create(dip), FadeIn(dip_l), run_time=0.8)
            self.wait(rt(t.duration * 0.2, 0))
            self.play(Create(r1), Create(r2), Create(ra), FadeIn(R_l), FadeIn(h2_l), run_time=1.2)
            self.play(Write(form[0]), run_time=1.0)
            self.play(Write(form[1]), run_time=1.2)

        res = VGroup(VGroup(label("al-Biruni (c. 1025)", 32, GREY_A), label("≈ 6,340 km", 66, GOLD, BOLD)).arrange(DOWN, buff=0.15),
                     VGroup(label("modern value", 32, GREY_A), label("≈ 6,371 km", 66, WHITE, BOLD)).arrange(DOWN, buff=0.15),
                     label("off by less than 1%", 44, GREEN_M, BOLD)).arrange(DOWN, buff=0.7).move_to(UP * 0.4)
        with self.say("n6") as t:
            self.play(FadeOut(VGroup(circ, mtn2, s2, horiz, sight, dip, dip_l, r1, r2, ra, R_l, h2_l, form)), run_time=0.6)
            self.play(FadeIn(res[0], shift=UP * 0.2), run_time=rt(t.duration * 0.25))
            self.play(FadeIn(res[1], shift=UP * 0.2), run_time=rt(t.duration * 0.25))
            self.play(FadeIn(res[2], scale=1.2), run_time=1.0)
        self.outro(hold=6.0)

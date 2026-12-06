"""French Shorts, batch 1 (soda physics, the style of the Coke + Mentos Short). Halal audio: voice + natural sound
effects, no music. Voice: Edge fr-FR-DeniseNeural (free).

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_fr01.py ShortFrCocaFlotte
    manim --config_file ../scenes/manim.cfg shorts_fr01.py ShortFrSodaTiede
    manim --config_file ../scenes/manim.cfg shorts_fr01.py ShortFrRaisinsDansent

Facts (checked):
  Coca-Cola original (EU): 10.6 g sugar / 100 mL -> 35 g per 33 cL can (~7 sugar cubes of 5 g);
  a 10.6 % w/v sucrose solution has density ~1.04 g/mL. Zero: sweeteners weigh well under 1 g per can.
  CO2 solubility in water at 1 atm: ~2.8 g/L at 5 C vs ~1.45 g/L at 25 C -> almost 2x (Carroll et al. 1991).
  Dancing raisins: raisin denser than soda; CO2 bubbles nucleate on its wrinkled skin, lift it, pop at the surface.
"""
from youth_kit import *
from edge_service import EdgeTTSService
from shorts_youth01 import bottle

WATER = "#2E86C1"
GREEN_ = "#2ED573"


class FrShort(YouthShort):
    def T(self, s, size=60, color=WHITE, weight=HEAVY):
        return self.fit(super().T(s, size, color, weight), 8.4)

    CAP_LEN = 28

    def setup_lecture(self):
        super().setup_lecture()
        self.set_speech_service(EdgeTTSService(voice="fr-FR-DeniseNeural", rate="+6%"))

    def follow(self, pos=DOWN * 3.9):
        return self.chip("Abonne-toi pour plus de science !", SUN, BLACK, 33, pos)


def can(color, label, h=2.6):
    w = h * 0.52
    body = RoundedRectangle(width=w, height=h, corner_radius=0.18, fill_color=color, fill_opacity=1,
                            stroke_color=WHITE, stroke_width=3)
    top = Rectangle(width=w * 0.86, height=0.12, fill_color=GREY_B, fill_opacity=1, stroke_width=0).next_to(body, UP, buff=0)
    band = Rectangle(width=w, height=h * 0.22, fill_color=WHITE, fill_opacity=0.92, stroke_width=0).move_to(body)
    t = Text(label, font="Inter", weight=HEAVY, font_size=26, color=color).move_to(band)
    if t.width > w * 0.9:
        t.scale_to_fit_width(w * 0.9)
    return VGroup(body, top, band, t)


class ShortFrCocaFlotte(FrShort):
    ACCENT = HOT
    N = {
        "hook": "Deux canettes dans l'eau. Le Coca normal coule… et le Coca zéro flotte ! Pourquoi ?",
        "sucre": "La différence, c'est le sucre. Une canette de trente-trois centilitres de Coca normal en contient "
                 "environ trente-cinq grammes. À peu près sept morceaux de sucre !",
        "dense": "Ce sucre dissous rend la boisson plus dense que l'eau : environ un virgule zéro quatre gramme par "
                 "millilitre. La canette est un peu plus lourde que l'eau qu'elle déplace : elle coule.",
        "zero": "Dans le zéro, les édulcorants pèsent moins d'un gramme. Avec la petite bulle de gaz en haut de la "
                "canette, l'ensemble est un peu plus léger que l'eau : elle flotte.",
        "end": "C'est la poussée d'Archimède, version soda. Essaie avec un saladier d'eau, et dis-moi si ça marche ! "
               "Abonne-toi pour plus de science.",
    }
    CAPS = {
        "sucre": "33 cL de Coca normal : environ 35 g de sucre (10,6 g / 100 mL), soit 7 morceaux.",
        "dense": "Boisson sucrée ≈ 1,04 g/mL, eau = 1,00 g/mL : la canette coule.",
    }
    SOURCES = [
        "Coca-Cola France, valeurs nutritionnelles : 10,6 g de sucres pour 100 mL",
        "Densité des solutions de saccharose : CRC Handbook of Chemistry and Physics, 97e éd. (2016)",
        "Poussée d'Archimède : un objet flotte si sa densité moyenne est inférieure à celle du liquide",
        "Résultat typique : il peut varier selon la canette. Emoji : Microsoft Fluent Emoji (MIT)",
    ]

    def construct(self):
        self.setup_lecture()
        tank = Rectangle(width=7.6, height=6.4, fill_color=WATER, fill_opacity=0.35, stroke_color=WHITE,
                         stroke_width=4).move_to(DOWN * 2.6)
        surf = tank.get_top()[1]
        with self.say("hook") as tr:
            self.play(FadeIn(tank), run_time=0.3)
            a = can("#D32F2F", "NORMAL").move_to(LEFT * 1.9 + UP * 3.4)
            b = can("#1C1C1C", "ZÉRO").move_to(RIGHT * 1.9 + UP * 3.4)
            self.add(a, b)
            self.sfx("water_splash", -8)
            self.play(a.animate.move_to(LEFT * 1.9 + DOWN * 4.3), b.animate.move_to(RIGHT * 1.9 + UP * (surf - 0.9)),
                      run_time=1.3, rate_func=rate_functions.ease_out_bounce)
            self.until(tr, 0.45)
            c1 = self.chip("COULE", HOT, WHITE, 44, LEFT * 1.9 + DOWN * 1.5)
            c2 = self.chip("FLOTTE", GREEN_, BLACK, 44, RIGHT * 1.9 + UP * (surf + 1.2))
            self.pop(c1, sound="pop_hard")
            self.until(tr, 0.62)
            self.pop(c2, sound="pop_long")
            self.until(tr, 0.85)
            q = self.emo("red_question_mark", 1.6).move_to(UP * 5.2)
            self.pop(q, sound="pop_bubble")
        self.wipe()

        with self.say("sucre") as tr:
            a = can("#D32F2F", "NORMAL", 3.4).move_to(LEFT * 2.2 + UP * 2.6)
            self.pop(a, sound="whoosh_air")
            g = self.T("≈ 35 g de sucre", 64, SUN)
            self.fit(g, 7.6).move_to(UP * 5.4)
            self.until(tr, 0.3)
            self.play(FadeIn(g, scale=1.4), run_time=0.3)
            self.sfx("pop_hard", -8)
            self.until(tr, 0.6)
            cubes = VGroup(*[Square(0.7, fill_color=WHITE, fill_opacity=1, stroke_color=GREY_B, stroke_width=3)
                             for _ in range(7)]).arrange_in_grid(2, 4, buff=0.2).move_to(DOWN * 1.6)
            self.sfx("pop_silly_cluster", -8)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in cubes], lag_ratio=0.12), run_time=1.0)
            self.pop(self.chip("7 morceaux !", SUN, BLACK, 46, DOWN * 3.9), sound=None)
        self.wipe()

        with self.say("dense") as tr:
            row = VGroup(self.T("eau", 50, SKY), self.T("1,00 g/mL", 64, WHITE)).arrange(RIGHT, buff=0.4).move_to(UP * 4.6)
            row2 = VGroup(self.T("soda sucré", 50, HOT), self.T("≈ 1,04 g/mL", 64, SUN)).arrange(RIGHT, buff=0.4).move_to(UP * 3.3)
            self.fit(row2)
            self.pop(row, sound="pop_bubble")
            self.until(tr, 0.25)
            self.pop(row2, sound="pop_hard")
            self.until(tr, 0.5)
            beam = Line(LEFT * 3, RIGHT * 3, stroke_width=10, color=WHITE).move_to(UP * 0.6)
            piv = Triangle(fill_color=GREY_B, fill_opacity=1, stroke_width=0).scale(0.4).next_to(beam, DOWN, buff=0)
            l = can("#D32F2F", "NORMAL", 1.8).next_to(beam.get_left(), UP, buff=0).shift(RIGHT * 0.7)
            r = Square(1.3, fill_color=WATER, fill_opacity=0.8, stroke_color=WHITE, stroke_width=3).next_to(beam.get_right(), UP, buff=0).shift(LEFT * 0.8)
            rl = self.T("même volume d'eau", 30, SKY, BOLD).next_to(r, DOWN, buff=1.1)
            self.play(FadeIn(beam), FadeIn(piv), FadeIn(l), FadeIn(r), FadeIn(rl), run_time=0.4)
            grp = VGroup(beam, l, r)
            self.play(Rotate(grp, angle=0.12, about_point=beam.get_center()), rl.animate.shift(UP * 0.35), run_time=0.8)
            self.until(tr, 0.85)
            self.slam("PLUS LOURD → COULE", HOT, DOWN * 3.6, 64, sound="whoosh_fast")
        self.wipe()

        with self.say("zero") as tr:
            b = can("#1C1C1C", "ZÉRO", 4.2).move_to(UP * 1.2)
            self.pop(b, sound="whoosh_air")
            sw = self.chip("édulcorants : < 1 g", GREY_A, BLACK, 42, UP * 4.6)
            self.until(tr, 0.15)
            self.pop(sw, sound="pop_bubble")
            self.until(tr, 0.45)
            gas = Ellipse(width=1.6, height=0.4, fill_color=WHITE, fill_opacity=0.85, stroke_width=0).move_to(b[0].get_top() + DOWN * 0.45)
            gl = self.T("bulle de gaz", 36, WHITE, BOLD).next_to(b, RIGHT, buff=0.2).align_to(gas, UP)
            self.fit(gl, 3.2)
            self.play(GrowFromCenter(gas), FadeIn(gl), run_time=0.4)
            self.sfx("liquid_bubble", -8)
            self.until(tr, 0.78)
            self.slam("PLUS LÉGER → FLOTTE", GREEN_, DOWN * 3.4, 64, sound="pop_long")
        self.wipe()

        with self.say("end") as tr:
            t = self.T("poussée d'Archimède", 64, SKY).move_to(UP * 4.4)
            self.fit(t)
            self.pop(t, sound="whoosh_fast")
            bowl = self.emo("droplet", 2.0).move_to(UP * 1.6)
            self.until(tr, 0.3)
            self.pop(bowl, sound="pop_bubble")
            self.pop(self.chip("Ça marche chez toi ?", SUN, BLACK, 44, DOWN * 0.8), sound=None)
            self.until(tr, 0.72)
            self.pop(self.follow(DOWN * 3.0), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrSodaTiede(FrShort):
    ACCENT = SUN
    N = {
        "hook": "Pourquoi un soda tiède te mousse dessus dès que tu l'ouvres ?",
        "gas": "Dans la canette, du dioxyde de carbone est dissous sous pression. Tant qu'elle est fermée, il reste "
               "caché dans le liquide.",
        "temp": "Mais plus l'eau est chaude, moins elle peut retenir de gaz. À cinq degrés, l'eau garde presque deux "
                "fois plus de CO2 qu'à vingt-cinq degrés.",
        "open": "Tu ouvres : la pression chute d'un coup. Dans un soda tiède, beaucoup plus de gaz veut sortir en même "
                "temps. Résultat : ça déborde.",
        "shake": "Et si tu l'as secoué, tu as créé plein de petites bulles qui servent de points de départ. Double effet !",
        "end": "L'astuce : un soda bien froid, et laisse-le reposer avant d'ouvrir. Abonne-toi pour plus de science !",
    }
    CAPS = {
        "temp": "Solubilité du CO₂ : ≈ 2,8 g/L à 5 °C contre ≈ 1,45 g/L à 25 °C (presque ×2).",
    }
    SOURCES = [
        "Loi de Henry : la quantité de gaz dissous dépend de la pression et de la température",
        "J.J. Carroll, J.D. Slupsky & A.E. Mather, \"The solubility of carbon dioxide in water at low pressure\", "
        "J. Phys. Chem. Ref. Data 20, 1201 (1991)",
        "Emoji : Microsoft Fluent Emoji (MIT)",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            b = bottle(4.6, label="SODA").move_to(DOWN * 2.4)
            th = self.emo("hot_face", 1.8).move_to(RIGHT * 2.6 + UP * 1.6)
            self.play(FadeIn(b, shift=UP * 0.3), run_time=0.3)
            self.pop(th, sound="pop_bubble")
            self.until(tr, 0.5)
            self.sfx("soda_pour_fizz", -9)
            foam = VGroup(*[Circle(np.random.default_rng(i).uniform(0.15, 0.35), fill_color=WHITE, fill_opacity=0.95,
                                   stroke_width=0).move_to(b[2].get_top() + RIGHT * np.random.default_rng(i + 50).uniform(-1.2, 1.2)
                                                           + UP * np.random.default_rng(i + 99).uniform(0.1, 2.6)) for i in range(26)])
            self.play(LaggedStart(*[GrowFromPoint(f, b[2].get_top()) for f in foam], lag_ratio=0.03), run_time=0.9)
            self.slam("SPLASH !", SUN, UP * 4.9, 100, sound=None)
        self.wipe()

        with self.say("gas") as tr:
            b = bottle(6.0, label="SODA").move_to(DOWN * 0.9)
            self.play(FadeIn(b), run_time=0.3)
            rng = np.random.default_rng(3)
            gas = VGroup(*[Text("CO₂", font="Inter", weight=HEAVY, font_size=20, color=WHITE).move_to(
                b[0].get_center() + RIGHT * rng.uniform(-0.75, 0.75) + UP * rng.uniform(-1.7, 1.7)) for _ in range(16)])
            self.play(FadeIn(gas, lag_ratio=0.05), run_time=0.7)
            self.pop(self.T("dissous sous pression", 50, LIME).move_to(UP * 4.7), sound="pop_long")
            self.until(tr, 0.6)
            lock = self.chip("fermé = caché", SKY, BLACK, 42, DOWN * 4.6)
            self.pop(lock, sound="pop_bubble")
        self.wipe()

        with self.say("temp") as tr:
            self.pop(self.T("froid ou tiède ?", 70, WHITE).move_to(UP * 4.8), sound="whoosh_air")
            base = DOWN * 2.6
            cold = Rectangle(width=2.0, height=4.0, fill_color=SKY, fill_opacity=0.9, stroke_width=0).move_to(base + LEFT * 1.8, aligned_edge=DOWN)
            warm = Rectangle(width=2.0, height=4.0 * 1.45 / 2.8, fill_color=HOT, fill_opacity=0.9, stroke_width=0).move_to(base + RIGHT * 1.8, aligned_edge=DOWN)
            l1 = Group(self.emo("snowflake", 1.0), self.T("5 °C", 46, SKY)).arrange(RIGHT, buff=0.15).next_to(base + LEFT * 1.8, DOWN, buff=0.3)
            l2 = Group(self.emo("thermometer", 1.0), self.T("25 °C", 46, HOT)).arrange(RIGHT, buff=0.15).next_to(base + RIGHT * 1.8, DOWN, buff=0.3)
            v1 = self.T("2,8 g/L", 40, WHITE).next_to(cold, UP, buff=0.2)
            v2 = self.T("1,45 g/L", 40, WHITE).next_to(warm, UP, buff=0.2)
            self.until(tr, 0.35)
            self.add(l1, l2)
            self.sfx("whoosh_light_pop", -8)
            self.play(GrowFromEdge(cold, DOWN), GrowFromEdge(warm, DOWN), FadeIn(v1), FadeIn(v2), run_time=1.0)
            self.until(tr, 0.75)
            self.pop(self.chip("presque ×2", SUN, BLACK, 50, UP * 3.4), sound="pop_hard")
        self.wipe()

        with self.say("open") as tr:
            b = bottle(5.0, label="SODA").move_to(DOWN * 2.2)
            self.add(b)
            self.play(FadeIn(b), run_time=0.2)
            self.sfx("whoosh_fast", -8)
            self.pop(self.T("PSSHHT", 90, SUN).move_to(UP * 4.8), sound=None)
            self.until(tr, 0.45)
            rng = np.random.default_rng(8)
            bub = VGroup(*[Circle(rng.uniform(0.05, 0.13), stroke_color=WHITE, stroke_width=2, fill_opacity=0).move_to(
                b[0].get_bottom() + UP * 0.3 + RIGHT * rng.uniform(-0.7, 0.7)) for _ in range(40)])
            self.sfx("liquid_bubble", -7)
            self.play(LaggedStart(*[c.animate.move_to(b[2].get_top() + UP * rng.uniform(0.3, 2.8) + RIGHT * rng.uniform(-1.2, 1.2))
                                    for c in bub], lag_ratio=0.02), run_time=1.2)
            self.until(tr, 0.8)
            self.slam("ÇA DÉBORDE", HOT, UP * 3.2, 80, sound="pop_long")
        self.wipe()

        with self.say("shake") as tr:
            b = bottle(4.6, label="SODA").move_to(DOWN * 0.6)
            self.add(b)
            self.play(FadeIn(b), run_time=0.2)
            self.sfx("liquid_bubble", -8)
            for k in range(3):
                self.play(Rotate(b, 0.35 * (-1) ** k), run_time=0.15)
            self.play(Rotate(b, 0.175), run_time=0.1)
            rng = np.random.default_rng(12)
            seeds = VGroup(*[Dot(b[0].get_center() + RIGHT * rng.uniform(-0.6, 0.6) + UP * rng.uniform(-1.3, 1.3),
                                 radius=0.06, color=WHITE) for _ in range(30)])
            self.play(FadeIn(seeds, lag_ratio=0.03), run_time=0.6)
            self.pop(self.chip("points de départ", SKY, BLACK, 44, UP * 4.6), sound="pop_bubble")
            self.until(tr, 0.7)
            self.slam("DOUBLE EFFET !", SUN, DOWN * 4.2, 76, sound="pop_hard")
        self.wipe()

        with self.say("end") as tr:
            c = self.emo("ice", 2.2).move_to(UP * 3.6 + LEFT * 1.4)
            s = self.emo("stopwatch", 2.0).move_to(UP * 3.6 + RIGHT * 1.4)
            self.pop(c, sound="pop_bubble")
            self.until(tr, 0.3)
            self.pop(s, sound="pop_bubble")
            self.pop(self.chip("bien froid + repos", SKY, BLACK, 46, UP * 1.2), sound=None)
            self.until(tr, 0.65)
            self.pop(self.follow(DOWN * 1.6), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrRaisinsDansent(FrShort):
    ACCENT = LIME
    N = {
        "hook": "Des raisins secs qui dansent tout seuls dans un verre de limonade ? Regarde bien.",
        "sink": "D'abord, le raisin coule : il est plus dense que la boisson.",
        "bub": "Mais sa peau fripée est pleine de petits creux. Les bulles de gaz s'y accrochent et grossissent, comme "
               "des bouées.",
        "up": "Avec assez de bulles, l'ensemble devient plus léger que le liquide : le raisin remonte !",
        "top": "À la surface, les bulles éclatent, le raisin redevient lourd, et il redescend. Et ça recommence, "
               "jusqu'à ce que le gaz soit épuisé.",
        "end": "Même secret que les Mentos : des bulles qui ont besoin d'un point de départ. Abonne-toi pour plus de science !",
    }
    CAPS = {}
    SOURCES = [
        "American Chemical Society, Middle School Chemistry, activité « Dancing raisins » (bulles de CO₂ et densité)",
        "T.S. Coffey, \"Diet Coke and Mentos: What is really behind this physical reaction?\", Am. J. Phys. 76, 551 (2008)",
        "Emoji : Microsoft Fluent Emoji (MIT)",
    ]

    def raisin(self, s=1.0):
        rng = np.random.default_rng(int(s * 100))
        pts = [np.array([np.cos(a) * 0.55, np.sin(a) * 0.4, 0]) * (1 + 0.12 * rng.uniform(-1, 1)) for a in np.linspace(0, TAU, 14, endpoint=False)]
        body = Polygon(*pts, fill_color="#4A2A3A", fill_opacity=1, stroke_color="#7B4A60", stroke_width=3)
        lines = VGroup(*[ArcBetweenPoints(LEFT * 0.35 + UP * y, RIGHT * 0.35 + UP * (y + 0.05), angle=0.6,
                                          stroke_color="#2B1722", stroke_width=3) for y in (-0.15, 0.0, 0.15)])
        return VGroup(body, lines).scale(s)

    def glass(self):
        g = VGroup(Rectangle(width=4.6, height=8.4, fill_color="#D6EAF8", fill_opacity=0.16, stroke_color=WHITE, stroke_width=5),
                   Line(LEFT * 2.3, RIGHT * 2.3, stroke_color=SKY, stroke_width=4).shift(UP * 3.6)).move_to(DOWN * 1.3)
        return g

    def construct(self):
        self.setup_lecture()
        gl = self.glass()
        top_y, bot_y = gl[1].get_center()[1] - 0.5, gl[0].get_bottom()[1] + 0.5
        keep = (gl,)
        with self.say("hook") as tr:
            self.play(FadeIn(gl), run_time=0.3)
            rs = VGroup(*[self.raisin(0.9).move_to([x, y, 0]) for x, y in [(-1.2, bot_y), (0.2, top_y), (1.2, -1.0)]])
            self.sfx("liquid_bubble", -8)
            self.play(FadeIn(rs), run_time=0.3)
            self.play(rs[0].animate.shift(UP * 4), rs[1].animate.shift(DOWN * 5), rs[2].animate.shift(UP * 2.2), run_time=1.4,
                      rate_func=there_and_back)
            self.slam("ILS DANSENT ?!", LIME, UP * 4.8, 84, sound="pop_long")
            self.play(FadeOut(rs), run_time=0.2)
        self.wipe(keep=keep)

        r = self.raisin(1.6).move_to([0, top_y, 0])
        with self.say("sink") as tr:
            self.add(r)
            self.sfx("water_splash", -10)
            self.play(r.animate.move_to([0, bot_y + 0.3, 0]), run_time=1.0, rate_func=rate_functions.ease_in_quad)
            self.pop(self.chip("plus dense → coule", HOT, WHITE, 44, UP * 4.8), sound="pop_hard")
        self.wipe(keep=keep + (r,))

        with self.say("bub") as tr:
            zoom = self.emo("magnifying_glass_tilted_left", 1.5).move_to(UP * 4.8 + LEFT * 2.6)
            self.pop(zoom, sound="whoosh_air")
            self.pop(self.T("peau fripée", 56, LIME).move_to(UP * 4.8 + RIGHT * 0.8), sound=None)
            self.until(tr, 0.35)
            rng = np.random.default_rng(6)
            bubs = VGroup(*[Circle(0.08, stroke_color=WHITE, stroke_width=3, fill_color=WHITE, fill_opacity=0.25).move_to(
                r.get_center() + np.array([np.cos(a) * 0.95, np.sin(a) * 0.7, 0])) for a in rng.uniform(0, TAU, 12)])
            self.sfx("pop_silly_cluster", -9)
            self.play(LaggedStart(*[GrowFromCenter(b) for b in bubs], lag_ratio=0.08), run_time=0.9)
            self.play(*[b.animate.scale(2.4) for b in bubs], run_time=0.8)
            self.pop(self.chip("comme des bouées", SKY, BLACK, 44, DOWN * 0.3 + UP * 0), sound="pop_bubble")
        rb = VGroup(r, bubs)
        self.wipe(keep=keep + (rb,))

        with self.say("up") as tr:
            self.sfx("whoosh_light_pop", -8)
            self.play(rb.animate.move_to([0, top_y, 0]), run_time=1.6, rate_func=rate_functions.ease_out_cubic)
            self.pop(self.chip("plus léger → remonte", LIME, BLACK, 44, DOWN * 4.0), sound="pop_long")
        self.wipe(keep=keep + (rb,))

        with self.say("top") as tr:
            self.sfx("pop_bubble", -6)
            self.play(*[FadeOut(b, scale=1.8) for b in bubs], run_time=0.5)
            self.play(r.animate.move_to([0, bot_y + 0.3, 0]), run_time=1.0, rate_func=rate_functions.ease_in_quad)
            self.until(tr, 0.55)
            arrows = VGroup(CurvedArrow(RIGHT * 2.0 + DOWN * 3.5, RIGHT * 2.0 + UP * 1.5, angle=PI / 2, color=LIME, stroke_width=6),
                            CurvedArrow(LEFT * 2.0 + UP * 1.5, LEFT * 2.0 + DOWN * 3.5, angle=PI / 2, color=HOT, stroke_width=6))
            self.play(Create(arrows), run_time=0.6)
            self.slam("ET ÇA RECOMMENCE", SUN, UP * 4.8, 70, sound="pop_long")
        self.wipe(keep=keep)

        with self.say("end") as tr:
            m = self.emo("candy", 1.8).move_to(UP * 4.9 + LEFT * 1.6)
            pl = self.T("=", 90, WHITE).move_to(UP * 4.9)
            rr = self.raisin(1.3).move_to(UP * 4.9 + RIGHT * 1.6)
            self.pop(m, pl, rr, sound="pop_bubble")
            self.pop(self.chip("des bulles + un point de départ", SKY, BLACK, 38, UP * 0.3), sound=None)
            self.until(tr, 0.6)
            self.pop(self.follow(DOWN * 2.2), sound="pop_long")
        self.outro(hold=1.8)

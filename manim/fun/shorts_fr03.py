"""French Shorts, batch 3 (francophone everyday science + ecology). Halal audio: voice + natural SFX only.
Voice: Edge fr-FR-DeniseNeural (via FrShort).

Facts / sources:
- Tour Eiffel: puddled iron, alpha ~ 12e-6 /K; 300 m x 12e-6 x 40 K = 0.144 m -> "environ 15 cm" (SETE, toureiffel.paris).
- Essence: density ~0.75 kg/L, carbon ~86 % by mass -> 0.645 kg C x 44/12 = 2.37 kg CO2 ("environ 2,3 kg");
  gazole 0.84 kg/L -> ~2.6 kg. Order of magnitude consistent with ADEME Base Carbone (combustion).
- Emmental: Propionibacterium freudenreichii ferments lactate -> propionate + acetate + CO2;
  Agroscope (2015): microscopic hay particles in milk act as nucleation sites for the holes.
- Pain rassis: starch retrogradation (amylopectin recrystallises), fastest at fridge temperatures;
  reheating above ~60 C reverses it temporarily; freezing almost stops it.
"""
from youth_kit import *
from shorts_fr01 import FrShort

G_ = "#2ED573"


class ShortFrTourEiffel(FrShort):
    ACCENT = SUN
    N = {
        "hook": "La tour Eiffel grandit chaque été. Et non, ce n'est pas une blague.",
        "why": "Elle est en fer. Et quand le métal chauffe, ses atomes vibrent plus fort et s'écartent un peu les uns des autres.",
        "calc": "Le fer s'allonge d'environ douze millionièmes par degré. Sur trois cents mètres, avec quarante degrés d'écart "
                "entre l'hiver et l'été, ça fait environ quinze centimètres !",
        "winter": "Et en hiver, elle rétrécit. Les ingénieurs prévoient toujours cette dilatation, sur les ponts comme sur les rails.",
        "end": "Tu le savais ? Abonne-toi pour plus de science !",
    }
    CAPS = {"calc": "ΔL = α × L × ΔT = 12×10⁻⁶ × 300 m × 40 °C ≈ 0,14 m ≈ 15 cm"}
    SOURCES = ["Société d'Exploitation de la Tour Eiffel (toureiffel.paris) : la tour peut grandir d'environ 15 cm",
               "Coefficient de dilatation du fer ≈ 12×10⁻⁶ /°C (tables de matériaux)",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def tower(self, h=7.0):
        w = h * 0.42
        legs = VGroup(Line([-w / 2, 0, 0], [-0.12, h, 0]), Line([w / 2, 0, 0], [0.12, h, 0]))
        decks = VGroup(*[Line([-w / 2 * (1 - f) - 0.12 * f, h * f, 0], [w / 2 * (1 - f) + 0.12 * f, h * f, 0]) for f in (0.2, 0.5)])
        arch = Arc(radius=w * 0.32, start_angle=0, angle=PI).move_to([0, w * 0.16, 0])
        mast = Line([0, h, 0], [0, h + 0.5, 0])
        t = VGroup(legs, decks, arch, mast).set_stroke("#C68E5A", 9)
        return t

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            t = self.tower().move_to(DOWN * 0.6)
            self.play(Create(t), run_time=1.0)
            self.sfx("whoosh_air", -8)
            self.slam("ELLE GRANDIT !", SUN, UP * 5.6, 84, sound="pop_long")
            self.until(tr, 0.6)
            self.pop(self.emo("sun", 1.6).move_to(UP * 3.6 + RIGHT * 2.8), sound="pop_bubble")
        self.wipe()

        with self.say("why") as tr:
            self.pop(self.T("le fer chauffe…", 64, HOT).move_to(UP * 5.0), sound="fire_whoosh")
            dots = VGroup(*[Dot([x * 0.9, y * 0.9, 0], radius=0.22, color="#C68E5A") for x in range(-2, 3) for y in range(-2, 3)]).move_to(UP * 0.8)
            self.play(FadeIn(dots), run_time=0.4)
            self.until(tr, 0.45)
            self.play(dots.animate.scale(1.35), Wiggle(dots, scale_value=1.05), run_time=1.4)
            self.pop(self.chip("les atomes s'écartent", SUN, BLACK, 44, DOWN * 3.2), sound="pop_hard")
        self.wipe()

        with self.say("calc") as tr:
            eq = VGroup(self.T("ΔL = α × L × ΔT", 66, WHITE),
                        self.T("12×10⁻⁶ × 300 m × 40 °C", 52, SKY),
                        self.T("≈ 0,14 m", 70, SUN)).arrange(DOWN, buff=0.6).move_to(UP * 2.6)
            for m, f in zip(eq, (0.0, 0.3, 0.75)):
                self.fit(m)
                self.until(tr, f)
                self.pop(m, sound="pop_bubble")
            self.slam("≈ 15 cm !", SUN, DOWN * 2.6, 110, sound="whoosh_fast")
        self.wipe()

        with self.say("winter") as tr:
            self.pop(self.emo("snowflake", 1.8).move_to(UP * 4.6), sound="whoosh_air")
            self.pop(self.T("en hiver : elle rétrécit", 56, SKY).move_to(UP * 2.4), sound="pop_bubble")
            self.until(tr, 0.45)
            gap = VGroup(Rectangle(width=2.6, height=0.5), Rectangle(width=2.6, height=0.5)).arrange(RIGHT, buff=0.35)
            gap.set_fill("#7F8C8D", 1).set_stroke(width=0).move_to(DOWN * 0.8)
            self.play(FadeIn(gap), run_time=0.4)
            self.pop(self.chip("joints de dilatation", LIME, BLACK, 42, DOWN * 2.6), sound="pop_hard")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("exploding_head", 2.2).move_to(UP * 3.0), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.4), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrEssence(FrShort):
    ACCENT = HOT
    N = {
        "hook": "Un litre d'essence pèse environ sept cent cinquante grammes. Mais en brûlant, il produit plus de deux kilos de CO2. Comment c'est possible ?",
        "carbon": "L'essence, c'est surtout du carbone et de l'hydrogène. Dans un litre, il y a environ six cent cinquante grammes de carbone.",
        "oxygen": "En brûlant, chaque atome de carbone s'accroche à deux atomes d'oxygène, pris dans l'air. Et l'oxygène est lourd !",
        "calc": "Le CO2 pèse quarante-quatre, contre douze pour le carbone seul. Donc six cent cinquante grammes de carbone donnent environ deux virgule trois kilos de CO2.",
        "diesel": "Pour le gazole, plus dense, c'est environ deux virgule six kilos par litre. Un plein de cinquante litres ? Plus de cent kilos de CO2 dans l'air.",
        "end": "Ça t'étonne ? Dis-le en commentaire. Abonne-toi pour plus de science !",
    }
    CAPS = {"calc": "0,65 kg de C × 44/12 ≈ 2,3 kg de CO₂ par litre d'essence"}
    SOURCES = ["Calcul stœchiométrique : C + O₂ → CO₂ (masses molaires 12 et 44 g/mol)",
               "Essence ≈ 0,75 kg/L, ≈ 86 % de carbone en masse ; gazole ≈ 0,84 kg/L",
               "Ordre de grandeur cohérent avec la Base Carbone ADEME (combustion)",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            jer = RoundedRectangle(corner_radius=0.3, width=2.6, height=3.2, fill_color=HOT, fill_opacity=1, stroke_width=0).move_to(UP * 2.4)
            self.play(FadeIn(jer, scale=0.6), run_time=0.4)
            self.pop(self.T("1 L", 70, WHITE).move_to(jer), sound="pop_bubble")
            self.pop(self.chip("≈ 750 g", SUN, BLACK, 50, UP * 0.1), sound="pop_hard")
            self.until(tr, 0.5)
            self.slam("> 2 kg de CO₂ ?!", HOT, DOWN * 2.6, 84, sound="whoosh_fast")
            self.pop(self.emo("thinking_face", 1.7).move_to(DOWN * 4.8), sound="pop_bubble")
        self.wipe()

        def atom(sym, col, r=0.55):
            return VGroup(Circle(radius=r, fill_color=col, fill_opacity=1, stroke_width=0), self.T(sym, int(60 * r / 0.55), BLACK))

        with self.say("carbon") as tr:
            self.pop(self.T("carbone + hydrogène", 56, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            cs = VGroup(*[atom("C", "#95A5A6") for _ in range(6)]).arrange_in_grid(2, 3, buff=0.4).move_to(UP * 1.6)
            self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in cs], lag_ratio=0.15), run_time=0.9)
            self.until(tr, 0.55)
            self.pop(self.chip("≈ 650 g de carbone / L", SUN, BLACK, 44, DOWN * 2.0), sound="pop_hard")
        self.wipe()

        with self.say("oxygen") as tr:
            c = atom("C", "#95A5A6", 0.75).move_to(UP * 1.6)
            self.pop(c, sound="pop_bubble")
            o1, o2 = atom("O", HOT, 0.7).move_to(UP * 1.6 + LEFT * 4), atom("O", HOT, 0.7).move_to(UP * 1.6 + RIGHT * 4)
            self.until(tr, 0.3)
            self.play(o1.animate.next_to(c, LEFT, buff=0), o2.animate.next_to(c, RIGHT, buff=0), run_time=0.8)
            self.sfx("fire_whoosh", -8)
            self.pop(self.T("O₂ de l'air", 54, SKY).move_to(UP * 4.4), sound=None)
            self.until(tr, 0.7)
            self.slam("l'oxygène est lourd !", HOT, DOWN * 2.2, 66, sound="pop_long")
        self.wipe()

        with self.say("calc") as tr:
            rows = VGroup(self.T("C = 12   →   CO₂ = 44", 60, WHITE),
                          self.T("0,65 kg × 44 / 12", 60, SKY),
                          self.T("≈ 2,3 kg de CO₂", 80, HOT)).arrange(DOWN, buff=0.8).move_to(UP * 1.6)
            for m, f in zip(rows, (0.0, 0.45, 0.75)):
                self.fit(m)
                self.until(tr, f)
                self.pop(m, sound="pop_hard" if f > 0.7 else "pop_bubble")
        self.wipe()

        with self.say("diesel") as tr:
            self.pop(self.chip("gazole : ≈ 2,6 kg / L", SKY, BLACK, 50, UP * 4.6), sound="pop_bubble")
            self.until(tr, 0.45)
            self.pop(self.T("un plein de 50 L", 60, WHITE).move_to(UP * 1.8), sound="whoosh_air")
            self.slam("> 100 kg de CO₂", HOT, DOWN * 0.6, 96, sound="whoosh_fast")
            self.pop(self.emo("globe", 1.8).move_to(DOWN * 3.4), sound="pop_bubble")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("exploding_head", 2.2).move_to(UP * 3.2), sound="pop_hard")
            self.pop(self.chip("Ça t'étonne ?", SUN, BLACK, 44, UP * 0.6), sound=None)
            self.until(tr, 0.45)
            self.pop(self.follow(DOWN * 1.8), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrEmmental(FrShort):
    ACCENT = SUN
    N = {
        "hook": "Pourquoi l'emmental a des trous ? Ce ne sont pas des souris !",
        "bact": "Pendant l'affinage, au chaud, une bactérie appelée Propionibacterium mange l'acide lactique du fromage.",
        "gas": "Et elle rejette du gaz carbonique. Le gaz reste piégé dans la pâte, et forme des bulles… qui deviennent les trous.",
        "hay": "Mais en deux mille quinze, des chercheurs suisses ont découvert un détail : les bulles ont besoin de minuscules "
               "particules de foin dans le lait pour se former. Lait trop propre, moins de trous !",
        "end": "Team emmental ou team comté ? Abonne-toi pour plus de science !",
    }
    CAPS = {"hay": "Agroscope (Suisse, 2015) : des particules de foin servent de « germes » aux trous."}
    SOURCES = ["Agroscope (2015), communiqué : le rôle des particules de foin dans la formation des trous",
               "Propionibacterium freudenreichii : lactate → propionate + acétate + CO₂",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            ch = self.emo("cheese_wedge", 3.4).move_to(UP * 1.4)
            self.pop(ch, sound="pop_long")
            self.slam("POURQUOI DES TROUS ?", SUN, UP * 5.4, 72, sound="whoosh_fast")
            self.until(tr, 0.55)
            self.pop(self.chip("pas des souris !", HOT, WHITE, 46, DOWN * 2.6), sound="pop_hard")
        self.wipe()

        with self.say("bact") as tr:
            self.pop(self.emo("microbe", 2.4).move_to(UP * 3.2), sound="pop_bubble")
            self.pop(self.T("Propionibacterium", 58, LIME).move_to(UP * 0.8), sound="whoosh_air")
            self.until(tr, 0.55)
            self.pop(self.chip("mange l'acide lactique", SUN, BLACK, 44, DOWN * 1.4), sound="pop_hard")
        self.wipe()

        with self.say("gas") as tr:
            block = RoundedRectangle(corner_radius=0.4, width=6.4, height=4.4, fill_color="#F7DC6F", fill_opacity=1, stroke_width=0).move_to(UP * 1.4)
            self.play(FadeIn(block), run_time=0.4)
            self.pop(self.T("CO₂", 60, WHITE).move_to(UP * 4.6), sound="liquid_bubble")
            holes = VGroup(*[Circle(radius=r, fill_color="#B7950B", fill_opacity=1, stroke_width=0).move_to(UP * 1.4 + [x, y, 0])
                             for r, x, y in ((0.5, -1.8, 0.9), (0.7, 0.6, -0.6), (0.35, 2.1, 1.2), (0.45, -0.6, 1.4), (0.55, 2.0, -1.2), (0.3, -2.2, -1.3))])
            self.until(tr, 0.3)
            self.play(LaggedStart(*[GrowFromCenter(h) for h in holes], lag_ratio=0.2), run_time=1.6)
            self.sfx("pop_bubble", -8)
            self.until(tr, 0.75)
            self.pop(self.chip("bulles piégées = trous", LIME, BLACK, 44, DOWN * 2.4), sound="pop_hard")
        self.wipe()

        with self.say("hay") as tr:
            self.pop(self.fit(self.T("2015 : Agroscope (Suisse)", 52, SKY)).move_to(UP * 5.0), sound="whoosh_air")
            self.pop(self.emo("magnifying_glass_tilted_left", 1.8).move_to(UP * 2.8), sound="pop_bubble")
            self.until(tr, 0.35)
            self.pop(self.chip("particules de foin", SUN, BLACK, 48, UP * 0.6), sound="pop_hard")
            self.until(tr, 0.75)
            self.slam("lait trop propre = moins de trous", HOT, DOWN * 2.0, 56, sound="pop_long")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("cheese_wedge", 2.0).move_to(UP * 3.2), sound="pop_hard")
            self.pop(self.chip("emmental ou comté ?", SUN, BLACK, 44, UP * 0.8), sound=None)
            self.until(tr, 0.45)
            self.pop(self.follow(DOWN * 1.6), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrPainRassis(FrShort):
    ACCENT = SUN
    N = {
        "hook": "Ta baguette devient dure le lendemain ? Elle n'a pas séché. C'est autre chose.",
        "starch": "Dans le pain chaud, l'amidon est désordonné, mou, plein d'eau. En refroidissant, ses molécules se réorganisent "
                  "en petits cristaux durs. On appelle ça la rétrogradation.",
        "fridge": "Et le piège : ce phénomène va encore plus vite au frigo ! Ne mets jamais ton pain au réfrigérateur.",
        "fix": "L'astuce : quelques minutes au four, au-dessus de soixante degrés, font fondre ces cristaux. Et pour le garder, "
               "le congélateur bloque presque tout.",
        "end": "Tu mettais ton pain au frigo ? Abonne-toi pour plus de science !",
    }
    CAPS = {"starch": "Rétrogradation de l'amidon : l'amylopectine recristallise en refroidissant."}
    SOURCES = ["Rétrogradation de l'amidon (amylopectine) : cause principale du rassissement du pain",
               "Plus rapide vers 4 °C qu'à température ambiante ; réversible par chauffage > 60 °C ; quasi stoppée au congélateur",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            self.pop(self.emo("bread", 3.0).move_to(UP * 1.6), sound="pop_long")
            self.slam("POURQUOI IL DURCIT ?", SUN, UP * 5.4, 72, sound="whoosh_fast")
            self.until(tr, 0.55)
            self.pop(self.chip("pas parce qu'il sèche !", HOT, WHITE, 44, DOWN * 2.4), sound="pop_hard")
        self.wipe()

        with self.say("starch") as tr:
            self.pop(self.T("amidon", 66, WHITE).move_to(UP * 5.2), sound="whoosh_air")
            import random
            random.seed(3)
            chains = VGroup(*[Line([random.uniform(-2.6, 2.6), random.uniform(0.2, 3.6), 0],
                                   [random.uniform(-2.6, 2.6), random.uniform(0.2, 3.6), 0], stroke_width=8, color=SUN) for _ in range(9)])
            self.play(Create(chains), run_time=0.8)
            self.pop(self.chip("chaud : désordonné, mou", HOT, WHITE, 40, DOWN * 0.8), sound="pop_bubble")
            self.until(tr, 0.4)
            order = VGroup(*[Line([-2.2, 0.4 + 0.4 * i, 0], [2.2, 0.4 + 0.4 * i, 0], stroke_width=8, color=SUN) for i in range(9)])
            self.play(Transform(chains, order), run_time=1.4)
            self.sfx("pop_hard", -8)
            self.pop(self.chip("froid : cristaux durs", SKY, BLACK, 40, DOWN * 2.2), sound=None)
            self.until(tr, 0.8)
            self.pop(self.T("= rétrogradation", 56, LIME).move_to(DOWN * 4.0), sound="pop_long")
        self.wipe()

        with self.say("fridge") as tr:
            self.pop(self.emo("cold_face", 2.2).move_to(UP * 3.4), sound="pop_bubble")
            self.slam("encore plus vite au frigo !", HOT, UP * 0.6, 62, sound="whoosh_fast")
            self.until(tr, 0.55)
            self.pop(self.emo("cross_mark", 1.6).move_to(DOWN * 2.6), sound="pop_hard")
        self.wipe()

        with self.say("fix") as tr:
            self.pop(self.emo("fire", 2.0).move_to(UP * 4.2), sound="fire_whoosh")
            self.pop(self.chip("four > 60 °C : les cristaux fondent", SUN, BLACK, 40, UP * 1.8), sound="pop_hard")
            self.until(tr, 0.6)
            self.pop(self.emo("snowflake", 1.6).move_to(DOWN * 0.8), sound="whoosh_air")
            self.pop(self.chip("congélateur : presque stoppé", SKY, BLACK, 40, DOWN * 2.8), sound="pop_bubble")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("face_with_open_mouth", 2.2).move_to(UP * 3.2), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.4), sound="pop_long")
        self.outro(hold=1.8)

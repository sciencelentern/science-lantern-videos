"""French Shorts, batch 4 (winter / Noël / transport CO2). Halal audio: voice + natural SFX only.

Facts / sources:
- Transport (g CO2e per passenger-km): TGV ~3.5 (SNCF Voyageurs comparator, ADEME Base Empreinte, incl. manufacturing);
  petrol car alone ~218 g/km per vehicle (ADEME via Greenly); plane short-haul 125 (without contrails, SNCF comparator)
  to ~260 (with contrails, ADEME via SNCF Connect). Ratio plane/TGV 35-75x -> "des dizaines de fois".
- Visible breath: exhaled air ~35 C, saturated with water vapour; mixing with cold air -> saturation exceeded -> condensation
  into tiny droplets (same as clouds / fog).
- Chocolate bloom: fat bloom (cocoa butter melts with temperature swings, migrates and recrystallises on the surface)
  and sugar bloom (humidity / fridge condensation dissolves sugar, which recrystallises). Safe to eat.
"""
from youth_kit import *
from shorts_fr01 import FrShort

G_ = "#2ED573"


class ShortFrTrainAvion(FrShort):
    ACCENT = G_
    N = {
        "hook": "Paris–Marseille : en TGV, en voiture ou en avion. Lequel émet le plus de CO2 ? L'écart est énorme.",
        "unit": "On compare en grammes de CO2 par kilomètre et par passager.",
        "car": "Seul dans une voiture essence : environ deux cent vingt grammes par kilomètre.",
        "plane": "L'avion court-courrier : entre cent vingt-cinq et deux cent soixante grammes, selon qu'on compte ou non les traînées de condensation.",
        "train": "Et le TGV ? Environ trois virgule cinq grammes. Des dizaines de fois moins que l'avion !",
        "why": "Pourquoi ? Le train roule sur des rails, avec peu de frottements, il transporte des centaines de personnes, "
               "et en France il roule à l'électricité, très peu carbonée.",
        "end": "Tu prends plutôt le train ou l'avion ? Abonne-toi pour plus de science !",
    }
    CAPS = {"plane": "Avion : ≈ 125 g sans les traînées, ≈ 260 g en les comptant (ADEME)."}
    SOURCES = ["SNCF Voyageurs, comparateur modal (Base Empreinte ADEME) : TGV ≈ 3,5 g CO₂e / passager·km",
               "ADEME : voiture essence ≈ 218 g CO₂e / km (par véhicule)",
               "ADEME : avion court-courrier ≈ 260 g CO₂e / passager·km avec traînées ; ≈ 125 g sans",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            self.pop(self.T("Paris → Marseille", 70, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            chips = VGroup(*[self.chip(t, c, BLACK, 52, ORIGIN) for t, c in (("TGV", G_), ("voiture", SUN), ("avion", SKY))]).arrange(DOWN, buff=0.5).move_to(UP * 1.6)
            for k, c in enumerate(chips):
                self.until(tr, 0.12 + 0.12 * k)
                self.pop(c, sound="pop_bubble")
            self.until(tr, 0.7)
            self.slam("L'ÉCART EST ÉNORME", HOT, DOWN * 2.6, 72, sound="whoosh_fast")
        self.wipe()

        with self.say("unit") as tr:
            self.pop(self.T("g de CO₂", 80, G_).move_to(UP * 2.2), sound="pop_hard")
            self.pop(self.T("par km et par passager", 52, WHITE).move_to(UP * 0.6), sound="pop_bubble")
        self.wipe()

        x0, wmax, vmax = -3.9, 7.0, 260
        def bar(y, v, c, lbl, val):
            lab = self.T(lbl, 50, WHITE).move_to([x0, y + 0.55, 0], aligned_edge=LEFT)
            b = Rectangle(width=max(0.08, wmax * v / vmax), height=0.7, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x0, y - 0.25, 0], aligned_edge=LEFT)
            t = self.T(val, 48, c)
            t.next_to(b, RIGHT, buff=0.2) if v < 200 else t.next_to(b, DOWN, buff=0.15).align_to(b, RIGHT)
            return lab, b, t

        car = bar(4.2, 218, SUN, "voiture (seul)", "≈ 220 g")
        pl_lo = bar(1.4, 125, SKY, "avion", "")
        pl_hi = Rectangle(width=wmax * (260 - 125) / vmax, height=0.7, fill_color=SKY, fill_opacity=0.35, stroke_width=0).next_to(pl_lo[1], RIGHT, buff=0)
        pl_val = self.T("125 à 260 g", 48, SKY).next_to(VGroup(pl_lo[1], pl_hi), DOWN, buff=0.15).align_to(pl_hi, RIGHT)
        tgv = bar(-1.6, 3.5, G_, "TGV", "≈ 3,5 g")

        def grow(parts, extra=()):
            lab, b, t = parts
            self.play(FadeIn(lab, shift=RIGHT * 0.2), GrowFromEdge(b, LEFT), *extra, run_time=0.7)
            if len(t.submobjects) or t.width > 0.01:
                self.play(FadeIn(t, scale=1.3), run_time=0.25)

        with self.say("car") as tr:
            self.sfx("whoosh_air", -8)
            grow(car)
        with self.say("plane") as tr:
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(pl_lo[0], shift=RIGHT * 0.2), GrowFromEdge(pl_lo[1], LEFT), run_time=0.7)
            self.until(tr, 0.45)
            self.play(GrowFromEdge(pl_hi, LEFT), FadeIn(pl_val), run_time=0.8)
            self.sfx("pop_bubble", -8)
        with self.say("train") as tr:
            self.sfx("pop_long", -8)
            grow(tgv)
            self.until(tr, 0.55)
            self.slam("DES DIZAINES DE FOIS MOINS", G_, DOWN * 4.4, 66, sound="whoosh_fast")
        self.wipe()

        with self.say("why") as tr:
            items = [("rails : peu de frottements", SKY), ("des centaines de passagers", SUN), ("électricité peu carbonée", G_)]
            for k, (t, c) in enumerate(items):
                self.until(tr, 0.05 + 0.27 * k)
                self.pop(self.chip(t, c, BLACK, 44, UP * (3.6 - 2.0 * k)), sound="pop_hard")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("thinking_face", 2.2).move_to(UP * 3.2), sound="pop_hard")
            self.pop(self.chip("train ou avion ?", SUN, BLACK, 44, UP * 0.6), sound=None)
            self.until(tr, 0.45)
            self.pop(self.follow(DOWN * 1.8), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrSouffle(FrShort):
    ACCENT = SKY
    N = {
        "hook": "Pourquoi on voit notre souffle quand il fait froid ? C'est un mini-nuage qui sort de ta bouche !",
        "warm": "L'air qui sort de tes poumons est chaud, environ trente-cinq degrés, et chargé de vapeur d'eau, invisible.",
        "cold": "Mais l'air froid ne peut pas contenir autant de vapeur. Quand ton souffle se refroidit d'un coup, la vapeur "
                "se transforme en milliards de minuscules gouttelettes.",
        "cloud": "Exactement comme un nuage ou le brouillard ! En été, l'air est chaud : la vapeur reste invisible.",
        "end": "La science, c'est partout. Abonne-toi pour plus de science !",
    }
    CAPS = {"cold": "Air froid = moins de vapeur possible → condensation en gouttelettes."}
    SOURCES = ["Condensation de la vapeur d'eau : pression de vapeur saturante qui diminue avec la température (formule de Clausius-Clapeyron)",
               "Météo-France : formation des nuages et du brouillard",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            self.pop(self.emo("cold_face", 2.8).move_to(UP * 2.0), sound="pop_long")
            self.pop(self.emo("cloud", 1.8).move_to(UP * 2.0 + RIGHT * 2.6), sound="whoosh_air")
            self.slam("UN MINI-NUAGE !", SKY, UP * 5.4, 80, sound="whoosh_fast")
        self.wipe()

        with self.say("warm") as tr:
            self.pop(self.emo("lungs", 2.4).move_to(UP * 3.6), sound="pop_bubble")
            self.pop(self.chip("≈ 35 °C", HOT, WHITE, 60, UP * 1.0), sound="pop_hard")
            self.until(tr, 0.55)
            dots = VGroup(*[Dot([np.cos(a) * r, -1.8 + np.sin(a) * r * 0.6, 0], radius=0.06, color=GREY_B) for a, r in zip(np.linspace(0, 40, 60), np.linspace(0.3, 2.6, 60))])
            self.play(FadeIn(dots, lag_ratio=0.05), run_time=0.8)
            self.pop(self.T("vapeur invisible", 50, GREY_B).move_to(DOWN * 4.2), sound=None)
        self.wipe()

        with self.say("cold") as tr:
            self.pop(self.emo("snowflake", 1.8).move_to(UP * 5.0), sound="whoosh_air")
            self.pop(self.T("air froid = moins de place pour la vapeur", 46, SKY).move_to(UP * 3.0), sound="pop_bubble")
            self.until(tr, 0.5)
            drops = VGroup(*[Circle(radius=0.12, fill_color=WHITE, fill_opacity=0.9, stroke_width=0).move_to([np.random.uniform(-3, 3), np.random.uniform(-2.6, 1.2), 0]) for _ in range(40)])
            self.play(LaggedStart(*[GrowFromCenter(d) for d in drops], lag_ratio=0.03), run_time=1.2)
            self.sfx("pop_bubble", -9)
            self.pop(self.chip("gouttelettes = visible !", LIME, BLACK, 46, DOWN * 4.0), sound="pop_hard")
        self.wipe()

        with self.say("cloud") as tr:
            self.pop(self.emo("cloud", 2.6).move_to(UP * 3.6), sound="whoosh_air")
            self.pop(self.chip("comme un nuage / le brouillard", SKY, BLACK, 44, UP * 1.0), sound="pop_bubble")
            self.until(tr, 0.55)
            self.pop(self.emo("sun", 1.8).move_to(DOWN * 1.6), sound="pop_bubble")
            self.pop(self.T("été : vapeur invisible", 48, SUN).move_to(DOWN * 3.6), sound=None)
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("sparkles", 2.0).move_to(UP * 3.0), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.2), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrChocolatBlanc(FrShort):
    ACCENT = "#A0522D"
    N = {
        "hook": "Ton chocolat a des traces blanches ? Il n'est pas moisi ! Et tu peux le manger.",
        "fat": "Première cause : le gras. Quand le chocolat chauffe puis refroidit, le beurre de cacao fond, remonte à la surface, "
               "et recristallise en une fine couche blanche.",
        "sugar": "Deuxième cause : l'humidité. Au frigo, de la condensation se dépose et dissout le sucre en surface. "
                 "Quand l'eau s'évapore, le sucre recristallise en poudre blanche.",
        "tip": "L'astuce : garde ton chocolat au sec, vers quinze à dix-huit degrés, sans changements de température. Et pas au frigo !",
        "end": "Tu le savais ? Abonne-toi pour plus de science !",
    }
    CAPS = {"fat": "Blanchiment gras : le beurre de cacao recristallise en surface."}
    SOURCES = ["Blanchiment du chocolat (fat bloom / sugar bloom) : Lonchampt & Hartel, « Fat bloom in chocolate and compound coatings », Eur. J. Lipid Sci. Technol. 106, 241 (2004)",
               "Le chocolat blanchi reste comestible ; conservation conseillée à ≈ 15–18 °C, au sec",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def bar(self, white=False):
        g = VGroup(*[RoundedRectangle(corner_radius=0.1, width=1.3, height=0.9, fill_color="#5D3A1A", fill_opacity=1, stroke_color="#3E2510", stroke_width=4)
                     for _ in range(8)]).arrange_in_grid(4, 2, buff=0.08)
        return g

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            b = self.bar().move_to(UP * 1.4)
            self.play(FadeIn(b, scale=0.7), run_time=0.4)
            self.sfx("pop_bubble", -8)
            spots = VGroup(*[Circle(radius=np.random.uniform(0.15, 0.35), fill_color=WHITE, fill_opacity=0.55, stroke_width=0)
                             .move_to(b.get_center() + [np.random.uniform(-1.1, 1.1), np.random.uniform(-1.6, 1.6), 0]) for _ in range(9)])
            self.play(FadeIn(spots), run_time=0.6)
            self.slam("PAS MOISI !", HOT, UP * 5.4, 84, sound="whoosh_fast")
            self.until(tr, 0.7)
            self.pop(self.chip("tu peux le manger", LIME, BLACK, 48, DOWN * 3.2), sound="pop_hard")
        self.wipe()

        with self.say("fat") as tr:
            self.pop(self.chip("cause n°1 : le gras", SUN, BLACK, 50, UP * 5.2), sound="whoosh_air")
            self.pop(self.emo("thermometer", 1.8).move_to(UP * 3.0), sound="pop_bubble")
            self.until(tr, 0.3)
            self.pop(self.T("beurre de cacao fond…", 50, WHITE).move_to(UP * 0.8), sound="pop_bubble")
            self.until(tr, 0.6)
            self.pop(self.T("…et recristallise en surface", 48, "#FFF5E1").move_to(DOWN * 0.8), sound="pop_hard")
        self.wipe()

        with self.say("sugar") as tr:
            self.pop(self.chip("cause n°2 : l'humidité", SKY, BLACK, 50, UP * 5.2), sound="whoosh_air")
            self.pop(self.emo("droplet", 1.8).move_to(UP * 3.0), sound="liquid_bubble")
            self.until(tr, 0.3)
            self.pop(self.T("l'eau dissout le sucre", 50, WHITE).move_to(UP * 0.8), sound="pop_bubble")
            self.until(tr, 0.7)
            self.pop(self.T("puis il recristallise", 50, "#FFF5E1").move_to(DOWN * 0.8), sound="pop_hard")
        self.wipe()

        with self.say("tip") as tr:
            self.pop(self.chip("au sec, 15–18 °C", LIME, BLACK, 56, UP * 3.4), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.chip("température stable", SUN, BLACK, 50, UP * 1.4), sound="pop_bubble")
            self.until(tr, 0.75)
            self.pop(self.emo("cross_mark", 1.4).move_to(DOWN * 1.2 + LEFT * 2.2), sound="pop_hard")
            self.pop(self.T("frigo", 66, HOT).move_to(DOWN * 1.2 + RIGHT * 0.6), sound=None)
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("face_with_open_mouth", 2.2).move_to(UP * 3.0), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.2), sound="pop_long")
        self.outro(hold=1.8)

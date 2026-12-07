"""French Shorts, batch 5 (winter). Halal audio: voice + natural SFX only.

Facts / sources:
- Salt on roads: NaCl dissolves in the thin liquid film on ice and lowers the freezing point (cryoscopy).
  NaCl-H2O eutectic: -21.1 C at 23.3 wt% NaCl; in practice much less effective below about -10 C.
  Side effect: chlorides speed up corrosion of steel (cars, bridge rebar) and harm roadside plants.
- Heating: ADEME / info.gouv.fr: 1 C lower = about 7 % less heating energy per year; recommended 19 C in living rooms,
  16-17 C at night; heating ~ 2/3 of household energy use (ADEME).
"""
from youth_kit import *
from shorts_fr01 import FrShort

G_ = "#2ED573"


class ShortFrSelRoute(FrShort):
    ACCENT = SKY
    N = {
        "hook": "Pourquoi on met du sel sur les routes en hiver ? Le sel ne réchauffe rien du tout. Il fait mieux que ça.",
        "film": "Sur la glace, il y a toujours une couche d'eau très fine. Le sel s'y dissout, et l'eau salée a beaucoup plus de mal à geler.",
        "point": "L'eau pure gèle à zéro degré. L'eau très salée, elle, peut rester liquide jusqu'à moins vingt et un degrés ! "
                 "C'est la limite théorique.",
        "limit": "Mais en pratique, en dessous d'environ moins dix degrés, le sel devient beaucoup moins efficace. "
                 "Et il a un prix : il fait rouiller les voitures et les ponts, et il abîme les plantes au bord des routes.",
        "end": "La chimie te protège sur la route ! Abonne-toi pour plus de science !",
    }
    CAPS = {"point": "Eau + sel (23 %) : gèle à −21 °C (eutectique NaCl–eau)."}
    SOURCES = ["Diagramme de phases NaCl–H₂O : eutectique à −21,1 °C, 23,3 % de NaCl en masse",
               "Abaissement du point de congélation (cryoscopie)",
               "Les chlorures accélèrent la corrosion de l'acier (véhicules, armatures des ponts)",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            self.pop(self.emo("snowflake", 2.6).move_to(UP * 2.0), sound="whoosh_air")
            self.slam("POURQUOI DU SEL ?", SKY, UP * 5.4, 80, sound="whoosh_fast")
            self.until(tr, 0.45)
            self.pop(self.chip("il ne chauffe rien !", HOT, WHITE, 48, DOWN * 1.2), sound="pop_hard")
            self.until(tr, 0.8)
            self.pop(self.T("il fait mieux…", 54, SUN).move_to(DOWN * 3.2), sound="pop_bubble")
        self.wipe()

        with self.say("film") as tr:
            ice = Rectangle(width=7.6, height=1.6, fill_color="#D6EAF8", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.6)
            film = Rectangle(width=7.6, height=0.25, fill_color=SKY, fill_opacity=0.9, stroke_width=0).next_to(ice, UP, buff=0)
            self.play(FadeIn(ice), run_time=0.4)
            self.pop(self.T("glace", 50, BLACK).move_to(ice), sound="pop_bubble")
            self.until(tr, 0.2)
            self.play(GrowFromEdge(film, LEFT), run_time=0.6)
            self.pop(self.T("fine couche d'eau", 46, SKY).next_to(film, UP, buff=0.3), sound="liquid_bubble")
            self.until(tr, 0.55)
            grains = VGroup(*[Square(side_length=0.22, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to([x, 3.6, 0]) for x in np.linspace(-3, 3, 9)])
            self.play(FadeIn(grains), run_time=0.3)
            self.play(grains.animate.move_to(film.get_center()).set_opacity(0), run_time=0.9)
            self.sfx("pop_bubble", -8)
            self.pop(self.chip("eau salée : gèle beaucoup moins", LIME, BLACK, 42, DOWN * 3.6), sound="pop_hard")
        self.wipe()

        with self.say("point") as tr:
            th = Line(DOWN * 4.0, UP * 3.6, stroke_width=14, color=GREY_B).move_to(LEFT * 3.8 + DOWN * 0.2)
            self.play(Create(th), run_time=0.4)
            def mark(y, txt, col):
                t = Line(LEFT * 0.4, RIGHT * 0.4, color=col, stroke_width=8).move_to(th.get_center() + [0, y, 0])
                return VGroup(t, self.T(txt, 42, col).next_to(t, RIGHT, buff=0.3))
            m0 = mark(2.6, "0 °C : eau pure", SKY)
            m1 = mark(-3.2, "−21 °C : eau très salée", HOT)
            self.pop(m0, sound="pop_bubble")
            self.until(tr, 0.35)
            self.sfx("whoosh_fast", -8)
            self.play(FadeIn(m1, shift=DOWN * 0.5), run_time=0.6)
            self.until(tr, 0.75)
            self.pop(self.chip("limite théorique", SUN, BLACK, 44, UP * 5.2), sound="pop_hard")
        self.wipe()

        with self.say("limit") as tr:
            self.pop(self.chip("efficace jusqu'à ≈ −10 °C", SKY, BLACK, 48, UP * 4.8), sound="pop_hard")
            self.until(tr, 0.42)
            self.pop(self.T("le prix à payer :", 54, WHITE).move_to(UP * 2.6), sound="whoosh_air")
            items = [("rouille des voitures", HOT), ("corrosion des ponts", SUN), ("plantes abîmées", G_)]
            for k, (t, c) in enumerate(items):
                self.until(tr, 0.55 + 0.13 * k)
                self.pop(self.chip(t, c, BLACK, 44, UP * (0.8 - 1.6 * k)), sound="pop_bubble")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("exploding_head", 2.2).move_to(UP * 3.0), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.2), sound="pop_long")
        self.outro(hold=1.8)


class ShortFrChauffage(FrShort):
    ACCENT = HOT
    N = {
        "hook": "Baisser ton chauffage d'un seul degré. Ça change vraiment quelque chose ? Oui : environ sept pour cent d'énergie en moins sur l'année !",
        "why": "Ta maison perd sa chaleur à travers les murs, les fenêtres et le toit. Plus l'écart avec l'extérieur est grand, plus elle en perd. "
               "Un degré de moins, c'est moins de pertes, toute la saison.",
        "reco": "L'ADEME conseille dix-neuf degrés dans les pièces à vivre, et seize à dix-sept degrés la nuit ou quand tu n'es pas là.",
        "big": "Et le chauffage, c'est environ les deux tiers de l'énergie consommée par un foyer. Un petit geste, un gros effet !",
        "end": "Tu chauffes à combien chez toi ? Abonne-toi pour plus de science !",
    }
    CAPS = {"hook": "−1 °C ≈ −7 % d'énergie de chauffage par an (ADEME)."}
    SOURCES = ["ADEME / info.gouv.fr : baisser le chauffage de 1 °C ≈ 7 % d'économie d'énergie par an",
               "ADEME : 19 °C dans les pièces à vivre, 16–17 °C la nuit ou en absence",
               "ADEME : le chauffage ≈ 2/3 de la consommation d'énergie des ménages",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            self.pop(self.emo("thermometer", 2.4).move_to(UP * 3.0), sound="pop_long")
            self.slam("−1 °C", SKY, UP * 0.6, 120, sound="whoosh_fast")
            self.until(tr, 0.6)
            self.slam("≈ −7 % d'énergie", G_, DOWN * 2.2, 84, sound="pop_long")
        self.wipe()

        with self.say("why") as tr:
            house = VGroup(Polygon([-2.4, 0, 0], [2.4, 0, 0], [0, 1.8, 0], fill_color=HOT, fill_opacity=1, stroke_width=0),
                           Rectangle(width=4.0, height=3.0, fill_color="#F5CBA7", fill_opacity=1, stroke_width=0).move_to(DOWN * 1.5)).move_to(UP * 1.4)
            self.play(FadeIn(house, scale=0.7), run_time=0.4)
            self.sfx("pop_bubble", -8)
            self.until(tr, 0.25)
            arrows = VGroup(*[Arrow(house.get_center() + d * 1.6, house.get_center() + d * 3.4, color=HOT, stroke_width=10, buff=0)
                              for d in (LEFT, RIGHT, UP + LEFT * 0.4, UP + RIGHT * 0.4)])
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=1.0)
            self.sfx("whoosh_air", -8)
            self.until(tr, 0.45)
            self.pop(self.chip("plus d'écart = plus de pertes", SUN, BLACK, 44, DOWN * 2.6), sound="pop_hard")
            self.until(tr, 0.78)
            self.pop(self.chip("−1 °C = moins de pertes", G_, BLACK, 44, DOWN * 4.2), sound="pop_bubble")
        self.wipe()

        with self.say("reco") as tr:
            self.pop(self.T("ADEME conseille :", 56, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            self.pop(self.chip("19 °C", G_, BLACK, 110, UP * 2.6), sound="pop_hard")
            self.pop(self.T("pièces à vivre", 46, G_).move_to(UP * 1.0), sound=None)
            self.until(tr, 0.5)
            self.pop(self.chip("16–17 °C", SKY, BLACK, 90, DOWN * 1.4), sound="pop_hard")
            self.pop(self.T("la nuit / en absence", 46, SKY).move_to(DOWN * 3.0), sound=None)
        self.wipe()

        with self.say("big") as tr:
            circ = Circle(radius=2.4, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to(UP * 1.6)
            sec = AnnularSector(inner_radius=0, outer_radius=2.4, angle=TAU * 0.66, start_angle=PI / 2, fill_color=HOT, fill_opacity=1).move_arc_center_to(circ.get_center())
            self.play(FadeIn(circ), run_time=0.3)
            self.play(Create(sec), run_time=1.0)
            self.sfx("pop_long", -8)
            self.pop(self.T("≈ 2/3", 80, WHITE).move_to(circ), sound=None)
            self.pop(self.T("de l'énergie du foyer = chauffage", 44, HOT).move_to(DOWN * 1.8), sound="pop_bubble")
            self.until(tr, 0.65)
            self.slam("petit geste, gros effet", G_, DOWN * 3.8, 64, sound="whoosh_fast")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("thinking_face", 2.2).move_to(UP * 3.2), sound="pop_hard")
            self.pop(self.chip("tu chauffes à combien ?", SUN, BLACK, 44, UP * 0.6), sound=None)
            self.until(tr, 0.45)
            self.pop(self.follow(DOWN * 1.8), sound="pop_long")
        self.outro(hold=1.8)

"""French Shorts, batch 9 (everyday energy & water). Halal audio: voice + natural SFX only.

Facts / sources:
- Shower vs bath: ADEME (agirpourlatransition.ademe.fr): a bath uses at least 150 L (up to ~200 L);
  a quick shower (< 5 min) ~ 35 L with an efficient shower head. Classic shower heads ~ 12-15 L/min, efficient ~ 6-8 L/min.
  Arithmetic: 5 min x 7 L/min = 35 L; 5 min x 12 L/min = 60 L; 15 min x 12 L/min = 180 L (~ a bath).
- Christmas lights: ADEME study (cited by La Poste "Consofute"): string lights run ~178 h over the holiday season.
  100-LED string: ~3.5 to 9.2 W; 100-bulb incandescent string: ~33 W (JeChange, product sheets).
  Arithmetic: 33 W x 178 h = 5.9 kWh; 5 W x 178 h = 0.9 kWh (~ 6-7x less).
"""
from youth_kit import *
from shorts_fr01 import FrShort

G_ = "#2ED573"


class ShortFrDoucheBain(FrShort):
    ACCENT = SKY
    N = {
        "hook": "Douche ou bain : lequel consomme le plus d'eau ? Facile, le bain ! Sauf que… ça dépend de toi.",
        "bath": "Un bain, c'est au moins cent cinquante litres d'eau, et souvent jusqu'à deux cents.",
        "shower": "Une douche, c'est le débit multiplié par le temps. Avec un pommeau économe, environ sept litres par minute : "
                  "cinq minutes, ça fait trente-cinq litres. Avec un pommeau classique, plutôt douze litres par minute : soixante litres.",
        "trap": "Mais une douche de quinze minutes avec un pommeau classique, c'est cent quatre-vingts litres. Autant qu'un bain !",
        "tip": "Le bon combo : une douche de cinq minutes et un pommeau économe. Et en plus, moins d'eau chaude, c'est moins d'énergie.",
        "end": "Toi, tu restes combien de temps sous la douche ? Abonne-toi pour plus de science !",
    }
    CAPS = {"bath": "Bain : 150 à 200 L (ADEME).",
            "shower": "Douche = débit × durée : 7 L/min × 5 min = 35 L ; 12 L/min × 5 min = 60 L."}
    SOURCES = ["ADEME (agirpourlatransition.ademe.fr) : un bain ≈ 150 L minimum, jusqu'à 200 L",
               "ADEME : une douche rapide (< 5 min) ≈ 35 L avec un pommeau économe",
               "Débits typiques : pommeau classique ≈ 12–15 L/min ; pommeau économe ≈ 6–8 L/min",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            self.pop(self.emo("bathtub", 2.4).move_to(UP * 2.4 + LEFT * 1.8), sound="water_splash")
            self.pop(self.emo("droplet", 2.0).move_to(UP * 2.4 + RIGHT * 1.8), sound="pop_bubble")
            self.slam("DOUCHE OU BAIN ?", SKY, UP * 5.4, 80, sound="whoosh_fast")
            self.until(tr, 0.4)
            self.pop(self.chip("le bain, facile !", HOT, WHITE, 52, DOWN * 0.8), sound="pop_hard")
            self.until(tr, 0.75)
            self.pop(self.T("sauf que… ça dépend de toi", 50, SUN).move_to(DOWN * 2.6), sound="pop_bubble")
        self.wipe()

        base_y, unit = -3.8, 0.034
        xs = [-2.9, -0.95, 0.95, 2.9]
        bars = []
        def bar(i, val, col, lab, sub):
            b = Rectangle(width=1.55, height=val * unit, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([xs[i], base_y, 0], aligned_edge=DOWN)
            v = self.T(f"{val} L", 46, col).next_to(b, UP, buff=0.2)
            l = VGroup(self.T(lab, 32, WHITE), self.T(sub, 26, GREY_B)).arrange(DOWN, buff=0.08).next_to([xs[i], base_y, 0], DOWN, buff=0.3)
            return b, v, l
        def show(i, val, col, lab, sub, snd="pop_bubble"):
            b, v, l = bar(i, val, col, lab, sub)
            self.play(GrowFromEdge(b, DOWN), run_time=0.7)
            self.sfx(snd, -8)
            self.pop(v, sound=None); self.pop(l, sound=None)
            return v

        with self.say("bath") as tr:
            self.pop(self.T("litres d'eau", 54, WHITE).move_to(UP * 5.3), sound="whoosh_air")
            self.play(Create(Line([-4.2, base_y, 0], [4.2, base_y, 0], color=GREY_B, stroke_width=4)), run_time=0.3)
            show(0, 150, HOT, "bain", "minimum", "water_splash")
            self.until(tr, 0.55)
            show(1, 200, HOT, "bain", "plein", "pop_hard")
        with self.say("shower") as tr:
            self.pop(self.chip("douche = débit × durée", SUN, BLACK, 40, UP * 4.4), sound="pop_hard")
            self.until(tr, 0.35)
            show(2, 35, G_, "5 min", "économe")
            self.until(tr, 0.75)
            show(3, 60, SKY, "5 min", "classique")
        self.wipe()

        with self.say("trap") as tr:
            self.pop(self.emo("timer_clock", 2.0).move_to(UP * 4.2), sound="tick_soft")
            self.pop(self.T("douche de 15 min", 60, WHITE).move_to(UP * 2.2), sound="whoosh_air")
            self.pop(self.T("12 L/min × 15 min", 54, SKY).move_to(UP * 0.8), sound=None)
            self.until(tr, 0.35)
            self.pop(self.chip("= 180 L", HOT, WHITE, 100, DOWN * 1.2), sound="pop_hard")
            self.until(tr, 0.7)
            self.slam("AUTANT QU'UN BAIN !", SUN, DOWN * 3.6, 72, sound="pop_long")
        self.wipe()

        with self.say("tip") as tr:
            self.pop(self.T("le bon combo", 62, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            self.pop(self.chip("✓ douche de 5 min", G_, BLACK, 54, UP * 2.8), sound="pop_bubble")
            self.until(tr, 0.2)
            self.pop(self.chip("✓ pommeau économe", SKY, BLACK, 54, UP * 1.0), sound="pop_bubble")
            self.until(tr, 0.55)
            self.pop(self.emo("high_voltage", 1.6).move_to(DOWN * 1.2), sound=None)
            self.pop(self.T("moins d'eau chaude = moins d'énergie", 42, SUN).move_to(DOWN * 2.8), sound="pop_hard")
        self.wipe()

        with self.say("end") as tr:
            self.pop(self.emo("stopwatch", 2.2).move_to(UP * 3.0), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.2), sound="pop_long")
        self.outro(hold=1.8)


def garland(n=9, width=7.0, cols=(HOT, SUN, G_, SKY), r=0.22, glow=True):
    pts = [np.array([x, -0.5 * np.cos(np.pi * (x / width) * 2) * 0.6, 0]) for x in np.linspace(-width / 2, width / 2, n)]
    wire = VMobject(stroke_color=GREY_B, stroke_width=4).set_points_smoothly(pts)
    bulbs = VGroup(*[Circle(radius=r, fill_color=cols[k % len(cols)], fill_opacity=1, stroke_width=0).move_to(p + DOWN * 0.25) for k, p in enumerate(pts)])
    g = VGroup(wire, bulbs)
    if glow:
        halo = VGroup(*[Circle(radius=r * 2.2, fill_color=b.get_fill_color(), fill_opacity=0.22, stroke_width=0).move_to(b) for b in bulbs])
        g.add_to_back(halo)
    return g


class ShortFrGuirlandes(FrShort):
    ACCENT = SUN
    N = {
        "hook": "Ta guirlande de Noël allumée tout le mois : ça consomme combien ? Et LED ou ampoules classiques, ça change quoi ?",
        "hours": "D'après une étude de l'ADEME, les guirlandes restent allumées environ cent soixante-dix-huit heures pendant les fêtes.",
        "watts": "Une guirlande de cent ampoules classiques, à incandescence : environ trente-trois watts. La même en LED : entre trois et neuf watts.",
        "calc": "Sur toute la saison, ça donne environ six kilowattheures pour les ampoules classiques, contre moins d'un kilowattheure pour une LED de cinq watts. "
                "Six à sept fois moins !",
        "why": "Pourquoi ? Une ampoule à incandescence chauffe un filament : l'essentiel de l'énergie part en chaleur, pas en lumière. "
               "La LED, elle, transforme bien mieux l'électricité en lumière.",
        "end": "Et chez toi, c'est LED ou old school ? Abonne-toi pour plus de science !",
    }
    CAPS = {"hours": "≈ 178 h d'allumage sur la période des fêtes (étude ADEME).",
            "calc": "33 W × 178 h ≈ 5,9 kWh ; 5 W × 178 h ≈ 0,9 kWh."}
    SOURCES = ["ADEME (citée par La Poste, « Consofute ») : guirlandes allumées ≈ 178 h sur la période des fêtes",
               "Fiches produits (relevé JeChange) : 100 LED ≈ 3,5–9,2 W ; 100 ampoules à incandescence ≈ 33 W",
               "Calcul : énergie (kWh) = puissance (kW) × durée (h)",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            g = garland().move_to(UP * 2.0)
            self.play(Create(g), run_time=0.8)
            self.sfx("pop_bubble", -8)
            self.slam("TA GUIRLANDE", SUN, UP * 5.2, 84, sound="whoosh_fast")
            self.until(tr, 0.3)
            self.pop(self.T("ça consomme combien ?", 56, WHITE).move_to(DOWN * 0.6), sound="pop_bubble")
            self.until(tr, 0.65)
            self.pop(self.chip("LED ou classique ?", HOT, WHITE, 56, DOWN * 2.6), sound="pop_hard")
        self.wipe()

        with self.say("hours") as tr:
            self.pop(self.emo("calendar", 2.2).move_to(UP * 3.6), sound="pop_bubble")
            vt = ValueTracker(0)
            num = always_redraw(lambda: self.T(str(int(round(vt.get_value()))), 150, SUN).move_to(UP * 0.6))
            unit = self.T("heures", 60, WHITE).move_to(DOWN * 0.9)
            self.add(num, unit)
            self.play(vt.animate.set_value(178), run_time=1.6, rate_func=smooth)
            self.sfx("pop_hard", -8)
            self.until(tr, 0.6)
            self.pop(self.chip("pendant les fêtes (ADEME)", SKY, BLACK, 42, DOWN * 2.8), sound="pop_bubble")
        self.wipe()

        with self.say("watts") as tr:
            self.pop(self.T("100 ampoules", 56, WHITE).move_to(UP * 5.2), sound="whoosh_air")
            g1 = garland(cols=("#F5B041",), glow=True).scale(0.8).move_to(UP * 3.2)
            self.play(FadeIn(g1), run_time=0.4)
            self.pop(self.chip("classique ≈ 33 W", HOT, WHITE, 56, UP * 1.4), sound="pop_hard")
            self.until(tr, 0.5)
            g2 = garland(cols=(SKY, G_, SUN, HOT), r=0.14).scale(0.8).move_to(DOWN * 1.0)
            self.play(FadeIn(g2), run_time=0.4)
            self.pop(self.chip("LED ≈ 3 à 9 W", G_, BLACK, 56, DOWN * 2.8), sound="pop_hard")
        self.wipe()

        with self.say("calc") as tr:
            self.pop(self.T("sur toute la saison", 54, WHITE).move_to(UP * 5.3), sound="whoosh_air")
            base_y = -3.4
            self.play(Create(Line([-3.6, base_y, 0], [3.6, base_y, 0], color=GREY_B, stroke_width=4)), run_time=0.3)
            b1 = Rectangle(width=2.2, height=5.9 * 1.15, fill_color=HOT, fill_opacity=1, stroke_width=0).move_to([-1.7, base_y, 0], aligned_edge=DOWN)
            b2 = Rectangle(width=2.2, height=0.9 * 1.15, fill_color=G_, fill_opacity=1, stroke_width=0).move_to([1.7, base_y, 0], aligned_edge=DOWN)
            self.play(GrowFromEdge(b1, DOWN), run_time=0.9)
            self.sfx("pop_long", -8)
            self.pop(self.T("≈ 5,9 kWh", 48, HOT).next_to(b1, UP, buff=0.2), sound=None)
            self.pop(self.T("classique", 38, WHITE).next_to(b1, DOWN, buff=0.25), sound=None)
            self.until(tr, 0.45)
            self.play(GrowFromEdge(b2, DOWN), run_time=0.6)
            self.sfx("pop_bubble", -8)
            self.pop(self.T("≈ 0,9 kWh", 48, G_).next_to(b2, UP, buff=0.2), sound=None)
            self.pop(self.T("LED 5 W", 38, WHITE).next_to(b2, DOWN, buff=0.25), sound=None)
            self.until(tr, 0.8)
            self.pop(self.chip("6 à 7× moins !", SUN, BLACK, 40, RIGHT * 1.95 + UP * 0.8), sound="pop_hard")
        self.wipe()

        with self.say("why") as tr:
            self.pop(self.emo("light_bulb", 2.2).move_to(UP * 4.0), sound="pop_bubble")
            self.pop(self.T("incandescence", 54, HOT).move_to(UP * 2.0), sound=None)
            self.until(tr, 0.2)
            self.pop(self.chip("l'essentiel part en chaleur", HOT, WHITE, 46, UP * 0.6), sound="pop_hard")
            self.pop(self.emo("fire", 1.2).move_to(DOWN * 0.9), sound=None)
            self.until(tr, 0.62)
            self.pop(self.T("LED", 64, G_).move_to(DOWN * 2.4), sound="whoosh_air")
            self.pop(self.chip("bien plus de lumière par watt", G_, BLACK, 44, DOWN * 3.8), sound="pop_bubble")
        self.wipe()

        with self.say("end") as tr:
            self.pop(garland().scale(0.8).move_to(UP * 3.0), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.2), sound="pop_long")
        self.outro(hold=1.8)

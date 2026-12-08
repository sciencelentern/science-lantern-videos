"""French Shorts, batch 8 (December). Halal audio: voice + natural SFX only.

Facts / sources:
- Christmas tree: Carbon Trust (UK): 2 m artificial tree ~ 40 kg CO2e (mostly manufacture, oil-based plastic);
  2 m real tree without roots ~ 3.5 kg CO2e if chipped / replanted / burned, ~ 16 kg CO2e if sent to landfill (methane).
  Artificial tree must be reused ~10+ years (Carbon Trust range 7-20 depending on weight/materials);
  ADEME (agirpourlatransition.ademe.fr): keep an artificial tree at least 20 years; prefer a tree grown in France.
- Fogged glasses: condensation below the dew point. Air at 20 C, 50 % RH -> dew point ~ 9.3 C (Magnus formula).
"""
from youth_kit import *
from shorts_fr01 import FrShort

G_ = "#2ED573"
PINE = "#1E8449"


def tree(h=4.0, col=PINE):
    parts = VGroup()
    for k, w in enumerate((3.0, 2.3, 1.6)):
        y = -h / 2 + 0.6 + k * h * 0.26
        parts.add(Polygon([-w / 2, y, 0], [w / 2, y, 0], [0, y + h * 0.42, 0], fill_color=col, fill_opacity=1, stroke_width=0))
    trunk = Rectangle(width=0.5, height=0.6, fill_color="#7E5109", fill_opacity=1, stroke_width=0).move_to([0, -h / 2 + 0.3, 0])
    return VGroup(trunk, parts)


class ShortFrSapin(FrShort):
    ACCENT = G_
    N = {
        "hook": "Sapin naturel ou sapin en plastique : lequel est le plus écolo ? La réponse dépend du nombre d'années où tu le gardes !",
        "plastic": "Un sapin artificiel de deux mètres, c'est environ quarante kilos de CO2, surtout à cause de sa fabrication, avec du plastique issu du pétrole.",
        "real": "Un vrai sapin de deux mètres : environ trois kilos et demi, s'il est broyé, replanté ou brûlé après les fêtes. "
                "Mais jeté à la décharge, il pourrit et dégage du méthane : environ seize kilos.",
        "years": "Divise les quarante kilos du sapin en plastique par dix ans : quatre kilos par an. "
                 "Il faut donc le garder au moins dix ans pour faire jeu égal. L'ADEME conseille même vingt ans !",
        "tips": "Le bon réflexe : un sapin cultivé en France, près de chez toi, déposé en point de collecte pour être broyé. "
                "Ou un sapin artificiel, gardé très, très longtemps.",
        "end": "Toi, c'est naturel ou plastique ? Abonne-toi pour plus de science !",
    }
    CAPS = {"plastic": "Sapin artificiel 2 m ≈ 40 kg CO₂e (Carbon Trust).",
            "real": "Vrai sapin 2 m : ≈ 3,5 kg CO₂e broyé ; ≈ 16 kg en décharge."}
    SOURCES = ["Carbon Trust : sapin artificiel 2 m ≈ 40 kg CO₂e ; vrai sapin 2 m ≈ 3,5 kg (broyé/replanté/brûlé), ≈ 16 kg (décharge)",
               "Carbon Trust : réutiliser un sapin artificiel 7 à 20 ans selon son poids et ses matériaux",
               "ADEME (agirpourlatransition.ademe.fr) : garder un sapin artificiel au moins 20 ans ; préférer un sapin cultivé en France",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            t1 = tree(4.2, PINE).move_to(LEFT * 2.2 + UP * 1.4)
            t2 = tree(4.2, "#58D68D").move_to(RIGHT * 2.2 + UP * 1.4)
            self.slam("NATUREL OU PLASTIQUE ?", G_, UP * 5.4, 72, sound="whoosh_fast")
            self.play(FadeIn(t1, scale=0.6), FadeIn(t2, scale=0.6), run_time=0.5)
            self.sfx("pop_bubble", -8)
            self.pop(self.T("naturel", 46, WHITE).next_to(t1, DOWN, buff=0.3), sound=None)
            self.pop(self.T("plastique", 46, WHITE).next_to(t2, DOWN, buff=0.3), sound=None)
            self.until(tr, 0.6)
            self.pop(self.chip("ça dépend des années !", SUN, BLACK, 48, DOWN * 3.4), sound="pop_hard")
        self.wipe()

        # bar chart, shared across plastic / real
        base_y, x0, unit = -3.6, [-2.6, 0.0, 2.6], 0.16
        def bar(i, val, col, lab, sub):
            b = Rectangle(width=1.9, height=max(val * unit, 0.05), fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([x0[i], base_y, 0], aligned_edge=DOWN)
            v = self.T(f"{val:g} kg".replace(".", ","), 50, col).next_to(b, UP, buff=0.2)
            l = VGroup(self.T(lab, 34, WHITE), self.T(sub, 28, GREY_B)).arrange(DOWN, buff=0.1).next_to([x0[i], base_y, 0], DOWN, buff=0.3)
            return b, v, l
        with self.say("plastic") as tr:
            self.pop(self.T("CO₂ pour un sapin de 2 m", 50, WHITE).move_to(UP * 5.2), sound="whoosh_air")
            axis = Line([-4, base_y, 0], [4, base_y, 0], color=GREY_B, stroke_width=4)
            self.play(Create(axis), run_time=0.3)
            b, v, l = bar(0, 40, HOT, "plastique", "fabrication")
            self.play(GrowFromEdge(b, DOWN), run_time=0.9)
            self.sfx("pop_long", -8)
            self.pop(v, sound=None); self.pop(l, sound=None)
            self.until(tr, 0.7)
            self.pop(self.chip("plastique issu du pétrole", SUN, BLACK, 40, UP * 3.8 + RIGHT * 1.4), sound="pop_bubble")
        with self.say("real") as tr:
            b2, v2, l2 = bar(2, 3.5, G_, "naturel", "broyé")
            self.play(GrowFromEdge(b2, DOWN), run_time=0.6)
            self.sfx("pop_bubble", -8)
            self.pop(v2, sound=None); self.pop(l2, sound=None)
            self.until(tr, 0.55)
            b1, v1, l1 = bar(1, 16, "#F39C12", "naturel", "décharge")
            self.play(GrowFromEdge(b1, DOWN), run_time=0.7)
            self.sfx("pop_hard", -8)
            self.pop(v1, sound=None); self.pop(l1, sound=None)
            self.pop(self.emo("warning", 1.1).next_to(v1, UP, buff=0.2), sound=None)
        self.wipe()

        with self.say("years") as tr:
            self.pop(self.T("sapin plastique", 54, HOT).move_to(UP * 5.0), sound="whoosh_air")
            eq = self.T("40 kg ÷ 10 ans", 80, WHITE).move_to(UP * 3.0)
            self.pop(eq, sound="pop_bubble")
            self.until(tr, 0.2)
            self.pop(self.chip("≈ 4 kg / an", HOT, WHITE, 80, UP * 1.0), sound="pop_hard")
            self.pop(self.T("≈ vrai sapin broyé (3,5 kg)", 46, G_).move_to(DOWN * 0.8), sound=None)
            self.until(tr, 0.55)
            self.pop(self.chip("au moins 10 ans", SUN, BLACK, 64, DOWN * 2.6), sound="pop_hard")
            self.until(tr, 0.8)
            self.pop(self.chip("ADEME : 20 ans !", G_, BLACK, 64, DOWN * 4.4), sound="pop_long")
        self.wipe()

        with self.say("tips") as tr:
            self.pop(self.T("le bon réflexe", 60, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            items = [("sapin cultivé en France", G_), ("près de chez toi", SKY), ("broyé après les fêtes", SUN)]
            for k, (t, c) in enumerate(items):
                self.until(tr, 0.08 + 0.17 * k)
                self.pop(self.chip("✓ " + t, c, BLACK, 46, UP * (3.0 - 1.7 * k)), sound="pop_bubble")
            self.until(tr, 0.72)
            self.pop(self.T("ou un plastique gardé très longtemps", 44, HOT).move_to(DOWN * 2.6), sound="pop_hard")
        self.wipe()

        with self.say("end") as tr:
            self.pop(tree(4.0, PINE).move_to(UP * 2.6), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.8), sound="pop_long")
        self.outro(hold=1.8)


def glasses(col=WHITE, fog=False):
    l = Circle(radius=1.2, stroke_color=col, stroke_width=14).move_to(LEFT * 1.6)
    r = Circle(radius=1.2, stroke_color=col, stroke_width=14).move_to(RIGHT * 1.6)
    if fog:
        for c in (l, r):
            c.set_fill("#EAF2F8", opacity=0.92)
    bridge = ArcBetweenPoints(LEFT * 0.4 + UP * 0.2, RIGHT * 0.4 + UP * 0.2, angle=-PI / 2, stroke_color=col, stroke_width=12)
    arms = VGroup(Line(LEFT * 2.8 + UP * 0.3, LEFT * 3.6 + UP * 0.6, stroke_color=col, stroke_width=12),
                  Line(RIGHT * 2.8 + UP * 0.3, RIGHT * 3.6 + UP * 0.6, stroke_color=col, stroke_width=12))
    return VGroup(l, r, bridge, arms)


class ShortFrBuee(FrShort):
    ACCENT = SKY
    N = {
        "hook": "Tu rentres du froid et paf : tes lunettes deviennent toutes blanches ! Mais pourquoi ?",
        "air": "L'air de la pièce contient de la vapeur d'eau, invisible. Et plus l'air est froid, moins il peut en garder.",
        "fog": "Tes lunettes arrivent du dehors, à zéro degré par exemple. L'air chaud qui les touche se refroidit d'un coup, "
               "et sa vapeur se transforme en minuscules gouttelettes : c'est la buée.",
        "dew": "Dans une pièce à vingt degrés et cinquante pour cent d'humidité, ça arrive dès qu'une surface est sous les neuf degrés environ. "
               "C'est le point de rosée.",
        "same": "C'est pareil pour les vitres en hiver, ou le miroir après la douche. Et dès que le verre se réchauffe, la buée s'évapore.",
        "end": "Toi aussi tu portes des lunettes ? Abonne-toi pour plus de science !",
    }
    CAPS = {"dew": "20 °C, 50 % d'humidité → point de rosée ≈ 9 °C."}
    SOURCES = ["Condensation au point de rosée (thermodynamique de l'air humide)",
               "Formule de Magnus : air à 20 °C et 50 % d'humidité relative → point de rosée ≈ 9,3 °C",
               "Emoji : Microsoft Fluent Emoji (MIT)"]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            g = glasses(WHITE).move_to(UP * 1.6)
            self.pop(self.emo("cold_face", 1.8).move_to(UP * 4.6), sound="pop_bubble")
            self.play(FadeIn(g, scale=0.7), run_time=0.4)
            self.until(tr, 0.35)
            gf = glasses(WHITE, fog=True).move_to(g)
            self.sfx("whoosh_air", -6)
            self.play(Transform(g, gf), run_time=0.6)
            self.slam("POURQUOI ?", SKY, DOWN * 2.2, 96, sound="pop_hard")
        self.wipe()

        with self.say("air") as tr:
            room = RoundedRectangle(corner_radius=0.3, width=7.4, height=6.0, stroke_color=SUN, stroke_width=6).move_to(UP * 1.4)
            self.play(Create(room), run_time=0.4)
            self.pop(self.T("air à 20 °C", 50, SUN).next_to(room, UP, buff=0.3), sound="pop_bubble")
            dots = VGroup(*[Dot(radius=0.09, color=SKY).move_to(room.get_center() + [np.random.uniform(-3.2, 3.2), np.random.uniform(-2.6, 2.6), 0])
                            for _ in range(40)])
            self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.03), run_time=1.0)
            self.pop(self.T("vapeur d'eau invisible", 44, SKY).move_to(DOWN * 2.4), sound=None)
            self.until(tr, 0.55)
            self.pop(self.chip("air froid = garde moins de vapeur", SKY, BLACK, 42, DOWN * 4.0), sound="pop_hard")
        self.wipe()

        with self.say("fog") as tr:
            g = glasses(SKY).move_to(UP * 2.6)
            self.play(FadeIn(g), run_time=0.3)
            self.pop(self.chip("verre à 0 °C", SKY, BLACK, 50, UP * 5.2), sound="pop_bubble")
            dots = VGroup(*[Dot(radius=0.1, color=SUN).move_to([x, -2.4, 0]) for x in np.linspace(-3, 3, 13)])
            self.play(FadeIn(dots), run_time=0.3)
            self.pop(self.T("air chaud", 44, SUN).move_to(DOWN * 3.4), sound=None)
            self.until(tr, 0.45)
            self.sfx("whoosh_air", -8)
            self.play(dots.animate.move_to(g.get_center()).set_color(WHITE).scale(0.6), run_time=1.0)
            gf = glasses(SKY, fog=True).move_to(g)
            self.play(Transform(g, gf), FadeOut(dots), run_time=0.5)
            self.sfx("liquid_bubble", -8)
            self.pop(self.chip("vapeur → gouttelettes = buée", G_, BLACK, 44, DOWN * 0.6), sound="pop_hard")
        self.wipe()

        with self.say("dew") as tr:
            th = Line(DOWN * 3.6, UP * 3.2, stroke_width=14, color=GREY_B).move_to(LEFT * 3.4 + UP * 0.2)
            self.play(Create(th), run_time=0.4)
            def mark(y, txt, col):
                t = Line(LEFT * 0.4, RIGHT * 0.4, color=col, stroke_width=8).move_to(th.get_center() + [0, y, 0])
                return VGroup(t, self.T(txt, 44, col).next_to(t, RIGHT, buff=0.3))
            self.pop(mark(2.8, "20 °C : la pièce", SUN), sound="pop_bubble")
            self.pop(self.T("50 % d'humidité", 40, WHITE).move_to(UP * 5.0), sound=None)
            self.until(tr, 0.4)
            m = mark(-0.2, "≈ 9 °C : buée !", SKY)
            self.pop(m, sound="pop_hard")
            self.pop(self.chip("point de rosée", G_, BLACK, 56, DOWN * 4.4), sound="pop_long")
        self.wipe()

        with self.say("same") as tr:
            self.pop(self.T("pareil pour…", 58, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            self.pop(self.chip("les vitres en hiver", SKY, BLACK, 50, UP * 3.0), sound="pop_bubble")
            self.until(tr, 0.25)
            self.pop(self.emo("bathtub", 1.6).move_to(UP * 1.0 + LEFT * 2.6), sound=None)
            self.pop(self.chip("le miroir après la douche", SUN, BLACK, 44, UP * 1.0 + RIGHT * 0.8), sound="pop_bubble")
            self.until(tr, 0.65)
            g = glasses(WHITE, fog=True).scale(0.8).move_to(DOWN * 2.4)
            self.add(g)
            self.play(Transform(g, glasses(WHITE).scale(0.8).move_to(DOWN * 2.4)), run_time=1.2)
            self.pop(self.T("verre réchauffé = buée partie", 44, G_).move_to(DOWN * 4.4), sound="pop_bubble")
        self.wipe()

        with self.say("end") as tr:
            self.pop(glasses(SKY).scale(0.8).move_to(UP * 2.8), sound="pop_hard")
            self.until(tr, 0.4)
            self.pop(self.follow(DOWN * 1.8), sound="pop_long")
        self.outro(hold=1.8)

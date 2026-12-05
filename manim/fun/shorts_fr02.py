"""French Shorts, batch 2: energy & CO2. Halal audio: voice + natural sound effects, no music. Voice: Edge fr-FR-DeniseNeural.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_fr02.py ShortFrElecCO2

Data: IPCC AR5 WG III (2014), Annex III, life-cycle emissions, median g CO2eq/kWh:
  coal (pulverised) 820, gas (combined cycle) 490, biomass (dedicated) 230, solar PV utility 48, solar PV rooftop 41,
  geothermal 38, concentrated solar 27, hydropower 24, nuclear 12, wind offshore 12, wind onshore 11.
  820 / 12 = 68 -> "près de 70 fois moins".
"""
from youth_kit import *
from shorts_fr01 import FrShort

DATA = [("Charbon", 820, "#5D6D7E"), ("Gaz", 490, "#E67E22"), ("Biomasse", 230, "#A0522D"), ("Solaire", 48, "#F4D03F"),
        ("Géothermie", 38, "#E74C3C"), ("Hydraulique", 24, "#3498DB"), ("Nucléaire", 12, "#AF7AC5"), ("Éolien", 11, "#2ED573")]


class ShortFrElecCO2(FrShort):
    ACCENT = "#2ED573"
    N = {
        "hook": "Quelle électricité émet le moins de CO2 ? Spoiler : ce n'est peut-être pas celle que tu crois.",
        "how": "On compte tout le cycle de vie : construction, combustible, fonctionnement et démantèlement. "
               "En grammes de CO2 par kilowattheure.",
        "fossil": "Le charbon : huit cent vingt grammes. Le gaz : quatre cent quatre-vingt-dix.",
        "mid": "La biomasse : deux cent trente. Le solaire : environ quarante-huit. La géothermie : trente-huit. "
               "L'hydraulique : vingt-quatre.",
        "low": "Et tout en bas, presque à égalité : le nucléaire, douze, et l'éolien, onze. Près de soixante-dix fois "
               "moins que le charbon !",
        "fr": "C'est pour ça que l'électricité française, surtout nucléaire, hydraulique et éolienne, est parmi les moins "
              "carbonées d'Europe.",
        "end": "Surpris ? Dis-le en commentaire. Abonne-toi pour plus de science !",
    }
    CAPS = {
        "how": "Cycle de vie complet, en g de CO₂ équivalent par kWh (médianes GIEC 2014).",
        "low": "Nucléaire 12 g, éolien 11 g : près de 70 fois moins que le charbon (820 g).",
    }
    SOURCES = [
        "GIEC (IPCC), AR5 Groupe III (2014), Annexe III : émissions sur le cycle de vie, médianes en g CO₂eq/kWh",
        "Solaire = photovoltaïque en centrale (toiture : 41 g) ; éolien = terrestre (en mer : 12 g)",
        "Emoji : Microsoft Fluent Emoji (MIT)",
    ]

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            b = self.emo("light_bulb", 2.6).move_to(UP * 1.6)
            self.pop(b, sound="whoosh_air")
            self.slam("LE MOINS DE CO₂ ?", "#2ED573", UP * 4.8, 78, sound="pop_long")
            self.until(tr, 0.55)
            self.pop(self.chip("pas celle que tu crois…", SUN, BLACK, 44, DOWN * 1.8), sound="pop_hard")
            q = self.emo("thinking_face", 1.8).move_to(DOWN * 4.0)
            self.pop(q, sound="pop_bubble")
        self.wipe()

        with self.say("how") as tr:
            steps = ["construction", "combustible", "fonctionnement", "démantèlement"]
            col = VGroup(*[self.chip(s, c, BLACK, 42, ORIGIN) for s, c in zip(steps, [SKY, SUN, LIME, HOT])]).arrange(DOWN, buff=0.4).move_to(UP * 1.6)
            self.pop(self.T("tout le cycle de vie", 60, WHITE).move_to(UP * 5.0), sound="whoosh_air")
            for i, c in enumerate(col):
                self.until(tr, 0.12 + 0.14 * i)
                self.pop(c, sound="pop_bubble")
            self.until(tr, 0.75)
            u = self.T("g de CO₂ / kWh", 70, "#2ED573").move_to(DOWN * 3.4)
            self.pop(u, sound="pop_hard")
        self.wipe()

        # bar chart that stays for fossil / mid / low
        x0, wmax, top, gap = -3.9, 6.0, 5.6, 1.45
        rows = []
        for i, (nm, v, c) in enumerate(DATA):
            y = top - i * gap
            lab = self.T(nm, 44, WHITE, BOLD).move_to([x0, y + 0.38, 0], aligned_edge=LEFT)
            bar = Rectangle(width=max(0.06, wmax * v / 820), height=0.52, fill_color=c, fill_opacity=1, stroke_width=0)
            bar.move_to([x0, y - 0.22, 0], aligned_edge=LEFT)
            val = self.T(f"{v} g", 46, c).next_to(bar, RIGHT, buff=0.2)
            rows.append((lab, bar, val))
        base = Line([x0, top + 0.9, 0], [x0, top - 7.5 * gap, 0], stroke_color=GREY_B, stroke_width=3)

        def show(i, sound="pop_hard"):
            lab, bar, val = rows[i]
            self.sfx(sound, -9)
            self.play(FadeIn(lab, shift=RIGHT * 0.2), GrowFromEdge(bar, LEFT), run_time=0.6)
            self.play(FadeIn(val, scale=1.3), run_time=0.2)

        with self.say("fossil") as tr:
            self.play(Create(base), run_time=0.3)
            show(0)
            self.until(tr, 0.5)
            show(1)
        with self.say("mid") as tr:
            for k, f in zip(range(2, 6), (0.0, 0.28, 0.55, 0.78)):
                self.until(tr, f)
                show(k, "pop_bubble")
        with self.say("low") as tr:
            self.until(tr, 0.3)
            show(6, "pop_long")
            self.until(tr, 0.5)
            show(7, "pop_long")
            self.until(tr, 0.72)
            self.slam("≈ 70× MOINS", "#2ED573", DOWN * 6.0, 80, sound="whoosh_fast")
        self.wipe()

        with self.say("fr") as tr:
            fl = VGroup(*[Rectangle(width=1.2, height=2.4, fill_color=c, fill_opacity=1, stroke_width=0) for c in ("#0055A4", WHITE, "#EF4135")]).arrange(RIGHT, buff=0).move_to(UP * 3.6)
            self.play(FadeIn(fl, scale=0.6), run_time=0.4)
            self.sfx("whoosh_air", -8)
            mix = VGroup(*[self.chip(s, c, BLACK, 40, ORIGIN) for s, c in (("nucléaire", "#AF7AC5"), ("hydraulique", "#3498DB"), ("éolien", "#2ED573"))]).arrange(RIGHT, buff=0.25).move_to(UP * 0.8)
            self.fit(mix)
            self.until(tr, 0.2)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in mix], lag_ratio=0.25), run_time=0.9)
            self.sfx("pop_bubble", -8)
            self.until(tr, 0.6)
            t = self.T("parmi les moins carbonées\nd'Europe", 54, "#2ED573").move_to(DOWN * 2.2)
            self.fit(t)
            self.pop(t, sound="pop_long")
        self.wipe()

        with self.say("end") as tr:
            s = self.emo("exploding_head", 2.2).move_to(UP * 3.2)
            self.pop(s, sound="pop_hard")
            self.pop(self.chip("Surpris ? Dis-le en commentaire", SUN, BLACK, 38, UP * 0.6), sound=None)
            self.until(tr, 0.5)
            self.pop(self.follow(DOWN * 1.8), sound="pop_long")
        self.outro(hold=1.8)

"""FR history Short: Marie Curie, du hangar au Panthéon. Images: AI-generated (Perchance) by the channel, in assets/history/curie.
Halal audio: voice + soft natural whooshes only.

Facts / sources: Musée Curie; nobelprize.org (Marie Curie facts); BnF (Curie manuscripts kept in lead-lined boxes);
Centre des monuments nationaux (Panthéon, 1995).
- arrived Paris Nov 1891 (b. 7 Nov 1867 -> 24); women barred from university in Russian-ruled Poland
- licence ès sciences physiques 1893, ranked first; married Pierre 1895
- shed at ESPCI (rue Lhomond); tonnes of pitchblende; polonium (July 1898, named for Poland), radium (Dec 1898)
- Nobel Physics 1903 (with Pierre Curie and Henri Becquerel), first woman laureate; Nobel Chemistry 1911 alone
- Pierre killed 1906 (street accident); she took over his course: first woman to teach at the Sorbonne
- WWI: radiology cars ("petites Curies"); learned to drive
- died 1934 (aplastic anaemia, likely radiation); Panthéon 1995, first woman for her own merits
"""
from youth_kit import *
from shorts_fr01 import FrShort

IMG = ROOT / "assets" / "history" / "curie"
U = 16 / 768          # scene units per pixel of the 512x768 original


class ShortFrCurie(FrShort):
    ACCENT = SUN
    N = {
        "hook": "Ses cahiers de laboratoire sont encore radioactifs aujourd'hui, plus d'un siècle après. Voici l'histoire de Marie Curie.",
        "arrive": "Mille huit cent quatre-vingt-onze. Maria Skłodowska, vingt-quatre ans, quitte Varsovie pour Paris. "
                  "Dans la Pologne de l'époque, les femmes n'ont pas le droit d'aller à l'université.",
        "etudes": "Elle vit dans une petite chambre glaciale sous les toits, et étudie sans relâche. "
                  "En mille huit cent quatre-vingt-treize, elle obtient sa licence de physique… première de sa promotion.",
        "pierre": "En mille huit cent quatre-vingt-quinze, elle épouse le physicien Pierre Curie. Ils vont travailler ensemble.",
        "hangar": "Leur laboratoire ? Un vieux hangar, glacial l'hiver, étouffant l'été, à l'École de physique et chimie de Paris.",
        "pech": "Pendant des années, Marie traite des tonnes de pechblende, un minerai d'uranium, en remuant d'énormes chaudrons.",
        "decouverte": "En mille huit cent quatre-vingt-dix-huit, ils découvrent deux nouveaux éléments : le polonium, "
                      "nommé en l'honneur de la Pologne, et le radium, qui brille dans le noir.",
        "nobel": "Mille neuf cent trois : prix Nobel de physique, avec Pierre et Henri Becquerel. C'est la première femme prix Nobel. "
                 "Mille neuf cent onze : un deuxième Nobel, en chimie, seule.",
        "sorbonne": "Entre les deux, en mille neuf cent six, Pierre meurt dans un accident. Marie reprend son cours, "
                    "et devient la première femme à enseigner à la Sorbonne.",
        "guerre": "Pendant la Première Guerre mondiale, elle équipe des voitures de radiologie, les petites Curies, "
                  "pour soigner les blessés près du front. Elle apprend même à conduire.",
        "fin": "Elle meurt en mille neuf cent trente-quatre, sans doute à cause des radiations. En mille neuf cent quatre-vingt-quinze, "
               "elle entre au Panthéon : la première femme honorée pour ses propres mérites. Et ses cahiers sont toujours rangés dans des boîtes en plomb.",
        "end": "Abonne-toi pour plus d'histoires de science !",
    }
    SOURCES = [
        "Musée Curie (Paris) : biographie de Marie Curie",
        "nobelprize.org : Marie Curie, prix Nobel de physique 1903 et de chimie 1911",
        "BnF : manuscrits de Marie et Pierre Curie (conservés dans des boîtes plombées)",
        "Centre des monuments nationaux : entrée au Panthéon (1995)",
        "Illustrations générées par IA (Perchance) ; voix générée par IA",
    ]

    def img(self, name, focus, s):
        m = ImageMobject(str(IMG / f"{name}.jpg")).set_height(16).scale(s)
        fx, fy = focus
        m.shift(-np.array([(fx - 256) * U * s, -(fy - 384) * U * s, 0]))
        return m

    def scene(self, key, name, focus=(256, 384), s0=1.05, s1=1.18, chip=None, chip_col=SUN, extra=None):
        m = self.img(name, focus, s0)
        self.sfx("whoosh_air", -14)
        self.play(FadeIn(m), run_time=0.5)
        with self.say(key) as tr:
            anims = [m.animate.scale(s1 / s0, about_point=ORIGIN)]
            dur = max(1.0, tr.duration - 0.2)
            if chip:
                c = self.chip(chip, chip_col, BLACK, 44, UP * 5.4)
                self.play(FadeIn(c, scale=0.5), run_time=0.3)
            else:
                c = None
            self.play(*anims, run_time=dur, rate_func=linear) if not extra else self._with_extra(anims, dur, extra, tr)
        out = [m] + ([c] if c else []) + list(self.mobjects_extra)
        self.play(*[FadeOut(o) for o in out], run_time=0.4)
        self.mobjects_extra = []

    mobjects_extra = []

    def _with_extra(self, anims, dur, extra, tr):
        # extra: list of (frac, mobject) chips popped during the zoom
        t0 = self.renderer.time
        self.play(*anims, run_time=dur * extra[0][0], rate_func=linear)
        done = dur * extra[0][0]
        for i, (f, mob) in enumerate(extra):
            self.pop(mob, sound="pop_bubble")
            self.mobjects_extra.append(mob)
            nxt = extra[i + 1][0] if i + 1 < len(extra) else 1.0
            seg = max(0.1, dur * (nxt - f) - 0.35)
            self.wait(seg)

    def construct(self):
        self.setup_lecture()
        self.add(Rectangle(width=20, height=30, fill_color=BLACK, fill_opacity=1, stroke_width=0))
        self.scene("hook", "04", (256, 384), 1.0, 1.12)
        self.scene("arrive", "10", (250, 250), 1.7, 1.9, "1891 · Varsovie → Paris")
        self.scene("etudes", "09", (230, 420), 1.05, 1.2, "1893 · licence de physique")
        self.scene("pierre", "05", (256, 330), 1.05, 1.2, "1895 · Pierre Curie")
        self.scene("hangar", "07", (256, 380), 1.0, 1.12, "un hangar, rue Lhomond")
        self.scene("pech", "06", (220, 420), 1.15, 1.32, "des tonnes de pechblende")
        self.scene("decouverte", "04", (210, 330), 1.45, 1.65, "1898",
                   extra=[(0.35, self.chip("polonium (Po)", SKY, BLACK, 46, DOWN * 3.6)),
                          (0.65, self.chip("radium (Ra)", "#2ED573", BLACK, 46, DOWN * 4.8))])
        self.scene("nobel", "03", (300, 432), 2.2, 2.45, None,
                   extra=[(0.05, self.chip("1903 · Nobel de physique", SUN, BLACK, 42, UP * 5.4)),
                          (0.62, self.chip("1911 · Nobel de chimie", SUN, BLACK, 42, UP * 4.2))])
        self.scene("sorbonne", "08", (256, 330), 1.1, 1.25, "1906 · 1re femme prof à la Sorbonne")
        self.scene("guerre", "02", (370, 400), 1.5, 1.68, "1914 · les « petites Curies »")
        self.scene("fin", "01", (256, 384), 1.0, 1.12, "1995 · Panthéon")
        with self.say("end") as tr:
            self.pop(self.emo("sparkles", 2.0).move_to(UP * 2.4), sound="pop_hard")
            self.pop(self.follow(DOWN * 0.6), sound="pop_long")
        self.outro(hold=2.0)

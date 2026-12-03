"""Fun science for everyone, episode 01: Why does a spoon bend but a mug break? (16:9, EN / FR / AR)

Popular-science companion to lecture 01 (atoms & bonding): no jargon, cartoon atoms, everyday objects.

    cd manim/fun
    manim fun01_spoon_mug.py FunSpoonMugEN      # Kokoro af_heart
    manim fun01_spoon_mug.py FunSpoonMugFR      # Edge fr-FR-HenriNeural
    manim fun01_spoon_mug.py FunSpoonMugAR      # Edge ar-SA-HamedNeural, Tajawal
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from lecture_kit import LectureScene, rt, stamp, GOLD, RED_M, GREEN_M, BLUE_M

PLUS, MINUS, METAL, ELEC = "#A569BD", "#48C9B0", "#F5B041", "#5DADE2"
SILVER, CREAM, ORANGE = "#C0C6CC", "#F0E6D2", "#F39C12"

S = {
    "en": dict(
        hook="Drop a metal spoon and a ceramic mug on the kitchen floor. The spoon? Clink. It survives, maybe a little bent. "
             "The mug? Smash! Same fall, same floor. So why such different endings?",
        title="The answer is hiding somewhere very, very small. Let's shrink down and find out!",
        shrink="Shrink a million times. Then a thousand times more. Everything around you, the spoon, the mug, even you, "
               "is made of tiny balls called atoms. And atoms don't like being alone. They hold on to each other. "
               "The secret is how they hold on.",
        mug1="Let's visit the mug first. Its atoms come in two teams: plus and minus. Opposites attract, so every plus sits "
             "next to a minus, in a very strict pattern, like a checkerboard. They grip each other really tightly. "
             "That's why a mug is so hard.",
        mug2="But watch what happens when the mug hits the floor. One row of atoms gets pushed sideways, just a little. "
             "Suddenly, plus faces plus, and minus faces minus. They can't stand each other! They push apart, and… crack. "
             "The mug breaks.",
        spoon1="Now the spoon. Metal atoms are generous. Each one lets go of a few electrons, tiny particles, and throws them "
               "into a shared pool. The atoms float in this sea of electrons, and the sea glues them all together. "
               "It's like a party where everybody shares the snacks.",
        spoon2="So when the spoon hits the floor and a row of atoms slides, nobody fights. The electron glue is still "
               "everywhere, and the atoms just hold on in their new spots. The metal bends instead of breaking. "
               "Engineers call this ductility. You can call it being flexible.",
        bonus="That shared sea gives metals two more superpowers. The electrons can travel, so metals carry electricity, "
              "and heat. That's why a metal spoon in hot tea warms up so fast. And they bounce light back, "
              "which is why metals shine.",
        plastic="And plastic? Its atoms form long chains, like spaghetti. Each chain is strong, but the chains only stick to "
                "each other weakly. Warm them up, and they slide apart. That's why a plastic bottle goes soft in a hot car.",
        facts="One last fun fact. How tightly atoms hold on also decides when things melt. Mercury holds on so weakly that "
              "it's a liquid metal at room temperature. Tungsten holds on so strongly that it melts above three thousand "
              "four hundred degrees, about three times hotter than lava. That's why it was used in old light bulbs.",
        recap="So next time something breaks or bends, remember: it's all about how atoms hold hands. "
              "Strict partners crack. Generous sharers bend. Spaghetti goes soft.",
        next="Next time: how atoms stack together, like oranges at the market. See you there, on The Science Lantern!",
        L=dict(bends="bends", breaks="breaks", t1="Why does a spoon bend…", t2="…but a mug breaks?", atoms="atoms",
               mug="MUG: strict partners", ouch="Ouch!", crack="CRACK!", spoon="SPOON: shared electrons",
               sea="sea of electrons", bend="BENDS!", elec="electricity", heat="heat", shine="shine",
               plastic="PLASTIC: spaghetti chains", weak="weak links", hg="Mercury", lava="Lava", w="Tungsten",
               melts="melts at", r1="strict partners", r1b="crack", r2="generous sharers", r2b="bend",
               r3="spaghetti chains", r3b="go soft", nxt="Next: atoms stacked like oranges", room="room temp."),
    ),
    "fr": dict(
        hook="Laissez tomber une cuillère en métal et un mug en céramique sur le carrelage. La cuillère ? Cling. Elle survit, "
             "à peine tordue. Le mug ? Crac, en mille morceaux ! Même chute, même sol. Alors pourquoi des fins si différentes ?",
        title="La réponse se cache dans quelque chose de tout, tout petit. Rétrécissons pour aller voir !",
        shrink="Rétrécissons un million de fois. Puis encore mille fois. Tout ce qui vous entoure, la cuillère, le mug, et même "
               "vous, est fait de minuscules billes appelées atomes. Et les atomes n'aiment pas être seuls. Ils se tiennent "
               "les uns aux autres. Le secret, c'est la façon dont ils se tiennent.",
        mug1="Commençons par le mug. Ses atomes forment deux équipes : les plus et les moins. Les contraires s'attirent, alors "
             "chaque plus se place à côté d'un moins, dans un ordre très strict, comme un damier. Ils se serrent très fort. "
             "C'est pour ça qu'un mug est si dur.",
        mug2="Mais regardez ce qui se passe quand le mug touche le sol. Une rangée d'atomes est poussée sur le côté, juste un "
             "peu. Soudain, un plus se retrouve face à un plus, et un moins face à un moins. Ils ne se supportent pas ! "
             "Ils se repoussent, et… crac. Le mug se casse.",
        spoon1="Passons à la cuillère. Les atomes de métal sont généreux. Chacun lâche quelques électrons, de minuscules "
               "particules, et les jette dans une piscine commune. Les atomes flottent dans cette mer d'électrons, qui les "
               "colle tous ensemble. C'est comme une fête où tout le monde partage les bonbons.",
        spoon2="Alors quand la cuillère tombe et qu'une rangée d'atomes glisse, personne ne se dispute. La colle d'électrons "
               "est toujours là, et les atomes restent accrochés à leur nouvelle place. Le métal se plie au lieu de casser. "
               "Les ingénieurs appellent ça la ductilité. Vous pouvez simplement dire : il est souple.",
        bonus="Cette mer d'électrons donne aux métaux deux autres super-pouvoirs. Les électrons peuvent voyager, donc les "
              "métaux conduisent l'électricité, et la chaleur. C'est pour ça qu'une cuillère dans un thé chaud chauffe si "
              "vite. Et ils renvoient la lumière : c'est pour ça que les métaux brillent.",
        plastic="Et le plastique ? Ses atomes forment de longues chaînes, comme des spaghettis. Chaque chaîne est solide, mais "
                "les chaînes collent à peine les unes aux autres. Chauffez-les, et elles glissent. C'est pour ça qu'une "
                "bouteille en plastique ramollit dans une voiture en plein soleil.",
        facts="Un dernier fait amusant. La force avec laquelle les atomes se tiennent décide aussi quand un matériau fond. "
              "Le mercure se tient si faiblement que c'est un métal liquide à température ambiante. Le tungstène se tient "
              "si fort qu'il fond au-delà de trois mille quatre cents degrés, environ trois fois plus chaud que la lave. "
              "C'est pour ça qu'on l'utilisait dans les vieilles ampoules.",
        recap="Alors, la prochaine fois que quelque chose casse ou se plie, souvenez-vous : tout dépend de la façon dont les "
              "atomes se tiennent la main. Les partenaires stricts cassent. Les partageurs généreux se plient. "
              "Les spaghettis ramollissent.",
        next="La prochaine fois : comment les atomes s'empilent, comme des oranges au marché. À bientôt, sur The Science Lantern !",
        L=dict(bends="se plie", breaks="se casse", t1="Pourquoi une cuillère se plie…", t2="…mais un mug se casse ?",
               atoms="atomes", mug="MUG : partenaires stricts", ouch="Aïe !", crack="CRAC !",
               spoon="CUILLÈRE : électrons partagés", sea="mer d'électrons", bend="SE PLIE !", elec="électricité",
               heat="chaleur", shine="brillance", plastic="PLASTIQUE : chaînes spaghetti", weak="liens faibles",
               hg="Mercure", lava="Lave", w="Tungstène", melts="fond à", r1="partenaires stricts", r1b="cassent",
               r2="partageurs généreux", r2b="se plient", r3="chaînes spaghetti", r3b="ramollissent",
               nxt="Prochain épisode : des atomes empilés comme des oranges", room="temp. ambiante"),
    ),
    "ar": dict(
        hook="أسقِط ملعقةً معدنيةً وكوبًا من الخزف على أرضية المطبخ. الملعقة؟ ترنّ وتنجو، وربما تنحني قليلًا. "
             "أمّا الكوب؟ فيتحطّم إلى قطع! السقطة نفسها، والأرض نفسها. فلماذا اختلفت النهاية؟",
        title="الجواب مختبئٌ في شيءٍ صغيرٍ جدًّا جدًّا. هيّا نصغُر لنكتشفه!",
        shrink="لنصغُر مليون مرّة، ثمّ ألف مرّة أخرى. كلّ ما حولك، الملعقة والكوب، بل وأنت أيضًا، مصنوعٌ من كراتٍ صغيرةٍ جدًّا "
               "تُسمّى الذرّات. والذرّات لا تحبّ الوحدة، فهي تتمسّك ببعضها. والسرّ كلّه في طريقة تمسّكها.",
        mug1="لنبدأ بالكوب. ذرّاته فريقان: موجب وسالب. والمختلفان يتجاذبان، لذلك يجلس كلّ موجبٍ بجانب سالب، في ترتيبٍ صارمٍ "
             "مثل رقعة الشطرنج. وهي تتمسّك ببعضها بقوّةٍ كبيرة، ولهذا الكوب صلبٌ جدًّا.",
        mug2="لكن انظر ماذا يحدث عندما يصطدم الكوب بالأرض. يُدفَع صفٌّ من الذرّات إلى الجانب قليلًا فقط. وفجأةً يصبح الموجب "
             "أمام الموجب، والسالب أمام السالب. إنّهما لا يطيقان بعضهما! فيتنافران، و... طَق! ينكسر الكوب.",
        spoon1="والآن الملعقة. ذرّات المعدن كريمة. كلّ ذرّةٍ تتخلّى عن بعض إلكتروناتها، وهي جسيماتٌ صغيرةٌ جدًّا، وترميها في "
               "بركةٍ مشتركة. فتسبح الذرّات في بحرٍ من الإلكترونات يلصقها جميعًا ببعضها. الأمر يشبه حفلةً يتقاسم فيها الجميع الحلوى.",
        spoon2="لذلك عندما تسقط الملعقة وينزلق صفٌّ من الذرّات، لا يتشاجر أحد. فغراء الإلكترونات ما زال في كلّ مكان، والذرّات "
               "تتمسّك ببعضها في أماكنها الجديدة. فينحني المعدن بدلًا من أن ينكسر. يسمّي المهندسون ذلك المطيليّة، "
               "ويمكنك أن تقول ببساطة: إنّه مرن.",
        bonus="وبحر الإلكترونات هذا يمنح المعادن قوّتين خارقتين أُخريين. فالإلكترونات تستطيع التنقّل، لذلك تنقل المعادن الكهرباء "
              "والحرارة. ولهذا تسخن الملعقة بسرعة في الشاي الساخن. كما أنّها تعكس الضوء، ولهذا تلمع المعادن.",
        plastic="وماذا عن البلاستيك؟ ذرّاته تشكّل سلاسل طويلة مثل المعكرونة. كلّ سلسلةٍ قويّة، لكنّ السلاسل تلتصق ببعضها "
                "التصاقًا ضعيفًا. سخّنها فتنزلق بعيدًا عن بعضها. ولهذا تلين القارورة البلاستيكيّة في سيّارةٍ تحت الشمس.",
        facts="معلومةٌ طريفةٌ أخيرة. قوّة تمسّك الذرّات تحدّد أيضًا متى تنصهر المادّة. الزئبق يتمسّك بضعفٍ شديد، لذلك هو معدنٌ "
              "سائلٌ في درجة حرارة الغرفة. أمّا التنغستن فيتمسّك بقوّةٍ هائلة، فلا ينصهر إلّا فوق ثلاثة آلاف وأربعمئة درجة، "
              "أي أسخن من الحمم البركانيّة بثلاث مرّاتٍ تقريبًا. ولهذا استُخدم في المصابيح القديمة.",
        recap="إذن، في المرّة القادمة التي ينكسر فيها شيءٌ أو ينحني، تذكّر: الأمر كلّه يتعلّق بطريقة إمساك الذرّات بأيدي "
              "بعضها. الشركاء الصارمون ينكسرون، والكرماء المتشاركون ينحنون، والمعكرونة تلين.",
        next="في المرّة القادمة: كيف تتراصّ الذرّات معًا مثل البرتقال في السوق. نلقاكم هناك، على قناة فانوس العلوم!",
        L=dict(bends="تنحني", breaks="ينكسر", t1="لماذا تنحني الملعقة…", t2="…بينما ينكسر الكوب؟", atoms="ذرّات",
               mug="الكوب: شركاء صارمون", ouch="آخ!", crack="طَق!", spoon="الملعقة: إلكترونات مشتركة",
               sea="بحر الإلكترونات", bend="ينحني!", elec="كهرباء", heat="حرارة", shine="لمعان",
               plastic="البلاستيك: سلاسل معكرونة", weak="روابط ضعيفة", hg="الزئبق", lava="الحمم", w="التنغستن",
               melts="ينصهر عند", r1="شركاء صارمون", r1b="ينكسرون", r2="كرماء متشاركون", r2b="ينحنون",
               r3="سلاسل معكرونة", r3b="تلين", nxt="الحلقة القادمة: ذرّات تتراصّ مثل البرتقال", room="حرارة الغرفة"),
    ),
}

# Algerian Darja, read by the author (see scripts/fun-01_spoon-vs-mug_AR-DZ.md); on-screen labels in Darja.
S["dz"] = dict(
    hook="طيّح مْعَلْقة تاع الحديد وطاسة تاع الفخّار في الكوزينة… المعلقة؟ تِنْ! والو، يمكن تتعوّج شويّة برك. "
         "الطاسة؟ طرااااخ! ولّات بوزل. نفس الطيحة، نفس الكارو… علاش هذي عاشت وهذيك ماتت؟ الله يرحمها.",
    title="الجواب مخبّي في حاجة صغيرة بزّاف بزّاف… أرواحو نصغرو ونشوفو واش راهو صاري!",
    shrink="نصغرو مليون خطرة… ومن بعد ألف خطرة زيادة. كلّش لي داير بيك: المعلقة، الطاسة، وحتى نتا، مصنوع من كويرات "
           "صغار بزّاف سمّاوهم الذرّات. والذرّات ما يحبّوش يقعدو وحدهم… كيما الجزايريين في القهوة. "
           "ديما شادّين في بعضاهم. والسرّ كامل في كيفاش شادّين.",
    L=dict(S["ar"]["L"], bends="تتعوّج", breaks="تتكسّر", t1="علاش المعلقة تتعوّج…", t2="…والطاسة تتكسّر؟",
           atoms="ذرّات", mug="الطاسة: شركاء صارمين", ouch="آيّا!", crack="طاق!", spoon="المعلقة: إلكترونات للجميع",
           bend="تتعوّج!", r1="الصارمين", r1b="يتكسّرو", r2="الكرام", r2b="يتعوّجو", r3="السباڨيتي", r3b="تولّي رطبة"),
)


# ---- cartoon pieces -------------------------------------------------------------------------------------------
def buddy(r, color, sign=None, center=ORIGIN):
    c = np.array(center, float)
    body = Circle(r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(c)
    eyes = VGroup()
    for sx in (-1, 1):
        e = Circle(r * 0.2, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(c + np.array([sx * 0.32 * r, 0.22 * r, 0]))
        eyes.add(e, Dot(e.get_center() + np.array([0, -0.04 * r, 0]), radius=r * 0.09, color=BLACK))
    mouth = Arc(radius=0.36 * r, start_angle=PI * 1.2, angle=PI * 0.6, stroke_color=BLACK, stroke_width=max(2, 6 * r)).move_to(c + DOWN * 0.3 * r)
    g = VGroup(body, eyes, mouth)
    if sign:
        badge = VGroup(Circle(r * 0.3, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                       Text(sign, font="Inter", weight=HEAVY, font_size=int(70 * r), color=BLACK))
        badge[1].move_to(badge[0])
        g.add(badge.move_to(c + np.array([0.72 * r, 0.72 * r, 0])))
    g.body, g.mouth, g.r = body, mouth, r
    return g


def frown(b):
    r, c = b.r, b.body.get_center()
    m = Arc(radius=0.36 * r, start_angle=PI * 0.2, angle=PI * 0.6, stroke_color=BLACK, stroke_width=max(2, 6 * r)).move_to(c + DOWN * 0.42 * r)
    brows = VGroup(Line(c + np.array([-0.55 * r, 0.62 * r, 0]), c + np.array([-0.12 * r, 0.45 * r, 0])),
                   Line(c + np.array([0.55 * r, 0.62 * r, 0]), c + np.array([0.12 * r, 0.45 * r, 0]))).set_stroke(BLACK, max(2, 7 * r))
    return m, brows


def spoon(c=ORIGIN):
    c = np.array(c, float)
    bowl = Ellipse(width=0.95, height=1.35, fill_color=SILVER, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(c + DOWN * 1.0)
    handle = RoundedRectangle(width=0.24, height=2.4, corner_radius=0.12, fill_color=SILVER, fill_opacity=1, stroke_width=0).move_to(c + UP * 0.85)
    shine = Arc(radius=0.3, start_angle=PI * 0.6, angle=PI * 0.5, stroke_color=WHITE, stroke_width=4).move_to(c + DOWN * 0.85 + LEFT * 0.15)
    g = VGroup(handle, bowl, shine)
    g.handle = handle
    return g


def mug(c=ORIGIN):
    c = np.array(c, float)
    body = RoundedRectangle(width=1.6, height=1.8, corner_radius=0.18, fill_color=CREAM, fill_opacity=1, stroke_width=0).move_to(c)
    band = Rectangle(width=1.6, height=0.28, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(c + UP * 0.35)
    handle = Arc(radius=0.48, start_angle=-PI / 2, angle=PI, stroke_color=CREAM, stroke_width=16).move_to(c + RIGHT * 0.95)
    return VGroup(handle, body, band)


def shards(c):
    c = np.array(c, float)
    pts = [[(-0.8, 0.9), (0.0, 0.9), (-0.2, 0.1), (-0.8, 0.3)], [(0.0, 0.9), (0.8, 0.9), (0.8, 0.0), (-0.2, 0.1)],
           [(-0.8, 0.3), (-0.2, 0.1), (-0.4, -0.9), (-0.8, -0.9)], [(-0.2, 0.1), (0.8, 0.0), (0.8, -0.9), (-0.4, -0.9)]]
    return VGroup(*[Polygon(*[c + np.array([x, y, 0]) for x, y in p], fill_color=CREAM, fill_opacity=1, stroke_color="#C9BFA8", stroke_width=2) for p in pts])


def bolt(c, color=GOLD, s=1.0):
    p = [(-0.15, 0.6), (0.3, 0.6), (0.05, 0.1), (0.35, 0.1), (-0.25, -0.65), (-0.05, -0.1), (-0.35, -0.1)]
    return Polygon(*[np.array(c) + s * np.array([x, y, 0]) for x, y in p], fill_color=color, fill_opacity=1, stroke_width=0)


def teacup(c):
    c = np.array(c, float)
    cup = Polygon(c + np.array([-0.6, 0.3, 0]), c + np.array([0.6, 0.3, 0]), c + np.array([0.45, -0.45, 0]), c + np.array([-0.45, -0.45, 0]),
                  fill_color=CREAM, fill_opacity=1, stroke_width=0)
    tea = Rectangle(width=1.1, height=0.1, fill_color="#A04000", fill_opacity=1, stroke_width=0).move_to(c + UP * 0.26)
    sp = RoundedRectangle(width=0.12, height=1.3, corner_radius=0.06, fill_color=RED_M, fill_opacity=1, stroke_width=0).rotate(-0.4).move_to(c + np.array([0.25, 0.75, 0]))
    steam = VGroup(*[FunctionGraph(lambda y: 0.08 * np.sin(8 * y), x_range=[0, 0.7], color=GREY_B, stroke_width=3).rotate(PI / 2).move_to(c + np.array([x, 1.05, 0])) for x in (-0.3, -0.05)])
    return VGroup(sp, cup, tea, steam)


def sparkle(c, color=WHITE, s=0.6):
    c = np.array(c, float)
    pts = []
    for k in range(8):
        a = PI / 2 + k * PI / 4
        rr = s if k % 2 == 0 else s * 0.28
        pts.append(c + rr * np.array([np.cos(a), np.sin(a), 0]))
    return Polygon(*pts, fill_color=color, fill_opacity=1, stroke_width=0)


def sun(c):
    c = np.array(c, float)
    rays = VGroup(*[Line(c + 0.55 * np.array([np.cos(a), np.sin(a), 0]), c + 0.85 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=GOLD, stroke_width=6) for a in np.linspace(0, TAU, 9)[:-1]])
    return VGroup(rays, Circle(0.42, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(c))


def bulb(c):
    c = np.array(c, float)
    glass = Circle(0.42, fill_color="#FFF3B0", fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(c + UP * 0.2)
    base = Rectangle(width=0.36, height=0.3, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to(c + DOWN * 0.32)
    fil = VMobject(stroke_color=ORANGE, stroke_width=4).set_points_as_corners([c + np.array([x, 0.2 + 0.08 * (-1) ** k, 0]) for k, x in enumerate(np.linspace(-0.18, 0.18, 7))])
    return VGroup(glass, base, fil)


def chain(y, x0=-3.9, n=14, dx=0.55, col=GREEN_M, phase=0.0):
    pts = [np.array([x0 + k * dx, y + 0.2 * np.sin(1.3 * k + phase), 0]) for k in range(n)]
    line = VMobject(stroke_color=col, stroke_width=7).set_points_smoothly(pts)
    return VGroup(line, *[Dot(p, radius=0.09, color=WHITE) for p in pts]), pts


class FunSpoonMug(LectureScene):
    LANG = "en"
    STOP_AFTER = None
    CAP_LEN = 60
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018)",
               "M.F. Ashby & D.R.H. Jones, Engineering Materials 1, 5th ed., Butterworth-Heinemann (2019)",
               "Melting points: CRC Handbook of Chemistry and Physics, 97th ed. (2016)"]

    def voices(self):
        from kokoro_service import KokoroService
        return KokoroService(voice="af_heart", speed=1.0)

    def T(self, key, size=32, color=WHITE, weight=BOLD):
        txt = self.L[key]
        if self.LANG in ("ar", "dz", "arv"):
            return MarkupText(txt, font="Tajawal", font_size=int(size * 1.15), color=color, weight=weight)
        return Text(txt, font="Inter", font_size=size, color=color, weight=weight)

    def stamp(self, key, color, size):
        if self.LANG in ("ar", "dz", "arv"):
            t = MarkupText(self.L[key], font="Tajawal", font_size=int(size * 1.1), color=color, weight=HEAVY)
        else:
            t = Text(self.L[key], font="Inter", font_size=size, color=color, weight=HEAVY)
        return VGroup(t, SurroundingRectangle(t, color=color, buff=0.14, stroke_width=6)).rotate(-8 * DEGREES)

    def setup_lecture(self):
        self.L = S[self.LANG]["L"]
        self.N = {k: v for k, v in S[self.LANG].items() if k != "L"}
        self.CAPS = {}
        super().setup_lecture()
        self.set_speech_service(self.voices())

    def wipe(self, rtime=0.5):
        mobs = [m for m in self.mobjects]
        for m in mobs:
            m.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rtime)

    def construct(self):
        self.setup_lecture()
        L, T = self.L, self.T

        # ---- 1. spoon & mug fall --------------------------------------------------------------------------------
        floor = VGroup(Line(LEFT * 7, RIGHT * 7, stroke_color=GREY_B, stroke_width=4).move_to(DOWN * 2.0),
                       *[Line([x, -2.0, 0], [x - 0.4, -2.6, 0], stroke_color=GREY_D, stroke_width=2) for x in np.arange(-6.5, 7, 1.0)])
        sp = spoon(LEFT * 3.2 + UP * 1.9)
        mg = mug(RIGHT * 3.2 + UP * 1.9)
        with self.say("hook") as t:
            self.play(FadeIn(floor), FadeIn(sp), FadeIn(mg), run_time=0.8)
            self.play(sp.animate.rotate(-PI / 2).move_to(LEFT * 3.2 + DOWN * 1.72), run_time=0.8, rate_func=rate_functions.ease_in_quad)
            self.play(Rotate(sp.handle, -0.35, about_point=sp.handle.get_left()), Wiggle(sp, scale_value=1.05, rotation_angle=0.03), run_time=0.7)
            self.play(FadeIn(T("bends", 36, GREEN_M).move_to(LEFT * 3.2 + UP * 0.2), shift=UP * 0.2), run_time=0.5)
            self.wait(rt(t.duration * 0.25 - 2.0, 0))
            self.play(mg.animate.move_to(RIGHT * 3.2 + DOWN * 1.1), run_time=0.6, rate_func=rate_functions.ease_in_quad)
            sh = shards(RIGHT * 3.2 + DOWN * 1.1)
            self.remove(mg)
            self.add(sh)
            self.play(sh[0].animate.shift(LEFT * 0.9 + DOWN * 0.3).rotate(0.6), sh[1].animate.shift(RIGHT * 1.0 + DOWN * 0.2).rotate(-0.7),
                      sh[2].animate.shift(LEFT * 0.5 + DOWN * 0.05).rotate(0.3), sh[3].animate.shift(RIGHT * 0.4).rotate(-0.2), run_time=0.5)
            self.play(FadeIn(T("breaks", 36, RED_M).move_to(RIGHT * 3.2 + UP * 0.6), shift=UP * 0.2), run_time=0.5)
            self.wait(rt(t.duration * 0.25, 0))
            q = Text("?", font="Inter", weight=HEAVY, font_size=160, color=GOLD).move_to(UP * 0.6)
            self.play(GrowFromCenter(q), run_time=0.6)

        # ---- title --------------------------------------------------------------------------------------------------
        t1 = T("t1", 60, WHITE, HEAVY)
        t2 = T("t2", 60, GOLD, HEAVY)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.35).move_to(UP * 0.4)
        for m in title:
            if m.width > 12.5:
                m.scale_to_fit_width(12.5)
        with self.say("title") as t:
            self.wipe()
            self.play(FadeIn(t1, shift=UP * 0.2), run_time=0.7)
            self.play(FadeIn(t2, shift=UP * 0.2), run_time=0.7)

        # ---- 2. shrink -------------------------------------------------------------------------------------------
        lens = Circle(0.3, stroke_color=GOLD, stroke_width=10).move_to(UP * 0.2)
        counter = [Text(s, font="Inter", weight=HEAVY, font_size=44, color=GOLD) for s in ("× 1 000", "× 1 000 000", "× 1 000 000 000")]
        for c_ in counter:
            c_.move_to(UP * 3.1)
        grid = VGroup()
        for j in range(3):
            for i in range(5):
                grid.add(buddy(0.32, METAL, None, np.array([-1.7 + i * 0.85, -0.65 + j * 0.85, 0])))
        hands = VGroup()
        for j in range(3):
            for i in range(4):
                hands.add(Line(np.array([-1.7 + 0.85 * i + 0.32, -0.65 + 0.85 * j, 0]), np.array([-1.7 + 0.85 * i + 0.53, -0.65 + 0.85 * j, 0]), stroke_color=WHITE, stroke_width=5))
        for j in range(2):
            for i in range(5):
                hands.add(Line(np.array([-1.7 + 0.85 * i, -0.65 + 0.85 * j + 0.32, 0]), np.array([-1.7 + 0.85 * i, -0.65 + 0.85 * j + 0.53, 0]), stroke_color=WHITE, stroke_width=5))
        atl = T("atoms", 34, METAL).move_to(RIGHT * 4.3 + UP * 0.1)
        with self.say("shrink") as t:
            self.wipe()
            self.play(GrowFromCenter(lens), FadeIn(counter[0]), run_time=0.6)
            self.play(lens.animate.scale(4.5), Transform(counter[0], counter[1]), run_time=1.2)
            self.play(lens.animate.scale(2.45 / 1.35), Transform(counter[0], counter[2]), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(b, scale=0.4) for b in grid], lag_ratio=0.06), FadeIn(atl), run_time=1.6)
            self.wait(rt(t.duration * 0.55 - 4.6, 0))
            self.play(Create(hands), run_time=1.2)
            self.play(LaggedStart(*[Wiggle(b, scale_value=1.1, rotation_angle=0.05) for b in grid], lag_ratio=0.04), run_time=1.6)

        if self.STOP_AFTER == "shrink":        # short test cut (first three beats)
            self.wait(0.8)
            return

        # ---- 3. the mug: strict partners ------------------------------------------------------------------------
        a = 0.95
        cer = VGroup()
        for j in range(4):
            for i in range(7):
                plus = (i + j) % 2 == 0
                cer.add(buddy(0.3 if plus else 0.4, PLUS if plus else MINUS, "+" if plus else "−", np.array([-3.4 + i * a, -1.75 + j * a, 0])))
        grip = VGroup(*[Line(cer[k].get_center(), cer[k + 1].get_center(), stroke_color=WHITE, stroke_width=3, stroke_opacity=0.5)
                        for k in range(len(cer) - 1) if (k + 1) % 7 != 0])
        mtag = T("mug", 34, MINUS).to_edge(UP, buff=0.45).shift(LEFT * 1.6)
        with self.say("mug1") as t:
            self.wipe()
            mi = mug(RIGHT * 4.9 + DOWN * 0.5).scale(0.8)
            self.play(FadeIn(mtag), FadeIn(mi), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(b, scale=0.4) for b in cer], lag_ratio=0.03), run_time=2.0)
            self.wait(rt(t.duration * 0.55 - 2.6, 0))
            self.play(Create(grip), run_time=0.8)
            self.bring_to_front(cer)
            self.play(cer.animate.scale(0.96), run_time=0.4, rate_func=there_and_back)

        top = VGroup(*[cer[j * 7 + i] for j in (2, 3) for i in range(7)])
        with self.say("mug2") as t:
            self.play(FadeOut(grip), run_time=0.4)
            self.wait(rt(t.duration * 0.2, 0))
            self.play(top.animate.shift(RIGHT * a), run_time=1.0)
            anims, brows = [], VGroup()
            for k in list(range(7, 14)) + list(range(14, 21)):
                m, br = frown(cer[k])
                anims.append(Transform(cer[k].mouth, m))
                brows.add(br)
            self.play(*anims, FadeIn(brows), run_time=0.6)
            ouch = VGroup(*[T("ouch", 28, RED_M, HEAVY).move_to(np.array([-2.0 + 2.2 * i, -0.3, 0]) + UP * 0.02) for i in range(3)])
            for o in ouch:
                o.add_background_rectangle(color=BLACK, opacity=0.75, buff=0.08)
            self.play(LaggedStart(*[FadeIn(o, scale=0.5) for o in ouch], lag_ratio=0.25), run_time=0.8)
            self.wait(rt(t.duration * 0.25, 0))
            brows_top = VGroup(*brows[7:])
            self.play(VGroup(top, brows_top).animate.shift(UP * 0.9 + RIGHT * 0.3).rotate(0.08), FadeOut(ouch), run_time=0.6)
            self.play(FadeIn(self.stamp("crack", RED_M, 64).move_to(RIGHT * 4.7 + UP * 1.6), scale=1.4), run_time=0.4)

        # ---- 4. the spoon: generous sharers ------------------------------------------------------------------------
        mc = DOWN * 0.25
        pool = RoundedRectangle(width=7.6, height=3.9, corner_radius=0.35, fill_color=ELEC, fill_opacity=0.2, stroke_color=ELEC, stroke_width=3).move_to(mc)
        met = VGroup()
        for j in range(4):
            for i in range(8):
                met.add(buddy(0.32, METAL, None, mc + np.array([-3.15 + 0.9 * i, -1.35 + 0.9 * j, 0])))
        rng = np.random.default_rng(4)
        es = VGroup(*[Dot(mc + np.array([rng.uniform(-3.6, 3.6), rng.uniform(-1.75, 1.75), 0]), radius=0.06, color=WHITE) for _ in range(70)])
        for d in es:
            d.v = rng.normal(0, 1, 2)

        def jiggle(m, dt):
            for d in m:
                d.v += rng.normal(0, 3.0, 2) * dt
                d.v *= 0.97
                p = d.get_center() + np.array([d.v[0], d.v[1], 0]) * dt * 1.2
                if abs(p[0] - mc[0]) > 3.7:
                    d.v[0] *= -1
                if abs(p[1] - mc[1]) > 1.85:
                    d.v[1] *= -1
                p[0] = np.clip(p[0], mc[0] - 3.7, mc[0] + 3.7)
                p[1] = np.clip(p[1], mc[1] - 1.85, mc[1] + 1.85)
                d.move_to(p)

        stag = T("spoon", 34, METAL).to_edge(UP, buff=0.45).shift(LEFT * 1.6)
        seal = T("sea", 28, ELEC).next_to(pool, UP, buff=0.15)
        with self.say("spoon1") as t:
            self.wipe()
            self.play(FadeIn(stag), LaggedStart(*[FadeIn(b, scale=0.4) for b in met], lag_ratio=0.03), run_time=1.8)
            self.wait(rt(t.duration * 0.3 - 1.8, 0))
            self.add(es)
            es.add_updater(jiggle)
            self.play(FadeIn(pool), FadeIn(es), FadeIn(seal), run_time=1.2)
            self.bring_to_front(met)
            self.wait(rt(t.duration * 0.35, 0))
            self.play(LaggedStart(*[Wiggle(b, scale_value=1.08, rotation_angle=0.04) for b in met], lag_ratio=0.02), run_time=1.6)

        mtop = VGroup(*[met[j * 8 + i] for j in (2, 3) for i in range(8)])
        with self.say("spoon2") as t:
            self.wait(rt(t.duration * 0.15, 0))
            self.play(mtop.animate.shift(RIGHT * 0.9), run_time=1.6)
            self.play(LaggedStart(*[b.animate.scale(1.12) for b in mtop], lag_ratio=0.03), run_time=0.8, rate_func=there_and_back)
            self.play(FadeIn(self.stamp("bend", GREEN_M, 58).move_to(RIGHT * 4.9 + UP * 2.3), scale=1.4), run_time=0.4)

        # ---- bonus: superpowers ----------------------------------------------------------------------------------------------
        cols = [-4.2, 0.0, 4.2]
        icons = VGroup(bolt([cols[0], 0.6, 0], GOLD, 1.6), teacup(np.array([cols[1], 0.3, 0])),
                       VGroup(sparkle([cols[2], 0.6, 0], WHITE, 0.9), sparkle([cols[2] + 0.8, 1.3, 0], GOLD, 0.35), sparkle([cols[2] - 0.8, 0.0, 0], ELEC, 0.3)))
        labs = VGroup(T("elec", 34, GOLD), T("heat", 34, RED_M), T("shine", 34, WHITE))
        for l_, x in zip(labs, cols):
            l_.move_to([x, -1.6, 0])
        with self.say("bonus") as t:
            self.wipe()
            self.play(GrowFromCenter(icons[0]), FadeIn(labs[0]), run_time=0.8)
            self.wait(rt(t.duration * 0.3 - 0.8, 0))
            self.play(FadeIn(icons[1], shift=UP * 0.2), FadeIn(labs[1]), run_time=0.8)
            self.wait(rt(t.duration * 0.3 - 0.8, 0))
            self.play(LaggedStart(*[GrowFromCenter(s_) for s_ in icons[2]], lag_ratio=0.2), FadeIn(labs[2]), run_time=0.8)
            self.play(Rotate(icons[2][0], PI / 4), run_time=0.8)

        # ---- plastic: spaghetti --------------------------------------------------------------------------------------------
        ch = [chain(y, phase=ph) for y, ph in ((1.3, 0.0), (0.2, 1.1), (-0.9, 2.2))]
        chains = VGroup(*[c[0] for c in ch])
        links = VGroup()
        for (c1, p1), (c2, p2) in zip(ch[:-1], ch[1:]):
            for k in range(1, 14, 3):
                links.add(DashedLine(p1[k] + DOWN * 0.12, p2[k] + UP * 0.12, color=GREY_B, dash_length=0.08, stroke_width=3))
        ptag = T("plastic", 34, GREEN_M).to_edge(UP, buff=0.45).shift(LEFT * 1.6)
        wl = T("weak", 28, GREY_A).move_to(DOWN * 1.9)
        sn = sun(RIGHT * 5.4 + UP * 1.0)
        with self.say("plastic") as t:
            self.wipe()
            self.play(FadeIn(ptag), LaggedStart(*[Create(c[0]) for c in ch], lag_ratio=0.3), run_time=1.6)
            self.play(LaggedStart(*[FadeIn(d) for c in ch for d in c[0][1:]], lag_ratio=0.01), run_time=0.6)
            self.wait(rt(t.duration * 0.3 - 2.2, 0))
            self.play(Create(links), FadeIn(wl), run_time=1.0)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeIn(sn, scale=0.5), Rotate(sn[0], PI / 4), run_time=1.0)
            self.play(chains[0].animate.shift(UP * 0.35 + LEFT * 0.3), chains[2].animate.shift(DOWN * 0.35 + RIGHT * 0.3),
                      links.animate.set_opacity(0.0), chains.animate.set_color(GREEN_M), run_time=1.6)

        # ---- melting fun facts -------------------------------------------------------------------------------------------------
        nl = NumberLine(x_range=[-500, 3800, 1000], length=11.5, color=GREY_B, include_numbers=False, stroke_width=4).move_to(DOWN * 0.9)
        grad = VGroup(*[Line(nl.n2p(v), nl.n2p(v + 100), stroke_width=14, stroke_color=interpolate_color(ManimColor(ELEC), ManimColor(RED_M), (v + 500) / 4300))
                        for v in range(-500, 3700, 100)])

        def mark(v, name, val, color, icon, up=1.0):
            p = nl.n2p(v)
            tick = Line(p + DOWN * 0.25, p + UP * 0.25, stroke_color=WHITE, stroke_width=4)
            nm = self.T(name, 28, color, HEAVY)
            vv = Text(val, font="Inter", weight=BOLD, font_size=26, color=WHITE)
            lab = VGroup(nm, vv).arrange(DOWN, buff=0.1).next_to(p, DOWN, buff=0.4)
            icon.move_to(p + UP * up)
            return VGroup(tick, lab, icon)

        drop = VGroup(Circle(0.3, fill_color=SILVER, fill_opacity=1, stroke_width=0), Triangle(fill_color=SILVER, fill_opacity=1, stroke_width=0).scale(0.27).shift(UP * 0.3))
        lava = VGroup(*[Circle(r_, fill_color=c_, fill_opacity=1, stroke_width=0).shift(s_) for r_, c_, s_ in
                        ((0.4, "#E74C3C", ORIGIN), (0.28, ORANGE, RIGHT * 0.35 + UP * 0.1), (0.2, GOLD, LEFT * 0.3 + UP * 0.15))])
        m_hg = mark(-39, "hg", "−39 °C", SILVER, drop, 1.0)
        m_lv = mark(1100, "lava", "~1 100 °C", ORANGE, lava, 1.0)
        m_w = mark(3422, "w", "3 422 °C", GOLD, bulb(ORIGIN).scale(1.2), 1.1)
        mt = T("melts", 34, GREY_A).move_to(UP * 2.4)
        with self.say("facts") as t:
            self.wipe()
            self.play(FadeIn(mt), Create(nl), FadeIn(grad), run_time=1.0)
            self.wait(rt(t.duration * 0.2 - 1.0, 0))
            self.play(FadeIn(m_hg, shift=UP * 0.2), run_time=0.7)
            self.wait(rt(t.duration * 0.2 - 0.7, 0))
            self.play(FadeIn(m_w, shift=UP * 0.2), run_time=0.7)
            self.play(Flash(m_w[2][0], color=GOLD, flash_radius=0.8), run_time=0.8)
            self.play(FadeIn(m_lv, shift=UP * 0.2), run_time=0.7)
            arc = CurvedArrow(m_lv[2].get_top() + UP * 0.1, m_w[2].get_top() + UP * 0.1 + LEFT * 0.1, angle=-PI / 3, color=GOLD, stroke_width=5)
            x3 = Text("≈ ×3", font="Inter", weight=HEAVY, font_size=40, color=GOLD).next_to(arc, UP, buff=0.1)
            self.play(Create(arc), FadeIn(x3), run_time=0.8)

        # ---- recap -----------------------------------------------------------------------------------------------------------
        def pair_icon():
            p1, p2 = buddy(0.28, PLUS, "+"), buddy(0.28, PLUS, "+")
            g = VGroup(p1, p2).arrange(RIGHT, buff=0.15)
            for b in (p1, p2):
                m, brw = frown(b)
                b.mouth.become(m)
                b.add(brw)
            return g

        def metal_icon():
            return VGroup(RoundedRectangle(width=1.3, height=0.8, corner_radius=0.15, fill_color=ELEC, fill_opacity=0.3, stroke_width=0),
                          *[buddy(0.18, METAL, None, np.array([x, 0, 0])) for x in (-0.4, 0, 0.4)])

        def spag_icon():
            return VGroup(*[FunctionGraph(lambda x, k=k: 0.1 * np.sin(6 * x + k), x_range=[-0.6, 0.6], color=GREEN_M, stroke_width=6).shift(UP * 0.22 * (k - 1)) for k in range(3)])

        rows = VGroup()
        for icon, k1, k2, col in ((pair_icon(), "r1", "r1b", RED_M), (metal_icon(), "r2", "r2b", GREEN_M), (spag_icon(), "r3", "r3b", GOLD)):
            words = VGroup(T(k1, 46, WHITE, BOLD), T(k2, 46, col, HEAVY)).arrange(LEFT if self.LANG in ("ar", "dz", "arv") else RIGHT, buff=0.35)
            ic = icon.scale_to_fit_height(1.0)
            box = VGroup(ic, words).arrange(LEFT if self.LANG in ("ar", "dz", "arv") else RIGHT, buff=0.5)
            rows.add(box)
        rows.arrange(DOWN, buff=0.75, aligned_edge=RIGHT if self.LANG in ("ar", "dz", "arv") else LEFT).move_to(UP * 0.35)
        with self.say("recap") as t:
            self.wipe()
            self.wait(rt(t.duration * 0.35, 0))
            for r_ in rows:
                self.play(FadeIn(r_, shift=UP * 0.2), run_time=rt(t.duration * 0.15, 0.5))

        # ---- next ------------------------------------------------------------------------------------------------------------
        oranges = VGroup()
        for row_, n in enumerate((5, 4, 3, 2, 1)):
            for i in range(n):
                o = Circle(0.32, fill_color=ORANGE, fill_opacity=1, stroke_color="#CA6F1E", stroke_width=2)
                o.move_to(np.array([(i - (n - 1) / 2) * 0.66, -1.6 + row_ * 0.57, 0]))
                oranges.add(VGroup(o, Dot(o.get_center() + UP * 0.2 + RIGHT * 0.1, radius=0.04, color="#6E2C00")))
        oranges.move_to(DOWN * 0.6)
        nx = T("nxt", 40, GOLD, HEAVY).move_to(UP * 2.3)
        if nx.width > 12.5:
            nx.scale_to_fit_width(12.5)
        with self.say("next") as t:
            self.wipe()
            self.play(LaggedStart(*[FadeIn(o, shift=DOWN * 0.4) for o in oranges], lag_ratio=0.08), run_time=rt(t.duration * 0.45))
            self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.7)

        self.outro()


class FunSpoonMugEN(FunSpoonMug):
    LANG = "en"


class FunSpoonMugFR(FunSpoonMug):
    LANG = "fr"

    def voices(self):
        from edge_service import EdgeTTSService
        return EdgeTTSService(voice="fr-FR-HenriNeural", rate="+0%")


class FunSpoonMugAR(FunSpoonMug):
    LANG = "ar"
    CAP_LEN = 50

    def voices(self):
        from edge_service import EdgeTTSService
        return EdgeTTSService(voice="ar-SA-HamedNeural", rate="+5%")


class FunSpoonMugDZ(FunSpoonMug):
    """Algerian Darja with the author's own recorded voice (VOICE_STYLE: radio | natural)."""
    LANG = "dz"
    CAP_LEN = 50
    VOICE_STYLE = "radio"
    VOICE_DIR = Path(__file__).resolve().parents[2] / "audio" / "voice" / "fun-01_DZ"
    ORDER = ["hook", "title", "shrink", "mug1", "mug2", "spoon1", "spoon2", "bonus", "plastic", "facts", "recap", "next"]

    def voices(self):
        from file_service import FileService
        files = {}
        for i, k in enumerate(self.ORDER, 1):
            f = self.VOICE_DIR / f"{i:02d}_{self.VOICE_STYLE}.wav"
            if k in self.N and f.exists():
                files[self.N[k]] = f
        return FileService(files)


class FunSpoonMugDZTest(FunSpoonMugDZ):
    """First three beats only, to try the recorded voice."""
    STOP_AFTER = "shrink"


def _script_sections(md):
    """Read '## NN_key: title' sections of a voice-over script; returns {key: text}."""
    out, key = {}, None
    for line in Path(md).read_text(encoding="utf-8").splitlines():
        m = __import__("re").match(r"## \d+_(\w+)", line)
        if m:
            key = m.group(1); out[key] = []
        elif line.startswith("---") or line.startswith("## "):
            key = None
        elif key and line.strip():
            out[key].append(line.strip())
    return {k: " ".join(v) for k, v in out.items()}


ROOT = Path(__file__).resolve().parents[2]
_AV = _script_sections(ROOT / "scripts" / "fun-01_spoon-vs-mug_AR-voice.md")
S["arv"] = dict({k: _AV[k] for k in ("hook", "title", "shrink", "mug1", "mug2", "spoon1", "spoon2", "bonus", "plastic", "facts", "recap", "next") if k in _AV},
                L=S["ar"]["L"])


class FunSpoonMugARV(FunSpoonMug):
    """Simple-Arabic script read by a voice from files: audio/voice/fun-01_AR-tts/NN.wav (TTSMaker or your own)."""
    LANG = "arv"
    CAP_LEN = 50
    VOICE_DIR = ROOT / "audio" / "voice" / "fun-01_AR-tts"
    ORDER = ["hook", "title", "shrink", "mug1", "mug2", "spoon1", "spoon2", "bonus", "plastic", "facts", "recap", "next"]

    def voices(self):
        from file_service import FileService
        return FileService({self.N[k]: self.VOICE_DIR / f"{i:02d}.wav" for i, k in enumerate(self.ORDER, 1)
                            if k in self.N and (self.VOICE_DIR / f"{i:02d}.wav").exists()})


class FunSpoonMugARVTest(FunSpoonMugARV):
    STOP_AFTER = "shrink"

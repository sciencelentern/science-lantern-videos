"""Youth-style Shorts, batch 3 (EN): new formats. Halal audio: voice + natural sound effects, no music.

    cd manim/fun
    manim --config_file ../scenes/manim.cfg shorts_youth03.py ShortQuiz     (ShortScale)

ShortQuiz   countdown quiz: question, 3 options, 3-second timer with soft clock ticks, reveal + why.
ShortScale  "zoom in" size ladder: a hair, a red blood cell, a bacterium, a virus, DNA.
"""
from youth_kit import *

GREEN_ = "#2ED573"
PURPLE_ = "#B388FF"


class ShortQuiz(YouthShort):
    ACCENT = SKY
    QUIZ = [
        # (question, options, correct index, emoji row, why)
        ("Which is hotter?", ["The Sun's surface", "A lightning bolt", "Lava"], 1, ["sun", "high_voltage", "fire"],
         "Lightning! About 30 thousand degrees. That's five times hotter than the surface of the Sun."),
        ("Who has more bones?", ["A baby", "An adult", "Same number"], 0, ["baby", "person", "bone"],
         "The baby! Around 300 bones at birth. Many of them fuse together, so adults end up with 206."),
        ("Which one is a berry?", ["Strawberry", "Banana", "Neither"], 1, ["strawberry", "banana", "red_question_mark"],
         "The banana! To a botanist, a berry grows from one flower with seeds inside. Strawberries don't qualify."),
        ("Sunlight reaches Earth in…", ["8 seconds", "8 minutes", "8 hours"], 1, ["sun", "rocket", "stopwatch"],
         "Eight minutes! The light you see from the Sun left it about eight minutes and twenty seconds ago."),
    ]
    N = {"hook": "Only one in ten people get all four right. You have three seconds each. Go!",
         "end": "How many did you get? Tell me in the comments!"}
    for i, q in enumerate(QUIZ):
        N[f"q{i}"] = q[0] + " " + ", ".join(q[1][:-1]) + ", or " + q[1][-1] + "?"
        N[f"a{i}"] = q[4]
    CAPS = {}
    SOURCES = [
        "NOAA / National Weather Service, \"Understanding Lightning\" (lightning ≈ 30,000 K)",
        "NASA, Sun facts (photosphere ≈ 5,800 K)",
        "Nemours KidsHealth, \"Your Bones\": about 300 bones at birth, 206 in adults",
        "Encyclopaedia Britannica, \"Berry\" (botanical definition)",
        "NASA: sunlight takes about 8 min 20 s to reach Earth",
    ]

    def timer(self, secs=3):
        ring = Circle(radius=0.75, stroke_color=GREY_D, stroke_width=14).move_to(DOWN * 4.15)
        arc = Arc(radius=0.75, start_angle=PI / 2, angle=TAU, stroke_color=SUN, stroke_width=14).move_to(ring)
        num = self.T(str(secs), 64, WHITE).move_to(ring)
        self.add(ring, arc, num)
        for k in range(secs, 0, -1):
            self.sfx("tick_soft", -4)
            nn = self.T(str(k), 64, WHITE).move_to(ring)
            self.remove(num)
            num = nn
            self.add(num)
            self.play(Transform(arc, Arc(radius=0.75, start_angle=PI / 2, angle=max(TAU * (k - 1) / secs, 0.001),
                                         stroke_color=SUN if k > 1 else HOT, stroke_width=14).move_to(ring)),
                      run_time=1.0, rate_func=linear)
        self.play(FadeOut(VGroup(ring, arc, num)), run_time=0.2)

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            b = self.emo("brain", 2.6).move_to(UP * 0.8)
            self.pop(b, sound="pop_hard")
            self.slam("SCIENCE QUIZ", SKY, UP * 4.6, 100, sound="whoosh_fast")
            c = self.chip("4 questions · 3 seconds", SUN, BLACK, 42, DOWN * 2.2)
            self.until(tr, 0.6)
            self.pop(c, sound=None)
            st = self.emo("stopwatch", 1.3).next_to(c, DOWN, buff=0.4)
            self.pop(st, sound="pop_long")
        self.wipe()

        for i, (q, opts, ok, emos, _) in enumerate(self.QUIZ):
            badge = self.chip(f"{i + 1}/4", GREY_D, WHITE, 34, UP * 5.6 + RIGHT * 3.0)
            with self.say(f"q{i}") as tr:
                qt = self.fit(self.T(q, 70, WHITE), 8.2).move_to(UP * 4.5)
                self.play(FadeIn(qt, shift=DOWN * 0.3), FadeIn(badge), run_time=0.3)
                rows = []
                for j, (o, e) in enumerate(zip(opts, emos)):
                    box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.3, fill_color="#1C2333",
                                           fill_opacity=1, stroke_color=GREY_C, stroke_width=3)
                    lab = self.T("ABC"[j], 44, SUN)
                    txt = self.fit(self.T(o, 44, WHITE, BOLD), 4.8)
                    em = self.emo(e, 1.0)
                    g = Group(box, lab, txt, em)
                    lab.move_to(box.get_left() + RIGHT * 0.55)
                    em.move_to(box.get_left() + RIGHT * 1.45)
                    txt.next_to(em, RIGHT, buff=0.35)
                    g.move_to(UP * (2.4 - j * 1.7))
                    rows.append(g)
                    self.pop(g, sound="pop_long" if j == 0 else None, rt_=0.25)
            self.timer(3)
            box = rows[ok][0]
            with self.say(f"a{i}") as tr:
                self.sfx("pop_silly_cluster", -6)
                self.play(box.animate.set_stroke(GREEN_, 8).set_fill(GREEN_, 0.35),
                          *[r.animate.set_opacity(0.3) for j, r in enumerate(rows) if j != ok], run_time=0.3)
                ck = self.emo("check_mark_button", 0.9).next_to(box, RIGHT, buff=-0.6)
                self.pop(ck, sound=None)
                self.until(tr, 0.35)
                why = self.fit(self.T(self.N[f"a{i}"].split("!")[0] + "!", 56, GREEN_), 8.0).move_to(DOWN * 2.9)
                self.play(FadeIn(why, scale=1.3), run_time=0.25)
            self.wipe()

        with self.say("end") as tr:
            fc = self.emo("thinking_face", 2.4).move_to(UP * 1.6)
            self.pop(fc, sound="pop_hard")
            sc = self.slam("?/4", SUN, UP * 4.4, 120, sound=None)
            self.until(tr, 0.5)
            self.pop(self.chip("Comment your score!", PINK, WHITE, 46, DOWN * 1.0), sound=None)
            self.pop(self.follow(DOWN * 2.6), sound="pop_long")
        self.outro(hold=1.8)


class ShortScale(YouthShort):
    ACCENT = PURPLE_
    N = {
        "hook": "How small is a virus? Let's zoom in, starting from one of your hairs.",
        "hair": "A human hair is about seventy micrometres thick. That's less than a tenth of a millimetre.",
        "rbc": "Zoom in ten times. A red blood cell is about seven and a half micrometres wide.",
        "bact": "Zoom in again. A bacterium like E. coli is about two micrometres long.",
        "virus": "Again. A flu virus is about a hundred nanometres across. You could line up seven hundred of them across one hair.",
        "dna": "And DNA? Just two nanometres wide. Fifty of them side by side would fit across one flu virus.",
        "end": "Everything you are is built at this tiny scale. Follow for more!",
    }
    CAPS = {}
    SOURCES = [
        "Robbins, Chemical and Physical Behavior of Human Hair, 5th ed. (2012): diameters ~50–100 µm",
        "Alberts et al., Molecular Biology of the Cell, 6th ed. (2014): red blood cell ≈ 7.5 µm",
        "Milo & Phillips, Cell Biology by the Numbers (2015): E. coli ≈ 2 µm long, DNA ≈ 2 nm wide",
        "Noda, \"Native morphology of influenza virions\", Front. Microbiol. 2, 269 (2012): ≈ 80–120 nm",
    ]

    def ruler(self, label, color, width=6.8):
        line = Line(LEFT * width / 2, RIGHT * width / 2, stroke_color=color, stroke_width=6).move_to(DOWN * 3.3)
        ends = VGroup(*[Line(UP * 0.2, DOWN * 0.2, stroke_color=color, stroke_width=6).move_to(line.get_end() if k else line.get_start())
                        for k in (0, 1)])
        t = self.T(label, 50, color).next_to(line, DOWN, buff=0.3)
        return VGroup(line, ends, t)

    def hair(self):
        return Rectangle(width=6.8, height=13, stroke_width=0, fill_color="#6B4A2E", fill_opacity=1).set_sheen_direction(RIGHT).set_color(
            [ "#3E2A1A", "#8A6440", "#3E2A1A"]).move_to(UP * 0.4)

    def rbc(self):
        outer = Circle(radius=3.2, stroke_width=0, fill_color="#C0392B", fill_opacity=1)
        inner = Circle(radius=1.5, stroke_width=0, fill_color="#8E1F16", fill_opacity=0.8)
        return VGroup(outer, inner).move_to(UP * 0.6)

    def bacterium(self):
        body = RoundedRectangle(width=6.6, height=3.0, corner_radius=1.5, stroke_color="#1E8449", stroke_width=6,
                                fill_color=GREEN_, fill_opacity=0.9)
        tails = VGroup(*[FunctionGraph(lambda x, p=p: 0.25 * np.sin(3 * x + p), x_range=[0, 2.2], color="#7BED9F",
                                       stroke_width=4).next_to(body, RIGHT, buff=-0.1).shift(UP * dy)
                         for p, dy in ((0, 0.6), (1, -0.1), (2, -0.7))])
        return VGroup(tails, body).move_to(UP * 0.6)

    def virus(self):
        core = Circle(radius=1.8, stroke_color="#8E44AD", stroke_width=6, fill_color=PURPLE_, fill_opacity=0.9)
        spikes = VGroup(*[VGroup(Line(ORIGIN, RIGHT * 0.55, stroke_color=SUN, stroke_width=6),
                                 Dot(RIGHT * 0.6, radius=0.13, color=SUN)).shift(RIGHT * 1.8).rotate(a, about_point=ORIGIN)
                          for a in np.linspace(0, TAU, 18, endpoint=False)])
        return VGroup(spikes, core).move_to(UP * 0.6)

    def dna(self):
        xs = np.linspace(-2.6, 2.6, 160)
        s1 = VMobject(stroke_color=SKY, stroke_width=8).set_points_smoothly([np.array([x, 1.2 * np.sin(1.6 * x), 0]) for x in xs])
        s2 = VMobject(stroke_color=PINK, stroke_width=8).set_points_smoothly([np.array([x, -1.2 * np.sin(1.6 * x), 0]) for x in xs])
        rungs = VGroup(*[Line([x, 1.2 * np.sin(1.6 * x), 0], [x, -1.2 * np.sin(1.6 * x), 0], stroke_color=GREY_B,
                              stroke_width=4) for x in np.linspace(-2.5, 2.5, 17)])
        return VGroup(rungs, s1, s2).rotate(PI / 2).move_to(UP * 0.6)

    def zoom_to(self, old, new, label, color, title, sound="whoosh_air", width=None):
        """Old object shrinks to a dot (it is now 'small'), new object grows in its place."""
        self.sfx(sound, -8)
        w = new.width if width is None else width
        new.scale(0.05)
        r = self.ruler(label, color, w)
        t = self.chip(title, color, BLACK, 46, UP * 4.6)
        self.play(old.animate.scale(14).set_opacity(0), new.animate.scale(20), FadeIn(t, scale=0.4), FadeIn(r),
                  run_time=0.9, rate_func=rate_functions.ease_in_out_cubic)
        self.remove(old)
        return r, t

    def construct(self):
        self.setup_lecture()
        with self.say("hook") as tr:
            mg = self.emo("magnifying_glass_tilted_left", 2.8).move_to(UP * 0.8)
            self.pop(mg, sound="pop_hard")
            self.slam("HOW SMALL?", PURPLE_, UP * 4.6, 110, sound="whoosh_fast")
            self.until(tr, 0.55)
            mic = self.emo("microbe", 1.8).move_to(DOWN * 2.6)
            self.pop(mic, sound="pop_long")
        self.wipe()

        with self.say("hair") as tr:
            h = self.hair()
            r = self.ruler("≈ 70 µm", SUN, h.width)
            t = self.chip("1 HAIR", SUN, BLACK, 46, UP * 4.6)
            self.play(FadeIn(h), FadeIn(r), FadeIn(t), run_time=0.5)
            self.until(tr, 0.6)
            mm = self.chip("< 0.1 mm", WHITE, BLACK, 44, UP * 0.6)
            self.pop(mm, sound="pop_long")
        self.play(FadeOut(mm), run_time=0.2)
        cur, rr, tt = h, r, t

        for key, maker, label, color, title, sec_frac in [
            ("rbc", self.rbc, "≈ 7.5 µm", HOT, "RED BLOOD CELL", None),
            ("bact", self.bacterium, "≈ 2 µm", GREEN_, "BACTERIUM", None),
            ("virus", self.virus, "≈ 100 nm", PURPLE_, "FLU VIRUS", "700 across a hair!"),
            ("dna", self.dna, "≈ 2 nm", SKY, "DNA", "50 across a virus!"),
        ]:
            with self.say(key) as tr:
                self.play(FadeOut(rr), FadeOut(tt), run_time=0.15)
                new = maker()
                rr, tt = self.zoom_to(cur, new, label, color, title,
                                      width={"virus": 3.6, "dna": 2.4, "bact": 6.6}.get(key))
                cur = new
                if key == "rbc":
                    z = self.chip("×10 zoom", GREY_D, WHITE, 38, UP * 3.4)
                    self.pop(z, sound=None)
                    self.until(tr, 0.9)
                    self.play(FadeOut(z), run_time=0.2)
                if sec_frac:
                    self.until(tr, 0.55)
                    s = self.chip(sec_frac, SUN, BLACK, 48, UP * 3.55)
                    self.pop(s, sound="pop_silly_cluster", gain=-8)
                    self.until(tr, 0.97)
                    self.play(FadeOut(s), run_time=0.2)
        self.wipe()

        with self.say("end") as tr:
            d = self.emo("dna", 2.2).move_to(UP * 1.4 + LEFT * 1.4)
            e = self.emo("exploding_head", 2.2).move_to(UP * 1.4 + RIGHT * 1.4)
            self.pop(d, e, sound="pop_hard")
            self.pop(self.follow(DOWN * 2.2), sound="pop_long")
        self.outro(hold=1.8)

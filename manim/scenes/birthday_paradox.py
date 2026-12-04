"""The Birthday Paradox: a fully narrated short.

    manim birthday_paradox.py BirthdayParadox
    python ../tools/finish_video.py out.mp4 \
        --clips media/videos/birthday_paradox/1920p30/BirthdayParadox.mp4 \
        --srt media/videos/birthday_paradox/1920p30/BirthdayParadox.srt

Narration: Kokoro TTS (offline; see ../tools/kokoro_service.py). Spoken text
spells numbers out; captions (subcaption=) use digits.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService

Text.set_default(font="Inter")
LANTERN = "#FFC94D"
PEOPLE = BLUE_C
CAP = dict(max_subcaption_len=34)


def p_match(n):
    """P(at least one shared birthday among n people), smooth in n via lgamma."""
    if n <= 1:
        return 0.0
    return 1 - math.exp(math.lgamma(366) - math.lgamma(366 - n) - n * math.log(365))


def person(color=PEOPLE):
    head = Circle(0.17, color=color, fill_opacity=1, stroke_width=0)
    body = Arc(radius=0.28, start_angle=0, angle=PI, color=color, fill_opacity=1, stroke_width=0)
    body.next_to(head, DOWN, buff=0.05)
    return VGroup(head, body)


class BirthdayParadox(VoiceoverScene):
    def construct(self):
        self.set_speech_service(KokoroService(voice="af_heart", speed=1.0))

        # 1. Hook ------------------------------------------------------------
        title = Text("The Birthday\nParadox", font_size=84, weight=BOLD, color=LANTERN,
                     line_spacing=1.0).to_edge(UP, buff=0.9)
        people = VGroup(*[person() for _ in range(23)])
        people.arrange_in_grid(rows=4, cols=6, buff=(0.55, 0.55)).move_to(DOWN * 0.3)
        with self.voiceover(
            text="How many people do you need in a room, for two of them to probably share a birthday?",
            subcaption="How many people do you need in a room for two to share a birthday?", **CAP,
        ) as t:
            self.play(Write(title), run_time=1.5)
            self.play(LaggedStartMap(FadeIn, people, shift=DOWN * 0.3, lag_ratio=0.06),
                      run_time=max(1, t.duration - 2))

        # 2. The guess vs the answer -----------------------------------------
        guess = Text("183?", font_size=140, weight=BOLD, color=GREY_B).move_to(people)
        cross = Cross(guess, stroke_width=14, color=RED)
        answer = Text("23", font_size=220, weight=HEAVY, color=LANTERN).move_to(people)
        with self.voiceover(
            text="Many people guess around half of three hundred sixty-five. The real answer? Just twenty-three.",
            subcaption="Many guess about half of 365. The real answer? Just 23.", **CAP,
        ) as t:
            self.play(people.animate.set_opacity(0.12), FadeIn(guess, scale=0.7), run_time=1)
            self.wait(t.duration * 0.45 - 1)
            self.play(Create(cross), run_time=0.5)
            self.play(FadeOut(guess), FadeOut(cross), FadeIn(answer, scale=1.6), run_time=0.6)

        # 3. Every pair, not just you -----------------------------------------
        radius = 3.0
        center = DOWN * 0.9
        spots = [center + radius * np.array([np.cos(a), np.sin(a), 0])
                 for a in np.linspace(PI / 2, PI / 2 + TAU, 24)[:-1]]
        you = people[0]
        with self.voiceover(
            text="The trick is, you're not comparing everyone to your birthday. "
                 "You're comparing every person to every other person.",
            subcaption="It's not everyone vs. YOUR birthday. It's every person vs. every other person.", **CAP,
        ) as t:
            self.play(FadeOut(answer), people.animate.set_opacity(1).scale(0.75), run_time=0.6)
            self.play(*[p.animate.move_to(s) for p, s in zip(people, spots)], run_time=1.2)
            you_lbl = Text("you", font_size=34, color=LANTERN).next_to(you, UP, buff=0.15)
            self.play(you.animate.set_color(LANTERN), FadeIn(you_lbl), run_time=0.5)
            your_lines = VGroup(*[Line(spots[0], s, color=LANTERN, stroke_width=3) for s in spots[1:]])
            self.play(LaggedStartMap(Create, your_lines, lag_ratio=0.05), run_time=t.duration * 0.25)
            all_lines = VGroup(*[Line(spots[i], spots[j], color=PEOPLE, stroke_width=1.5, stroke_opacity=0.55)
                                 for i in range(23) for j in range(i + 1, 23)])
            self.play(LaggedStartMap(Create, all_lines, lag_ratio=0.004),
                      FadeOut(your_lines), run_time=max(1, t.duration * 0.45 - 2.3))
        self.bring_to_front(people)

        # 4. 253 pairs --------------------------------------------------------
        pairs = MathTex(r"\binom{23}{2} = \frac{23 \times 22}{2} = ", r"253", font_size=64)
        pairs[1].set_color(LANTERN).scale(1.3)
        pairs.next_to(center, DOWN, buff=radius + 0.9)
        with self.voiceover(
            text="With twenty-three people, that's two hundred fifty-three different pairs. "
                 "And every pair is a new chance for a match.",
            subcaption="With 23 people, that's 253 pairs. Every pair is a new chance for a match.", **CAP,
        ) as t:
            self.play(Write(pairs), run_time=1.8)
            self.wait(t.duration * 0.45 - 1.8)
            pick = [all_lines[k] for k in (5, 40, 77, 120, 160, 199, 230, 251)]
            self.play(LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(LANTERN, 6, 1), time_width=0.6)
                                    for l in pick], lag_ratio=0.25), run_time=2)

        # 5. Flip the question -------------------------------------------------
        flip = Text("Flip it:", font_size=56, color=GREY_A).move_to(UP * 4.2)
        q = MathTex(r"P(\text{nobody matches}) = \ ?", font_size=72).next_to(flip, DOWN, buff=0.5)
        with self.voiceover(
            text="So let's flip the question, and find the chance that nobody matches.",
            subcaption="So let's flip it: what's the chance that NOBODY matches?", **CAP,
        ):
            self.play(FadeOut(VGroup(people, you_lbl, all_lines, pairs)), FadeOut(title, shift=UP), run_time=0.8)
            self.play(FadeIn(flip, shift=DOWN * 0.3), Write(q), run_time=1.5)

        # 6. The product ---------------------------------------------------------
        fracs = VGroup(*[MathTex(r"\frac{%d}{365}" % d, font_size=80) for d in (365, 364, 363)])
        times = VGroup(*[MathTex(r"\times", font_size=64) for _ in range(2)])
        row1 = VGroup(fracs[0], times[0], fracs[1], times[1], fracs[2]).arrange(RIGHT, buff=0.25)
        row1.next_to(q, DOWN, buff=1.0)
        row2 = MathTex(r"\times \cdots \times \frac{343}{365}", font_size=80).next_to(row1, DOWN, buff=0.6)
        tags = VGroup(*[Text(s, font_size=24, color=GREY_B).next_to(f, DOWN, buff=0.2)
                        for s, f in zip(("person 1", "person 2", "person 3"), fracs)])
        tag23 = Text("person 23", font_size=24, color=GREY_B).next_to(row2[0][-7:], DOWN, buff=0.2)
        with self.voiceover(
            text="The second person has three hundred sixty-four safe days out of three hundred sixty-five. "
                 "The third has three hundred sixty-three. And so on.",
            subcaption="Person 2 has 364 safe days out of 365. Person 3 has 363. And so on.", **CAP,
        ) as t:
            self.play(FadeIn(fracs[0]), FadeIn(tags[0]), run_time=0.5)
            self.play(Write(times[0]), FadeIn(fracs[1], shift=LEFT * 0.3), FadeIn(tags[1]), run_time=0.8)
            self.play(Indicate(fracs[1][0][:3], color=LANTERN), run_time=t.duration * 0.4 - 1.3)
            self.play(Write(times[1]), FadeIn(fracs[2], shift=LEFT * 0.3), FadeIn(tags[2]), run_time=0.8)
            self.wait(t.duration * 0.2)
            self.play(Write(row2), FadeIn(tag23), run_time=1.2)

        # 7. Multiply it out ----------------------------------------------------
        bar_bg = RoundedRectangle(width=7, height=0.6, corner_radius=0.3, stroke_color=GREY_B,
                                  stroke_width=2).next_to(row2, DOWN, buff=1.6)
        bar = RoundedRectangle(width=7, height=0.6, corner_radius=0.3, stroke_width=0,
                               fill_color=PEOPLE, fill_opacity=1).move_to(bar_bg)
        val = ValueTracker(1.0)
        bar.add_updater(lambda b: b.stretch_to_fit_width(max(0.01, 7 * val.get_value()), about_edge=LEFT)
                        .align_to(bar_bg, LEFT))
        num = DecimalNumber(100, num_decimal_places=1, unit=r"\%", font_size=84)
        num.add_updater(lambda d: d.set_value(100 * val.get_value()).next_to(bar_bg, DOWN, buff=0.5))
        with self.voiceover(
            text="Multiply all of those together, and the chance of no match falls to about forty-nine percent.",
            subcaption="Multiply them all: the chance of NO match falls to about 49%.", **CAP,
        ) as t:
            self.add(bar_bg, bar, num)
            self.play(FadeIn(bar_bg), run_time=0.3)
            self.play(val.animate.set_value(1 - p_match(23)), run_time=t.duration * 0.8, rate_func=smooth)
        bar.clear_updaters(); num.clear_updaters()

        # 8. 50.7% + the curve ------------------------------------------------
        axes = Axes(x_range=[0, 80, 10], y_range=[0, 1, 0.25], x_length=6.6, y_length=5.2, tips=False,
                    axis_config={"color": GREY_B, "stroke_width": 3},
                    x_axis_config={"numbers_to_include": [0, 20, 40, 60, 80], "font_size": 30},
                    ).move_to(DOWN * 1.6 + RIGHT * 0.35)
        y_lbls = VGroup(*[Text(s, font_size=26, color=GREY_B).next_to(axes.c2p(0, v), LEFT, buff=0.15)
                          for s, v in (("50%", 0.5), ("100%", 1))])
        x_lbl = Text("people in the room", font_size=28, color=GREY_B).next_to(axes, DOWN, buff=0.7)
        coin = DashedLine(axes.c2p(0, 0.5), axes.c2p(80, 0.5), color=GREY_B, dash_length=0.15)
        coin_lbl = Text("coin flip", font_size=26, color=GREY_B).next_to(coin.get_end(), UP, buff=0.1).shift(LEFT * 0.6)
        curve = axes.plot(p_match, x_range=[1, 80], color=LANTERN, stroke_width=6)
        n = ValueTracker(23)
        dot = always_redraw(lambda: Dot(axes.c2p(n.get_value(), p_match(n.get_value())), radius=0.13, color=WHITE))
        big = Text("50.7%", font_size=150, weight=HEAVY, color=LANTERN).move_to(UP * 4.6)
        sub = Text("share a birthday", font_size=46).next_to(big, DOWN, buff=0.2)
        with self.voiceover(
            text="So the chance that two people share a birthday is fifty point seven percent. "
                 "Better than a coin flip.",
            subcaption="So the chance of a shared birthday is 50.7%. Better than a coin flip!", **CAP,
        ) as t:
            self.play(FadeOut(VGroup(flip, q, row1, row2, tags, tag23, bar_bg, bar, num)), run_time=0.6)
            self.play(FadeIn(big, scale=1.4), FadeIn(sub), run_time=0.8)
            self.play(Create(axes), FadeIn(y_lbls), FadeIn(x_lbl), run_time=1)
            self.play(Create(coin), FadeIn(coin_lbl), Create(curve), run_time=t.duration * 0.5 - 2.4)
            self.play(FadeIn(dot, scale=2), Flash(axes.c2p(23, p_match(23)), color=LANTERN), run_time=0.8)

        # 9. Seventy people ------------------------------------------------------
        counter = always_redraw(lambda: Text(f"{round(n.get_value())} people", font_size=36, weight=BOLD)
                                .next_to(dot, DL, buff=0.15))
        with self.voiceover(
            text="And with seventy people? It's ninety-nine point nine percent.",
            subcaption="And with 70 people? 99.9%.", **CAP,
        ) as t:
            self.add(counter)
            big_70 = Text("99.9%", font_size=150, weight=HEAVY, color=LANTERN).move_to(big)
            self.play(n.animate.set_value(70), Transform(big, big_70), run_time=t.duration * 0.6)
        counter.clear_updaters()

        # 10. Outro ---------------------------------------------------------------
        room = VGroup(*[person() for _ in range(23)]).arrange_in_grid(rows=4, cols=6, buff=(0.55, 0.55))
        room.move_to(UP * 2)
        a, b = room[7], room[16]
        same = Text("same birthday!", font_size=44, color=LANTERN, weight=BOLD).next_to(room, DOWN, buff=0.6)
        brand = Text("The Science Lantern", font_size=60, weight=BOLD, color=LANTERN).move_to(DOWN * 3.6)
        with self.voiceover(
            text="Next time you're in a classroom, check. The odds are on your side. This is The Science Lantern.",
            subcaption="Next time you're in a classroom, check. The odds are on your side!", **CAP,
        ) as t:
            self.play(FadeOut(VGroup(axes, y_lbls, x_lbl, coin, coin_lbl, curve, dot, counter, big, sub)), run_time=0.6)
            self.play(LaggedStartMap(FadeIn, room, lag_ratio=0.03), run_time=1)
            self.play(a.animate.set_color(LANTERN), b.animate.set_color(LANTERN), run_time=0.5)
            link = ArcBetweenPoints(a.get_top(), b.get_top(), angle=-PI / 3, color=LANTERN, stroke_width=5)
            self.play(Create(link), Write(same), run_time=1)
            self.wait(max(0, t.duration * 0.75 - 3.1))
            self.play(FadeIn(brand, shift=UP * 0.3), run_time=0.8)
        self.wait(1)

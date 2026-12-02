"""Shared pieces for narrated Science Lantern lectures (16:9 or 9:16).

    from lecture_kit import LectureScene, label, rt, GOLD
    class MyVideo(LectureScene):
        N = {"intro": "spoken text ..."}           # narration per beat
        CAPS = {"intro": "shorter caption ..."}    # optional caption overrides
        SOURCES = ["Author, Title (year)", ...]    # shown in the outro
        def construct(self):
            self.setup_lecture()
            with self.say("intro") as t: ...
            self.outro()

Layout rules (so the burned-in watermark and captions never cover content):
  16:9  keep the top-right corner (x > 3.6, y > 3.2) and the bottom strip (y < -2.9) clear
  9:16  keep the top-left corner (x < -1.5, y > 7.0) and the bottom strip (y < -5.4) clear
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService
from branding import play_outro, GOLD

RED_M = "#E74C3C"
GREEN_M = "#2ECC71"
BLUE_M = "#5DADE2"


def rt(x, lo=0.3):
    return max(lo, x)


def label(txt, size=26, color=WHITE, weight=NORMAL, **kw):
    return Text(txt, font_size=size, color=color, weight=weight, **kw)


def boxed(txt, size=28, color=GOLD, bg="#000000", opacity=0.7):
    t = Text(txt, font_size=size, color=color, weight=BOLD)
    return VGroup(BackgroundRectangle(t, color=bg, fill_opacity=opacity, buff=0.12), t)


def chapter_badge(num, name, corner=UL):
    n = Text(f"{num:02d}", font_size=28, weight=BOLD, color=GOLD)
    t = Text(name, font_size=28, weight=BOLD)
    row = VGroup(n, t).arrange(RIGHT, buff=0.22)
    bg = RoundedRectangle(width=row.width + 0.45, height=row.height + 0.28, corner_radius=0.16,
                          fill_color="#1A1F29", fill_opacity=0.92, stroke_color=GOLD, stroke_width=2)
    return VGroup(bg, row.move_to(bg)).to_corner(corner, buff=0.32)


def stamp(word, color, size=46):
    t = Text(word, font_size=size, weight=HEAVY, color=color)
    return VGroup(t, SurroundingRectangle(t, color=color, buff=0.14, stroke_width=6)).rotate(-8 * DEGREES)


class LectureScene(VoiceoverScene):
    N = {}
    CAPS = {}
    SOURCES = []
    VOICE = "af_heart"
    CAP_LEN = 58
    PORTRAIT = False

    def setup_lecture(self):
        Text.set_default(font="Inter")
        self.set_speech_service(KokoroService(voice=self.VOICE, speed=1.0))
        self.chap = None

    def say(self, key):
        return self.voiceover(text=self.N[key], subcaption=self.CAPS.get(key, self.N[key]),
                              max_subcaption_len=self.CAP_LEN)

    def set_chapter(self, num, name):
        new = chapter_badge(num, name)
        if self.chap is None:
            self.chap = new
            self.play(FadeIn(new), run_time=0.4)
        else:
            self.play(Transform(self.chap, new), run_time=0.4)

    def clear(self, run_time=0.6, keep_chapter=True):
        keep = {self.chap} if (keep_chapter and self.chap is not None) else set()
        mobs = [m for m in self.mobjects if m not in keep]
        for m in mobs:
            m.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def outro(self, hold=7.0):
        self.chap = None
        for m in self.mobjects:
            m.clear_updaters()
        play_outro(self, self.SOURCES, portrait=self.PORTRAIT, hold=hold)

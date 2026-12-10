"""Minimal "story" Shorts kit: stick figures on a ground line, 2-3 words on screen with one key word in orange,
soft glows and ripple rings, background colour that follows the mood. Calm narration (Edge voice), no music.

Layout (9 x 16 frame): text block around y = +4.2, ground line at y = GROUND, top-left kept free for the watermark.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *  # noqa: E402
from lecture_kit import LectureScene  # noqa: E402
from edge_service import EdgeTTSService  # noqa: E402
from halal_audio import halal_sfx  # noqa: E402
from branding import play_outro  # noqa: E402
import re  # noqa: E402

TASHKEEL = re.compile("[\u064B-\u0652\u0670]")


def plain(s):
    """On-screen Arabic is written without tashkeel; only the narration text carries it."""
    return TASHKEEL.sub("", s)

SFX = Path(__file__).resolve().parents[2] / "assets" / "sfx"

NAVY = "#1B2033"
CREAM = "#F4DEC6"
FOREST = "#0D1A14"
ORANGE = "#F2862E"
LIGHT = "#F2EBE1"
DARK = "#2A211C"
GROUND = -1.9

BG = {"navy": (NAVY, LIGHT), "cream": (CREAM, DARK), "forest": (FOREST, LIGHT)}

SEG = 0.5          # limb segment length
ARM_SEG = 0.42

POSES = {
    "stand":   dict(la=(-10, -4), ra=(10, 4), ll=(-7, 0), rl=(7, 0)),
    "wave":    dict(la=(-10, -4), ra=(120, 165), ll=(-7, 0), rl=(7, 0)),
    "think":   dict(la=(-10, -4), ra=(35, 150), ll=(-7, 0), rl=(7, 0)),
    "shrug":   dict(la=(-55, -100), ra=(55, 100), ll=(-7, 0), rl=(7, 0)),
    "up":      dict(la=(-135, -150), ra=(135, 150), ll=(-9, 0), rl=(9, 0)),
    "heart":   dict(la=(-30, -110), ra=(30, 110), ll=(-7, 0), rl=(7, 0)),
    "walk1":   dict(la=(18, 10), ra=(-18, -25), ll=(-22, -5), rl=(20, 35)),
    "walk2":   dict(la=(-18, -25), ra=(18, 10), ll=(20, 35), rl=(-22, -5)),
    "sit":     dict(la=(40, 95), ra=(45, 95), ll=(80, 0), rl=(85, 0)),
}


def _limb(start, a1, a2, seg):
    """Two-segment limb; angles in degrees from straight down, positive = toward +x."""
    d1 = np.array([np.sin(a1 * DEGREES), -np.cos(a1 * DEGREES), 0])
    d2 = np.array([np.sin(a2 * DEGREES), -np.cos(a2 * DEGREES), 0])
    p1 = start + d1 * seg
    p2 = p1 + d2 * seg
    return VMobject().set_points_as_corners([start, p1, p2])


def stick(pose="stand", color=LIGHT, head=None, smile=False, scale=1.0, sw=7):
    """Stick figure standing on y = 0 (feet), centred on x = 0."""
    p = POSES[pose] if isinstance(pose, str) else pose
    hip = np.array([0, 2 * SEG, 0])
    neck = hip + UP * 1.05
    shoulder = neck + DOWN * 0.12
    body = Line(hip, neck)
    legs = VGroup(_limb(hip, *p["ll"], SEG), _limb(hip, *p["rl"], SEG))
    arms = VGroup(_limb(shoulder, *p["la"], ARM_SEG), _limb(shoulder, *p["ra"], ARM_SEG))
    h = Circle(radius=0.26, fill_color=head or color, fill_opacity=1, stroke_width=0).move_to(neck + UP * 0.3)
    parts = VGroup(legs, body, arms)
    parts.set_stroke(color, width=sw)
    for m in parts.family_members_with_points():
        m.set_cap_style(CapStyleType.ROUND)
        m.set_joint_type(LineJointType.ROUND)
    g = VGroup(parts, h)
    if smile:
        mouth = Arc(radius=0.11, start_angle=-PI * 0.85, angle=PI * 0.7, stroke_width=4,
                    color=NAVY if (head or color) in (LIGHT, CREAM) else LIGHT).move_to(h.get_center() + DOWN * 0.07)
        g.add(mouth)
    return g.scale(scale, about_point=ORIGIN)


def glow(radius=1.4, color=ORANGE, n=10, op=0.07):
    return VGroup(*[Circle(radius=radius * (k + 1) / n, stroke_width=0, fill_color=color, fill_opacity=op)
                    for k in range(n)])


def heart(size=0.5, color=ORANGE):
    t = np.linspace(0, TAU, 80)
    pts = [np.array([16 * np.sin(a) ** 3, 13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a), 0]) / 17
           for a in t]
    return VMobject(fill_color=color, fill_opacity=1, stroke_width=0).set_points_smoothly(pts).scale(size)


class StoryShort(LectureScene):
    PORTRAIT = True
    CAP_LEN = 30
    LANG = "fr"
    VOICE = "fr-FR-RemyMultilingualNeural"
    RATE = "-4%"
    PITCH = "+0Hz"
    FONT = "Inter"

    def setup_lecture(self):
        super().setup_lecture()
        self.set_speech_service(EdgeTTSService(voice=self.VOICE, rate=self.RATE, pitch=self.PITCH))
        self.mood = "navy"
        self.ink = LIGHT
        self.bgrect = Rectangle(width=config.frame_width + 0.2, height=config.frame_height + 0.2,
                                fill_color=NAVY, fill_opacity=1, stroke_width=0).set_z_index(-10)
        self.stars = VGroup(*[Dot(radius=np.random.uniform(0.012, 0.03), color=WHITE,
                                  fill_opacity=np.random.uniform(0.25, 0.7))
                              .move_to([np.random.uniform(-4.4, 4.4), np.random.uniform(-7.8, 7.8), 0])
                              for _ in range(140)]).set_z_index(-9).set_opacity(0)
        self.ground = VGroup(Line(LEFT * 5, RIGHT * 5, stroke_width=2),
                             DashedLine(LEFT * 5 + DOWN * 0.18, RIGHT * 5 + DOWN * 0.18, stroke_width=1.5, dash_length=0.12)
                             ).move_to(UP * GROUND, aligned_edge=UP).set_z_index(-5)
        self.ground[0].set_stroke(self.ink, opacity=0.5)
        self.ground[1].set_stroke(self.ink, opacity=0.25)
        self.add(self.bgrect, self.stars, self.ground)
        self.words = None

    # ------------------------------------------------------------------ helpers
    def sfx(self, name, gain=-14):
        name = halal_sfx(name)
        if name is None:
            return
        p = SFX / f"{name}.mp3"
        if not p.exists():
            p = SFX / f"{name}.wav"
        if p.exists():
            self.add_sound(str(p), gain=gain)

    def set_mood(self, mood, rt=0.8, extra=()):
        col, ink = BG[mood]
        anims = [self.bgrect.animate.set_fill(col),
                 self.ground[0].animate.set_stroke(ink, opacity=0.5),
                 self.ground[1].animate.set_stroke(ink, opacity=0.25),
                 self.stars.animate.set_opacity(1 if mood == "forest" else 0)]
        self.mood, self.ink = mood, ink
        self.play(*anims, *extra, run_time=rt)

    def words_mob(self, lines, size=76):
        """lines: list of strings; wrap the key word in *stars* to colour it orange."""
        rows = VGroup()
        for ln in lines:
            ln = plain(ln)
            if self.LANG == "ar":
                ln = "\u200f" + ln          # RLM: keep the line right-to-left even when it starts with a number
            markup = ""
            for k, part in enumerate(ln.split("*")):
                part = part.replace("&", "&amp;").replace("<", "&lt;")
                markup += f'<span foreground="{ORANGE}">{part}</span>' if k % 2 else part
            t = MarkupText(markup, font=self.FONT, weight=BOLD, font_size=size, color=self.ink)
            if t.width > 8.0:
                t.scale_to_fit_width(8.0)
            rows.add(t)
        return rows.arrange(DOWN, buff=0.22).move_to(UP * 4.3)

    def show(self, *lines, size=76, rt=0.5):
        new = self.words_mob(lines, size)
        anims = [FadeIn(new, shift=UP * 0.2)]
        if self.words is not None:
            anims.append(FadeOut(self.words, shift=UP * 0.2))
        self.play(*anims, run_time=rt)
        self.words = new
        return new

    def hide_words(self, rt=0.4):
        if self.words is not None:
            self.play(FadeOut(self.words), run_time=rt)
            self.words = None

    FIG = 1.3

    def fig(self, pose="stand", x=0.0, **kw):
        kw.setdefault("color", self.ink)
        kw.setdefault("scale", self.FIG)
        return stick(pose, **kw).move_to([x, GROUND, 0], aligned_edge=DOWN)

    def pose(self, f, pose, rt=0.5, **kw):
        kw.setdefault("color", self.ink)
        kw.setdefault("scale", self.FIG)
        new = stick(pose, **kw).move_to(f.get_bottom(), aligned_edge=DOWN)
        new.set_x(f[1].get_x() if len(f) > 1 else f.get_x())
        self.play(Transform(f, new), run_time=rt)

    def ripple(self, center, n=3, r=1.6, color=ORANGE, rt=1.4):
        rings = [Circle(radius=0.2, stroke_color=color, stroke_width=3).move_to(center) for _ in range(n)]
        self.play(LaggedStart(*[r_.animate(rate_func=rate_functions.ease_out_cubic).scale(r / 0.2).set_stroke(opacity=0)
                                for r_ in rings], lag_ratio=0.25), run_time=rt)
        self.remove(*rings)

    def until(self, tr, frac):
        t = tr.start_t + tr.duration * frac - self.renderer.time
        if t > 0.05:
            self.wait(t)

    def head_of(self, f):
        return f[1].get_center()

    def clear_stage(self, rt=0.5):
        keep = {self.bgrect, self.stars, self.ground}
        out = [m for m in self.mobjects if m not in keep]
        for m in out:
            m.clear_updaters()
        if out:
            self.play(*[FadeOut(m) for m in out], run_time=rt)
        self.words = None

    def outro(self, hold=1.8):
        for m in self.mobjects:
            m.clear_updaters()
        rtl = self.LANG == "ar"
        play_outro(self, [plain(x) for x in self.SOURCES], portrait=True, hold=hold,
                   heading="المصادر" if rtl else "Sources", font=self.FONT if rtl else "Inter", rtl=rtl)

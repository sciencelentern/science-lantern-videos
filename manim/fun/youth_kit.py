"""Youth-style vertical Shorts kit: fast hook, 3D emoji pop-ins, sound effects. No music (halal audio rule, see tools/halal_audio.py).

Assets: run ../tools/fetch_assets.sh once (Mixkit sound effects; not committed).
Emoji are Microsoft Fluent 3D (MIT) in assets/emoji.

Layout (9 x 16 frame): keep the top-left corner (x < -0.6, y > 6.7) free for the watermark
and the bottom strip (y < -5.4) free for captions.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *  # noqa: E402
from lecture_kit import LectureScene, rt  # noqa: E402
from halal_audio import halal_sfx  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
EMOJI = ROOT / "assets" / "emoji"
SFX = ROOT / "assets" / "sfx"

HOT = "#FF5A36"
LIME = "#B8F35A"
SKY = "#4FC3F7"
PINK = "#FF5FA2"
SUN = "#FFD23F"


def back_out(t):
    return rate_functions.ease_out_back(t)


class YouthShort(LectureScene):
    PORTRAIT = True
    CAP_LEN = 26
    ACCENT = SUN
    VOICE_SPEED = 1.15
    SFX_TRIM = -9          # extra dB on every sound effect, so the voice stays on top

    def setup_lecture(self):
        super().setup_lecture()
        from kokoro_service import KokoroService
        self.set_speech_service(KokoroService(voice="af_heart", speed=self.VOICE_SPEED))
        # soft colour glow behind everything
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=self.ACCENT, fill_opacity=0.035)
                        for r in (6.5, 5.0, 3.6)]).move_to(UP * 1.0)
        self.add(glow)
        self.bg = glow

    # ---------------------------------------------------------------- building blocks
    def T(self, s, size=60, color=WHITE, weight=HEAVY):
        return Text(s, font="Inter", font_size=size, color=color, weight=weight)

    def fit(self, m, w=8.2):
        return m.scale_to_fit_width(w) if m.width > w else m

    def emo(self, name, h=1.6):
        return ImageMobject(str(EMOJI / f"{name}.png")).set_height(h)

    def sfx(self, name, gain=-8, offset=0.0):
        name = halal_sfx(name)
        if name is None:
            return
        p = SFX / f"{name}.mp3"
        if not p.exists():
            p = SFX / f"{name}.wav"          # our own synthesized sounds (committed)
        if p.exists():
            self.add_sound(str(p), time_offset=offset, gain=gain + self.SFX_TRIM)

    def pop(self, *mobs, sound="pop_long", rt_=0.35, gain=-8):
        if sound:
            self.sfx(sound, gain)
        self.play(*[FadeIn(m, scale=0.2, rate_func=back_out) for m in mobs], run_time=rt_)

    def slam(self, text, color=None, pos=UP * 4.6, size=92, sound="bass_hit", gain=-5):
        t = self.fit(self.T(text, size, color or self.ACCENT)).move_to(pos)
        if sound:
            self.sfx(sound, gain)
        self.play(FadeIn(t, scale=1.8, rate_func=rate_functions.ease_out_cubic), run_time=0.25)
        return t

    def chip(self, text, color=None, txt_color=BLACK, size=40, pos=ORIGIN):
        t = self.T(text, size, txt_color)
        box = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.45, corner_radius=0.25,
                               fill_color=color or self.ACCENT, fill_opacity=1, stroke_width=0)
        return self.fit(VGroup(box, t), 8.4).move_to(pos)

    def until(self, tr, frac):
        """Wait until a fraction of the current voiceover has elapsed."""
        t = tr.start_t + tr.duration * frac - self.renderer.time
        if t > 0.05:
            self.wait(t)

    def row(self, *items, buff=0.35):
        return Group(*items).arrange(RIGHT, buff=buff)

    def shake(self, m, amp=0.12, n=6, rt_=0.4):
        def upd(mob, alpha):
            mob.move_to(c + RIGHT * amp * np.sin(alpha * n * TAU) * (1 - alpha))
        c = m.get_center()
        self.play(UpdateFromAlphaFunc(m, upd), run_time=rt_)

    def wipe(self, rtime=0.3, keep=()):
        out = [m for m in self.mobjects if m is not self.bg and m not in keep]
        for m in out:
            m.clear_updaters()
        if out:
            self.play(*[FadeOut(m, shift=LEFT * 0.6) for m in out], run_time=rtime)

    def follow(self, pos=DOWN * 3.9):
        return self.chip("Follow for more science!", SUN, BLACK, 40, pos)

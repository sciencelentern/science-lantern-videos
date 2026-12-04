"""Render the channel's brand assets (PNG). Run from manim/branding:

    manim -s -t -r 1024,1024 brand_assets.py LogoMark       # transparent icon
    manim -s    -r 800,800   brand_assets.py Avatar         # YouTube / social profile picture
    manim -s    -r 2560,1440 brand_assets.py Banner         # YouTube channel banner
    manim -s -t -r 1100,200  brand_assets.py Watermark      # burned into every video
    manim -s    -r 1920,1080 brand_assets.py LockupPreview  # logo lockup on dark
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from manim import *
from branding import logo_mark, wordmark, lockup, GOLD, NAVY, INK


class LogoMark(Scene):
    def construct(self):
        self.add(logo_mark(7.2))


class Avatar(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        disc = Circle(3.85, fill_color=INK, fill_opacity=1, stroke_color=GOLD, stroke_width=14)
        self.add(disc, logo_mark(5.0).shift(UP * 0.1))


class Banner(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        fw = config.frame_width
        rng = np.random.default_rng(4)
        stars = VGroup(*[Dot([rng.uniform(-fw / 2, fw / 2), rng.uniform(-4, 4), 0], radius=rng.uniform(0.01, 0.035),
                             color=WHITE, fill_opacity=rng.uniform(0.15, 0.6)) for _ in range(220)])
        waves = VGroup(*[FunctionGraph(lambda x, k=k: 0.18 * np.sin(1.3 * x + k) - 2.9 + 0.12 * k, x_range=[-fw / 2, fw / 2],
                                       stroke_color=GOLD, stroke_width=2, stroke_opacity=0.12 + 0.05 * k) for k in range(4)])
        lk = lockup(1.55).move_to(ORIGIN)          # inside YouTube's 1546x423 safe area
        tag = Text("science, explained with light", font="Inter", font_size=26, color=GREY_A).next_to(lk, DOWN, buff=0.3)
        self.add(stars, waves, lk, tag)


class Watermark(Scene):
    def construct(self):
        m = logo_mark(1.5)
        t = MarkupText('<span letter_spacing="1500">THE SCIENCE LANTERN</span>', font="Inter", weight=HEAVY, font_size=34, color=WHITE)
        n = MarkupText('<span letter_spacing="3000">O. DABOU, PhD</span>', font="Inter", weight=BOLD, font_size=24, color=GOLD)
        txt = VGroup(t, n).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        g = VGroup(m, txt).arrange(RIGHT, buff=0.3)
        g.scale_to_fit_width(config.frame_width * 0.94)
        if g.height > config.frame_height * 0.9:
            g.scale_to_fit_height(config.frame_height * 0.9)
        self.add(g)


class LockupPreview(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        self.add(lockup(2.2).scale_to_fit_width(config.frame_width * 0.85))

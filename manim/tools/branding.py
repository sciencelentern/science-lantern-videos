"""The Science Lantern: brand kit for Manim scenes.

    from branding import logo_mark, wordmark, lockup, play_outro, GOLD, NAVY

logo_mark()   the lantern icon: a lantern whose light is an atom
wordmark()    "THE SCIENCE LANTERN" + "O. DABOU, PhD"
lockup()      mark + wordmark side by side (or stacked)
play_outro()  end card with logo, name and the video's sources (silent, ~8-10 s)

The on-screen watermark is burned in at encode time:
    python finish_video.py out.mp4 --clips x.mp4 --srt x.srt --fast --watermark ../branding/watermark.png
"""
from manim import *

GOLD = "#FFC94D"
GOLD_LIGHT = "#FFE29A"
FLAME = "#FF8C42"
NAVY = "#0E1117"
INK = "#151C28"
NAME = "O. DABOU, PhD"
CHANNEL = "THE SCIENCE LANTERN"


def _flame(h=0.42):
    """Teardrop flame: rounded bottom, pointed top."""
    r = h * 0.38
    shape = VMobject()
    shape.set_points_smoothly([
        np.array([0, h * 0.62, 0]),
        np.array([r * 0.75, h * 0.05, 0]),
        np.array([r * 0.95, -h * 0.18, 0]),
        np.array([0, -h * 0.38, 0]),
        np.array([-r * 0.95, -h * 0.18, 0]),
        np.array([-r * 0.75, h * 0.05, 0]),
        np.array([0, h * 0.62, 0]),
    ])
    shape.set_fill(color=[GOLD_LIGHT, FLAME], opacity=1).set_stroke(width=0)
    shape.set_sheen_direction(UP)
    return shape


def logo_mark(size=2.0, glow=True):
    """Lantern whose light is an atom. size = overall height."""
    ring = Circle(0.16, stroke_color=GOLD, stroke_width=7).move_to(UP * 1.02)
    cap = Polygon([-0.5, 0.66, 0], [0.5, 0.66, 0], [0.22, 0.86, 0], [-0.22, 0.86, 0],
                  fill_color=GOLD, fill_opacity=1, stroke_width=0)
    body = RoundedRectangle(width=1.12, height=1.12, corner_radius=0.32, stroke_color=GOLD, stroke_width=8,
                            fill_color=INK, fill_opacity=1).move_to(DOWN * 0.03)
    bars = VGroup(*[Line(UP * 0.5, DOWN * 0.56, stroke_color=GOLD, stroke_width=3, stroke_opacity=0.35).shift(RIGHT * x)
                    for x in (-0.28, 0.28)])
    halo = VGroup(*[Circle(r, fill_color=GOLD, fill_opacity=o, stroke_width=0) for r, o in ((0.5, 0.10), (0.36, 0.14), (0.24, 0.2))]).move_to(DOWN * 0.03)
    orbits = VGroup(*[Ellipse(width=0.92, height=0.32, stroke_color=GOLD_LIGHT, stroke_width=3.2).rotate(a)
                      for a in (0, PI / 3, -PI / 3)]).move_to(DOWN * 0.03)
    electrons = VGroup(*[Dot(radius=0.045, color=WHITE).move_to(orbits[i].point_from_proportion(p))
                         for i, p in ((0, 0.12), (1, 0.62), (2, 0.37))])
    flame = _flame(0.36).move_to(DOWN * 0.03)
    base = VGroup(RoundedRectangle(width=0.96, height=0.14, corner_radius=0.06, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(DOWN * 0.67),
                  RoundedRectangle(width=0.6, height=0.1, corner_radius=0.04, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(DOWN * 0.8))
    parts = [body, bars] + ([halo] if glow else []) + [orbits, electrons, flame, cap, ring, base]
    g = VGroup(*parts)
    g.scale_to_fit_height(size)
    return g


def wordmark(scale=1.0, color=WHITE, name_color=GOLD):
    t1 = MarkupText(f'<span letter_spacing="2200">{CHANNEL}</span>', font="Inter", weight=HEAVY, font_size=44, color=color)
    t2 = MarkupText(f'<span letter_spacing="5000">{NAME}</span>', font="Inter", weight=BOLD, font_size=24, color=name_color)
    g = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    return g.scale(scale)


def lockup(size=1.6, stacked=False):
    m = logo_mark(size)
    w = wordmark()
    if stacked:
        w2 = VGroup(*[s.copy() for s in w]).arrange(DOWN, buff=0.18)
        return VGroup(m, w2).arrange(DOWN, buff=0.4)
    w.scale_to_fit_height(size * 0.62)
    return VGroup(m, w).arrange(RIGHT, buff=0.45)


def play_outro(scene, sources, portrait=False, hold=7.0, heading="Sources", font="Inter", rtl=False):
    """Clear the screen, show logo + name, then the list of sources."""
    if scene.mobjects:
        scene.play(*[FadeOut(m) for m in scene.mobjects], run_time=0.6)
    mark = logo_mark(1.6 if not portrait else 1.9)
    wm = wordmark(0.75 if not portrait else 0.62)
    if portrait:
        head = VGroup(mark, VGroup(*wm).arrange(DOWN, buff=0.15)).arrange(DOWN, buff=0.35).move_to(UP * 5.0)
    else:
        head = VGroup(mark, wm).arrange(RIGHT, buff=0.4).move_to(UP * 2.5)
    scene.play(FadeIn(mark, scale=0.6), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in wm], lag_ratio=0.4), run_time=0.9)
    title = Text(heading, font=font, weight=BOLD, font_size=30 if not portrait else 34, color=GOLD)
    mark = "\u200f• " if rtl else "• "          # RLM keeps an Arabic line right-to-left even if it holds Latin
    lines = VGroup(*[Text(mark + s, font=font, font_size=22 if not portrait else 24, color=GREY_A) for s in sources])
    max_w = 12.4 if not portrait else 8.2
    for ln in lines:
        if ln.width > max_w:
            ln.scale_to_fit_width(max_w)
    edge = RIGHT if rtl else LEFT
    block = VGroup(title, lines.arrange(DOWN, aligned_edge=edge, buff=0.16)).arrange(DOWN, aligned_edge=edge, buff=0.3)
    if portrait:
        block.next_to(head, DOWN, buff=0.8)
        if block.height > 7.5:
            block.scale_to_fit_height(7.5)
    else:
        block.next_to(head, DOWN, buff=0.55)
        if block.height > 4.0:
            block.scale_to_fit_height(4.0)
        block.set_x(0)
    scene.play(FadeIn(title), LaggedStart(*[FadeIn(l, shift=RIGHT * 0.1) for l in lines], lag_ratio=0.12), run_time=1.6)
    scene.wait(hold)

"""Shared pieces for the 'Metallurgy & Materials Science' lecture series (16:9, narrated).

Layout (same rules as lecture_kit): chapter badge top-left, keep the top-right corner
(x > 3.6, y > 3.2) free for the watermark and the bottom strip (y < -2.9) free for captions.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from lecture_kit import LectureScene, label, rt, boxed, stamp, GOLD, RED_M, GREEN_M, BLUE_M

SERIES = "Metallurgy & Materials Science"
PANEL = "#1A1F29"
LECTURES = ["Atoms & bonding", "Crystal structures", "Defects", "Diffusion", "Mechanical properties", "Strengthening",
            "Phase diagrams", "Iron-carbon & steels", "Heat treatment", "Phase transformations", "Failure", "Corrosion"]


def T(txt, size=26, color=WHITE, weight=NORMAL):
    return Text(txt, font="Inter", font_size=size, color=color, weight=weight)


def fitw(m, w):
    return m.scale_to_fit_width(w) if m.width > w else m


def chip(txt, color=GOLD, size=24, text_color=BLACK):
    t = T(txt, size, text_color, HEAVY)
    bg = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.26, corner_radius=0.12, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(bg, t.move_to(bg))


def card(width, height, color=GREY_C, fill=PANEL):
    return RoundedRectangle(width=width, height=height, corner_radius=0.18, fill_color=fill, fill_opacity=1, stroke_color=color, stroke_width=2)


class MetLecture(LectureScene):
    NUM = 1
    TITLE = ""
    SUBTITLE = ""

    # ---- opening ------------------------------------------------------------------------------------------
    def title_card(self):
        kick = T(SERIES.upper(), 26, GREY_B, BOLD)
        num = chip(f"LECTURE {self.NUM:02d}", GOLD, 26)
        title = fitw(T(self.TITLE, 76, WHITE, HEAVY), 12.6)
        sub = T(self.SUBTITLE, 32, GOLD, BOLD)
        return VGroup(kick, num, title, sub).arrange(DOWN, buff=0.35).move_to(UP * 0.2)

    def roadmap(self):
        tiles = VGroup()
        for i, name in enumerate(LECTURES):
            cur = i + 1 == self.NUM
            done = i + 1 < self.NUM
            bg = RoundedRectangle(width=3.05, height=1.1, corner_radius=0.14, fill_color=GOLD if cur else PANEL, fill_opacity=1 if cur else 0.95,
                                  stroke_color=GOLD if (cur or done) else GREY_D, stroke_width=3 if cur else 2)
            n = T(f"{i + 1:02d}", 22, BLACK if cur else GOLD, HEAVY)
            t = fitw(T(name, 24, BLACK if cur else WHITE, BOLD), 2.8)
            row = VGroup(n, t).arrange(DOWN, buff=0.1)
            tiles.add(VGroup(bg, row.move_to(bg)))
        tiles.arrange_in_grid(rows=3, cols=4, buff=(0.2, 0.22)).move_to(DOWN * 0.15)
        head = T(f"{SERIES}: the course", 30, GOLD, HEAVY).next_to(tiles, UP, buff=0.35)
        return VGroup(head, tiles)

    def objectives(self, items):
        head = T("In this lecture you will learn to:", 34, GOLD, HEAVY)
        rows = VGroup()
        for it in items:
            tick = VGroup(Circle(0.2, stroke_color=GOLD, stroke_width=3), T("✓", 22, GOLD, HEAVY))
            tick[1].move_to(tick[0])
            rows.add(VGroup(tick, fitw(T(it, 30, WHITE, NORMAL), 10.5)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        return VGroup(head, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(DOWN * 0.1)

    # ---- closing ------------------------------------------------------------------------------------------
    def check_card(self, question):
        head = chip("CHECK YOURSELF", GOLD, 24)
        q = T(question, 30, WHITE, BOLD)
        fitw(q, 11.5)
        return VGroup(head, q).arrange(DOWN, buff=0.3)

    def pause_badge(self):
        bars = VGroup(Rectangle(width=0.14, height=0.5), Rectangle(width=0.14, height=0.5)).arrange(RIGHT, buff=0.14).set_fill(WHITE, 1).set_stroke(width=0)
        c = Circle(0.45, stroke_color=WHITE, stroke_width=3)
        return VGroup(c, bars.move_to(c), T("pause and think", 24, GREY_A, BOLD).next_to(c, RIGHT, buff=0.2))

    def table(self, header, rows, col_w, size=24, head_color=GOLD):
        """Simple text table. Returns VGroup(header_row, rule, *rows); each row is a VGroup of cells."""
        def row(cells, color, weight):
            g = VGroup()
            x = 0
            for c, w in zip(cells, col_w):
                t = fitw(T(c, size, color, weight), w - 0.2)
                t.move_to([x + w / 2, 0, 0])
                g.add(t)
                x += w
            return g
        h = row(header, head_color, HEAVY)
        body = [row(r, WHITE, NORMAL) for r in rows]
        allr = VGroup(h, *body).arrange(DOWN, buff=0.32)
        for r in allr:
            for c, w in zip(r, col_w):
                pass
        x0 = allr.get_left()[0]
        for r in allr:
            x = x0
            for c, w in zip(r, col_w):
                c.set_x(x + w / 2)
                x += w
        rule = Line([x0, h.get_bottom()[1] - 0.14, 0], [x0 + sum(col_w), h.get_bottom()[1] - 0.14, 0], stroke_color=GOLD, stroke_width=2)
        return VGroup(h, rule, *body)

    def next_card(self, extra=None):
        nxt = self.NUM + 1
        if nxt > len(LECTURES):
            g = VGroup(T("That's the series.", 54, WHITE, HEAVY), T("Thank you for learning with us", 30, GOLD, BOLD)).arrange(DOWN, buff=0.4)
            return g
        head = T("NEXT LECTURE", 26, GREY_B, BOLD)
        num = chip(f"LECTURE {nxt:02d}", GOLD, 26)
        title = T(LECTURES[nxt - 1], 64, WHITE, HEAVY)
        g = VGroup(head, num, title)
        if extra is not None:
            g.add(extra)
        return g.arrange(DOWN, buff=0.35).move_to(UP * 0.2)

"""History: an animated vertical timeline with a moving 'you are here' marker.
Swap EVENTS for any story. For maps, use geopandas with a Natural Earth
shapefile and draw country outlines as Manim Polygons.

    manim history_timeline.py AlAndalus
"""
from manim import *

Text.set_default(font="Inter")
GOLD_ = "#E0B45A"

EVENTS = [
    (711, "Umayyad forces cross\nthe Strait of Gibraltar"),
    (756, "Emirate of Córdoba\nfounded"),
    (929, "Caliphate of Córdoba\nproclaimed"),
    (1031, "Caliphate breaks into\nTaifa kingdoms"),
    (1492, "Fall of Granada"),
]


class AlAndalus(Scene):
    def construct(self):
        title = Text("Al-Andalus", font_size=72, weight=BOLD, color=GOLD_).to_edge(UP, buff=1)
        self.play(Write(title))

        y0, y1 = 4.5, -6
        line = Line(UP * y0 + LEFT * 2.5, UP * y1 + LEFT * 2.5, color=GREY_B, stroke_width=4)
        self.play(Create(line))
        marker = Triangle(color=GOLD_, fill_opacity=1).scale(0.2).rotate(-PI / 2)

        for i, (year, text) in enumerate(EVENTS):
            # Evenly spaced so close dates never overlap
            dot = Dot(line.point_from_proportion(0.05 + 0.9 * i / (len(EVENTS) - 1)), color=GOLD_, radius=0.12)
            yr = Text(str(year), font_size=36, weight=BOLD).next_to(dot, LEFT, buff=0.3)
            lbl = Text(text, font_size=30, line_spacing=1.1).next_to(dot, RIGHT, buff=0.5)
            target = marker.copy().next_to(dot, LEFT, buff=1.6)
            if i == 0:
                marker.move_to(target); self.play(FadeIn(marker))
            else:
                self.play(marker.animate.move_to(target))
            self.play(GrowFromCenter(dot), FadeIn(yr, shift=RIGHT * 0.2), Write(lbl), run_time=1)
            self.wait(0.4)
        self.wait()

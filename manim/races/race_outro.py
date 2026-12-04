"""End cards (logo, name, sources) for the bar-chart race videos.

    manim -qh race_outro.py OutroGDP                       # 16:9
    manim -qh -r 1080,1920 race_outro.py OutroGDPPortrait  # 9:16
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from manim import *  # noqa: E402
from branding import play_outro, NAVY  # noqa: E402

GDP_SOURCES = [
    "World Bank, World Development Indicators: GDP (current US$), NY.GDP.MKTP.CD",
    "Data accessed Dec 2026 (last updated 11 Nov 2026); values not adjusted for inflation",
    "Flags: Twemoji by Twitter / jdecked, CC-BY 4.0",
]


GDP_SOURCES_P = [
    "World Bank, World Development Indicators",
    "GDP (current US$), series NY.GDP.MKTP.CD",
    "Last updated 11 Nov 2026; accessed Dec 2026",
    "Values not adjusted for inflation",
    "Flags: Twemoji (jdecked), CC-BY 4.0",
]


class OutroGDP(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        play_outro(self, GDP_SOURCES, portrait=False, hold=5.0)


class OutroGDPPortrait(Scene):
    def construct(self):
        config.frame_width = 9
        config.frame_height = 16
        self.camera.frame_width = 9
        self.camera.frame_height = 16
        self.camera.background_color = NAVY
        play_outro(self, GDP_SOURCES_P, portrait=True, hold=5.0)


POP_SOURCES = [
    "World Bank, World Development Indicators: Population, total (SP.POP.TOTL)",
    "Last updated 11 Nov 2026; accessed Dec 2026. Other estimates (e.g. UN) can differ by a year or two",
    "Flags: Twemoji by Twitter / jdecked, CC-BY 4.0",
]
POP_SOURCES_P = [
    "World Bank, World Development Indicators",
    "Population, total (SP.POP.TOTL)",
    "Last updated 11 Nov 2026; accessed Dec 2026",
    "UN estimates can differ by a year or two",
    "Flags: Twemoji (jdecked), CC-BY 4.0",
]


class OutroPop(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        play_outro(self, POP_SOURCES, portrait=False, hold=5.0)


class OutroPopPortrait(Scene):
    def construct(self):
        self.camera.frame_width = 9
        self.camera.frame_height = 16
        self.camera.background_color = NAVY
        play_outro(self, POP_SOURCES_P, portrait=True, hold=5.0)


GDP_SOURCES_AR = [
    "البنك الدولي، مؤشرات التنمية العالمية: الناتج المحلي الإجمالي (بالدولار الجاري)",
    "آخر تحديث 11 نوفمبر 2026؛ القيم غير معدّلة حسب التضخم",
    "صور الأعلام من مكتبة Twemoji برخصة CC-BY 4.0",
]
POP_SOURCES_AR = [
    "البنك الدولي، مؤشرات التنمية العالمية: إجمالي السكان",
    "آخر تحديث 11 نوفمبر 2026؛ تقديرات الأمم المتحدة قد تختلف بسنة أو سنتين",
    "صور الأعلام من مكتبة Twemoji برخصة CC-BY 4.0",
]


def _ar_outro(scene, sources, portrait):
    scene.camera.background_color = NAVY
    if portrait:
        scene.camera.frame_width = 9
        scene.camera.frame_height = 16
    play_outro(scene, sources, portrait=portrait, hold=5.0, heading="المصادر", font="Tajawal", rtl=True)


class OutroGDP_AR(Scene):
    def construct(self):
        _ar_outro(self, GDP_SOURCES_AR, False)


class OutroGDPPortrait_AR(Scene):
    def construct(self):
        _ar_outro(self, GDP_SOURCES_AR, True)


class OutroPop_AR(Scene):
    def construct(self):
        _ar_outro(self, POP_SOURCES_AR, False)


class OutroPopPortrait_AR(Scene):
    def construct(self):
        _ar_outro(self, POP_SOURCES_AR, True)

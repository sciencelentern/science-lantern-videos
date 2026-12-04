"""Schematic isothermal transformation (TTT) diagram for a eutectoid (0.76 wt% C) steel.

Shape after Callister Fig. 10.22 (nose near 540 C, below 1 s; Ms ~ 220 C), but the curves are a smooth schematic
model, defined here so that every number quoted in the videos is read from the same curves:
  log10 ts(T) = log10(0.7) + 1.3 u^2,  u = (T - 540)/160      for T >= 540   (start, 1 %)
  log10 ts(T) = log10(0.7) + 1.6 v^1.5, v = (540 - T)/320     for T <  540
  finish (99 %) = start + 1.3 decades (pearlite), rising smoothly to 1.6 decades (bainite);  50 % = start + 0.55 x that span
"""
import math
import numpy as np
from manim import *
from met_kit import T as Tx

TE, TNOSE, MS, M50, M90 = 727, 540, 220, 160, 110
P_COL, B_COL, M_COL, A_COL = "#F5B041", "#58D68D", "#AEB6BF", "#E59866"


def log_ts(Tc):
    if Tc >= TNOSE:
        return math.log10(0.7) + 1.3 * ((Tc - TNOSE) / 160) ** 2
    return math.log10(0.7) + 1.6 * ((TNOSE - Tc) / 320) ** 1.5


def span(Tc):
    """1.3 decades for pearlite, rising smoothly to 1.6 decades in the bainite range."""
    return 1.3 + 0.3 * min(max((TNOSE + 20 - Tc) / 100, 0), 1)


def log_tf(Tc):
    return log_ts(Tc) + span(Tc)


def log_t50(Tc):
    return log_ts(Tc) + 0.55 * span(Tc)


def times(Tc):
    """(start, 50 %, finish) in seconds."""
    return tuple(10 ** f(Tc) for f in (log_ts, log_t50, log_tf))


class TTT(VGroup):
    def __init__(self, c=ORIGIN, w=7.0, h=4.3, labels=True, size=20):
        super().__init__()
        self.ax = Axes(x_range=[0, 6, 1], y_range=[0, 800, 100], x_length=w, y_length=h, tips=False,
                       axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(c)
        ax = self.ax
        self.lc = lambda lt, Tc: ax.c2p(lt + 1, Tc)     # lt = log10(t / s)
        self.p = lambda t, Tc: self.lc(math.log10(t), Tc)
        self.xt = VGroup(*[MathTex(f"10^{{{k}}}", font_size=size + 6, color=GREY_A).next_to(self.lc(k, 0), DOWN, buff=0.1) for k in range(-1, 6)])
        self.yt = VGroup(*[Tx(str(v), size - 2, GREY_A).next_to(self.lc(-1, v), LEFT, buff=0.1) for v in (100, 200, 300, 400, 500, 600, 700, 800)])
        self.xl = Tx("time (s, log scale)", size, GREY_A, BOLD).next_to(self.xt, DOWN, buff=0.08)
        self.yl = Tx("T (°C)", size, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.1)
        Ts = np.linspace(MS + 2, TE - 8, 90)

        def curve(f, col, sw, dash=False):
            pts = [self.lc(min(f(Tc), 5), Tc) for Tc in Ts if f(Tc) <= 5.05]
            m = VMobject(stroke_color=col, stroke_width=sw).set_points_smoothly(pts)
            return DashedVMobject(m, num_dashes=40) if dash else m
        self.start = curve(log_ts, WHITE, 5)
        self.half = curve(log_t50, GREY_B, 3, dash=True)
        self.finish = curve(log_tf, WHITE, 5)
        self.te = DashedLine(self.lc(-1, TE), self.lc(5, TE), stroke_color=GOLD, stroke_width=3)
        self.tel = Tx("727 °C", size - 2, GOLD, BOLD).next_to(self.lc(5, TE), UP, buff=0.05).shift(LEFT * 0.45)
        self.ms = VGroup(*[DashedLine(self.lc(-1, v), self.lc(5, v), stroke_color=M_COL, stroke_width=3) for v in (MS, M50, M90)])
        self.msl = VGroup(*[Tx(s, size - 4, M_COL, BOLD).next_to(self.lc(5, v), UP, buff=0.04).shift(LEFT * 0.4) for s, v in (("Ms", MS), ("M50", M50), ("M90", M90))])
        self.add(ax, self.xt, self.yt, self.xl, self.yl, self.te, self.tel, self.start, self.half, self.finish, self.ms, self.msl)
        if labels:
            P = self.p
            lab = [("austenite (γ)", A_COL, (0.5, 690), size), ("γ → pearlite", P_COL, (30, 680), size - 4),
                   ("pearlite", P_COL, (2.5e3, 640), size + 2), ("bainite", B_COL, (3e3, 380), size + 2),
                   ("γ → bainite", B_COL, (50, 300), size - 2), ("martensite", M_COL, (3, 70), size + 2)]
            self.rlab = VGroup(*[Tx(s, z, col, HEAVY).move_to(P(*xy)) for s, col, xy, z in lab])
            self.add(self.rlab)

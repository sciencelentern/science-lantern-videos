"""Shared binary phase diagrams for Lecture 07 and its workshops (schematic, fitted to Callister's key points).

Cu-Ni (isomorphous): Tm(Cu) = 1085 C, Tm(Ni) = 1455 C. At 1250 C: CL = 31.5 wt% Ni, C_alpha = 42.5 wt% Ni.
Pb-Sn (eutectic):    Tm(Pb) = 327 C, Tm(Sn) = 232 C, eutectic 183 C at 61.9 wt% Sn,
                     alpha max 18.3 wt% Sn, beta max 97.8 wt% Sn; at 150 C: C_alpha = 11, C_beta = 98 wt% Sn.
"""
from met_kit import *
from scipy.optimize import brentq

L_COL, A_COL, B_COL = "#5DADE2", "#F5B041", "#58D68D"


def T_liq_cuni(c):
    return 1085 + 3.7 * c + 224.5 * (c / 100) * (1 - c / 100)


def T_sol_cuni(c):
    return 1085 + 3.7 * c + 31.7 * (c / 100) * (1 - c / 100)


def cuni_tie(T):
    """(C_L, C_alpha) in wt% Ni at temperature T (C), inside L + alpha."""
    return brentq(lambda c: T_liq_cuni(c) - T, 0, 100), brentq(lambda c: T_sol_cuni(c) - T, 0, 100)


def alpha_solvus(T):          # wt% Sn on the alpha solvus, 0..183 C
    return 1.5 + 16.8 * (T / 183) ** 2.87


def beta_solvus(T):           # wt% Sn on the beta solvus, 0..183 C
    return 99.0 - 1.2 * (T / 183) ** 2


class CuNi(VGroup):
    """Cu-Ni diagram. self.p(c, T) -> scene point. y axis 1000..1500 C drawn with shifted coordinates."""

    def __init__(self, c=ORIGIN, w=7.0, h=4.6, labels=True, size=24):
        super().__init__()
        self.ax = Axes(x_range=[0, 100, 20], y_range=[0, 500, 100], x_length=w, y_length=h, tips=False,
                       axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": True}).move_to(c)
        ax = self.ax
        self.p = lambda cc, T: ax.c2p(cc, T - 1000)
        xs = np.linspace(0, 100, 101)
        self.liq = VMobject(stroke_color=WHITE, stroke_width=5).set_points_smoothly([self.p(x, T_liq_cuni(x)) for x in xs])
        self.sol = VMobject(stroke_color=WHITE, stroke_width=5).set_points_smoothly([self.p(x, T_sol_cuni(x)) for x in xs])
        top = [self.p(x, 1500) for x in xs]
        self.Lreg = Polygon(*[self.p(x, T_liq_cuni(x)) for x in xs], *reversed(top), fill_color=L_COL, fill_opacity=0.18, stroke_width=0)
        self.Areg = Polygon(*[self.p(x, T_sol_cuni(x)) for x in xs], self.p(100, 1000), self.p(0, 1000), fill_color=A_COL, fill_opacity=0.18, stroke_width=0)
        self.LAreg = Polygon(*[self.p(x, T_liq_cuni(x)) for x in xs], *[self.p(x, T_sol_cuni(x)) for x in reversed(xs)], fill_color="#AF7AC5", fill_opacity=0.25, stroke_width=0)
        self.xt = VGroup(*[T(str(v), 20, GREY_A).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in (0, 20, 40, 60, 80, 100)])
        self.yt = VGroup(*[T(str(v), 20, GREY_A).next_to(self.p(0, v), LEFT, buff=0.12) for v in (1000, 1100, 1200, 1300, 1400, 1500)])
        self.xl = T("composition (wt% Ni)", size - 2, GREY_A, BOLD).next_to(self.xt, DOWN, buff=0.14)
        self.yl = T("T (°C)", size - 2, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.12)
        self.ends = VGroup(T("Cu", size, WHITE, HEAVY).next_to(self.xt[0], DOWN, buff=0.08),
                           T("Ni", size, WHITE, HEAVY).next_to(self.xt[-1], DOWN, buff=0.08))
        self.rlab = VGroup(T("L", size + 6, L_COL, HEAVY).move_to(self.p(30, 1420)),
                           T("α", size + 6, A_COL, HEAVY).move_to(self.p(70, 1120)),
                           T("L + α", size, "#D2B4DE", HEAVY).move_to(self.p(62, 1335)).rotate(0.42))
        self.add(self.Lreg, self.LAreg, self.Areg, ax, self.liq, self.sol, self.xt, self.yt, self.xl, self.yl, self.ends)
        if labels:
            self.add(self.rlab)


class PbSn(VGroup):
    """Pb-Sn diagram, 0..350 C. self.p(c, T) -> scene point."""

    def __init__(self, c=ORIGIN, w=7.4, h=4.6, labels=True, size=24):
        super().__init__()
        self.ax = Axes(x_range=[0, 100, 20], y_range=[0, 350, 50], x_length=w, y_length=h, tips=False,
                       axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": True}).move_to(c)
        ax = self.ax
        self.p = lambda cc, T: ax.c2p(cc, T)
        P = self.p
        Ts = np.linspace(0, 183, 40)
        a_solv = [P(alpha_solvus(t), t) for t in Ts]
        b_solv = [P(beta_solvus(t), t) for t in Ts]
        self.lines = VGroup(
            Line(P(0, 327), P(61.9, 183)), Line(P(100, 232), P(61.9, 183)),          # liquidus
            Line(P(0, 327), P(18.3, 183)), Line(P(100, 232), P(97.8, 183)),          # solidus
            Line(P(18.3, 183), P(97.8, 183)),                                        # eutectic isotherm
            VMobject().set_points_smoothly(a_solv), VMobject().set_points_smoothly(b_solv),
        ).set_stroke(WHITE, 5)
        fill = dict(stroke_width=0)
        self.Lreg = Polygon(P(0, 350), P(0, 327), P(61.9, 183), P(100, 232), P(100, 350), fill_color=L_COL, fill_opacity=0.18, **fill)
        self.Areg = Polygon(P(0, 0), P(0, 327), P(18.3, 183), *reversed(a_solv), fill_color=A_COL, fill_opacity=0.2, **fill)
        self.Breg = Polygon(P(100, 0), P(100, 232), P(97.8, 183), *reversed(b_solv), fill_color=B_COL, fill_opacity=0.2, **fill)
        self.ALreg = Polygon(P(0, 327), P(61.9, 183), P(18.3, 183), fill_color="#AF7AC5", fill_opacity=0.25, **fill)
        self.BLreg = Polygon(P(100, 232), P(97.8, 183), P(61.9, 183), fill_color="#AF7AC5", fill_opacity=0.25, **fill)
        self.ABreg = Polygon(*a_solv, *reversed(b_solv), fill_color="#AAB7B8", fill_opacity=0.12, **fill)
        self.xt = VGroup(*[T(str(v), 20, GREY_A).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in (0, 20, 40, 60, 80, 100)])
        self.yt = VGroup(*[T(str(v), 20, GREY_A).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (0, 100, 200, 300)])
        self.xl = T("composition (wt% Sn)", size - 2, GREY_A, BOLD).next_to(self.xt, DOWN, buff=0.14)
        self.yl = T("T (°C)", size - 2, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.12)
        self.ends = VGroup(T("Pb", size, WHITE, HEAVY).next_to(self.xt[0], DOWN, buff=0.08),
                           T("Sn", size, WHITE, HEAVY).next_to(self.xt[-1], DOWN, buff=0.08))
        self.rlab = VGroup(T("L", size + 6, L_COL, HEAVY).move_to(P(50, 290)),
                           T("α", size + 6, A_COL, HEAVY).move_to(P(5, 210)),
                           T("β", size + 6, B_COL, HEAVY).next_to(P(100, 200), RIGHT, buff=0.12),
                           T("α + β", size + 2, WHITE, HEAVY).move_to(P(55, 90)),
                           T("α + L", size - 2, "#D2B4DE", HEAVY).move_to(P(22, 225)),
                           T("β + L", size - 2, "#D2B4DE", HEAVY).move_to(P(84, 205)))
        self.add(self.Lreg, self.ALreg, self.BLreg, self.Areg, self.Breg, self.ABreg, ax, self.lines, self.xt, self.yt, self.xl, self.yl, self.ends)
        if labels:
            self.add(self.rlab)


# ---------------------------------------------------------------------------------------------------------------
# Fe-Fe3C (Callister Fig. 9.24 key points): eutectic 1147 C / 4.30 wt% C, eutectoid 727 C / 0.76 wt% C,
# max C in gamma 2.14 wt% (1147 C), max C in alpha 0.022 wt% (727 C), Fe3C = 6.70 wt% C, alpha->gamma 912 C.
G_COL, F_COL, C_COL = "#E59866", "#F5B041", "#BB8FCE"


class FeC(VGroup):
    """Iron-iron carbide diagram. full=True: 0..6.7 wt% C, 400..1600 C. full=False: steel zoom 0..2.2 wt% C, 500..1200 C."""

    def __init__(self, c=ORIGIN, w=7.0, h=4.4, full=True, labels=True, size=22):
        super().__init__()
        if full:
            xr, T0, T1, xt_v, yt_v = [0, 7, 1], 400, 1600, (0, 1, 2, 3, 4, 5, 6, 6.7), (400, 600, 800, 1000, 1200, 1400, 1600)
        else:
            xr, T0, T1, xt_v, yt_v = [0, 2.2, 0.5], 500, 1200, (0, 0.5, 1.0, 1.5, 2.0), (500, 600, 700, 800, 900, 1000, 1100, 1200)
        self.T0 = T0
        self.ax = Axes(x_range=xr, y_range=[0, T1 - T0, 100], x_length=w, y_length=h, tips=False,
                       axis_config={"color": GREY_B, "stroke_width": 3, "include_ticks": False}).move_to(c)
        ax = self.ax
        self.p = lambda cc, T: ax.c2p(min(cc, xr[1]), T - T0)
        P = self.p
        segs = [((0.022, 727), (6.70, 727)), ((0, 912), (0.76, 727)), ((0.76, 727), (2.14, 1147)), ((0, 912), (0.022, 727)),
                ((0.022, 727), (0.006, T0)), ((2.14, 1147), (6.70, 1147))]
        if full:
            segs += [((0, 1538), (4.30, 1147)), ((4.30, 1147), (6.70, 1252)), ((0.17, 1493), (2.14, 1147)), ((0, 1394), (0.09, 1493)), ((0.09, 1493), (0.53, 1493)), ((6.70, T0), (6.70, 1252))]
        self.lines = VGroup(*[Line(P(*a), P(*b)) for a, b in segs]).set_stroke(WHITE, 4)
        fill = dict(stroke_width=0)
        self.Greg = Polygon(P(0, 912), P(0.76, 727), P(2.14, 1147), P(0.17, 1493), P(0, 1394), fill_color=G_COL, fill_opacity=0.22, **fill) if full else \
            Polygon(P(0, 912), P(0.76, 727), P(1.97, 1100), P(2.2, 1200), P(0, 1200), fill_color=G_COL, fill_opacity=0.22, **fill)
        self.AFreg = Polygon(P(0.022, 727), P(6.70 if full else 2.2, 727), P(6.70 if full else 2.2, T0), P(0.006, T0), fill_color=C_COL, fill_opacity=0.14, **fill)
        self.Areg = Polygon(P(0, T0), P(0, 912), P(0.022, 727), P(0.006, T0), fill_color=F_COL, fill_opacity=0.35, **fill)
        self.AGreg = Polygon(P(0, 912), P(0.022, 727), P(0.76, 727), fill_color="#F0B27A", fill_opacity=0.12, **fill)
        self.add(self.AFreg, self.Areg, self.AGreg, self.Greg, ax, self.lines)
        if full:
            self.Lreg = Polygon(P(0, 1600), P(0, 1538), P(4.30, 1147), P(6.70, 1252), P(6.70, 1600), fill_color=L_COL, fill_opacity=0.16, **fill)
            self.add_to_back(self.Lreg)
        self.xt = VGroup(*[T(f"{v:g}", 18, GREY_A).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in xt_v])
        self.yt = VGroup(*[T(str(v), 18, GREY_A).next_to(P(0, v), LEFT, buff=0.1) for v in yt_v])
        self.xl = T("composition (wt% C)", size - 2, GREY_A, BOLD).next_to(self.xt, DOWN, buff=0.12)
        self.yl = T("T (°C)", size - 2, GREY_A, BOLD).next_to(ax.y_axis, UP, buff=0.12)
        self.add(self.xt, self.yt, self.xl, self.yl)
        if labels:
            if full:
                lab = [("L", L_COL, (3.2, 1450), size + 6), ("γ", G_COL, (0.9, 1050), size + 6), ("γ + L", WHITE, (2.6, 1280), size - 2),
                       ("γ + Fe3C", WHITE, (4.0, 950), size - 2), ("α + Fe3C", WHITE, (3.6, 560), size - 2), ("L + Fe3C", WHITE, (5.6, 1185), size - 6)]
            else:
                lab = [("γ  austenite", G_COL, (0.75, 1000), size + 2), ("α + γ", WHITE, (0.22, 770), size - 4), ("γ + Fe3C", WHITE, (1.75, 860), size - 2),
                       ("α + Fe3C", WHITE, (1.1, 600), size)]
            self.rlab = VGroup(*[T(s, z, col, HEAVY).move_to(P(*xy)) for s, col, xy, z in lab])
            self.add(self.rlab)

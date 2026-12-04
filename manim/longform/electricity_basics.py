"""Electricity from Scratch: static charge, voltage, current, resistance, capacitance and measurement (16:9).

    cd manim/longform
    manim electricity_basics.py ElectricityBasics
    python ../tools/finish_video.py ../../videos/2026-12-12_electricity-from-scratch_EN_16x9.mp4 \
        --clips media/videos/electricity_basics/1080p30/ElectricityBasics.mp4 \
        --srt   media/videos/electricity_basics/1080p30/ElectricityBasics.srt --caption-size 0.028
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from kokoro_service import KokoroService

GOLD_ = "#FFC94D"
POS = "#E74C3C"
NEG = "#3498DB"
WIRE = "#BDC3C7"
CAP = dict(max_subcaption_len=58)

N = {
    "intro": "Rub a balloon on your hair, and it sticks to the wall. Touch a doorknob after walking on carpet, and "
             "you feel a spark. That's static electricity. And the same physics, set in motion, powers every circuit "
             "in your phone. Let's build it up from scratch.",
    "charge": "Everything is made of atoms. In the center, protons carry positive charge. Around them, electrons carry "
              "negative charge, exactly equal in size. Normally they balance, and the atom is neutral.",
    "rub": "But electrons can be moved. When you rub a balloon on your hair, electrons transfer from your hair to the "
           "balloon. The balloon now has extra electrons: it's negatively charged. Your hair, missing electrons, is positive.",
    "forces": "Charged objects push and pull on each other. Like charges repel. Opposite charges attract. That's why "
              "your hair rises toward the balloon.",
    "wall": "The balloon even sticks to a neutral wall. Its negative charge pushes electrons in the wall slightly away, "
            "leaving the surface a little positive, and that's enough to hold it there.",
    "coulomb": "How strong is the force? Coulomb's law says it grows with the product of the two charges, and falls "
               "with the square of the distance. Double the distance, and the force drops to one quarter.",
    "field": "We can picture this with the electric field: lines that show which way a positive charge would be "
             "pushed. They start on positive charges, and end on negative ones.",
    "voltage": "Moving a charge against the field takes energy, like lifting a ball up a hill. Voltage measures that "
               "energy per unit of charge. One volt is one joule per coulomb. It's the electrical version of height.",
    "spark": "Walking on carpet can charge you to thousands of volts. When your finger gets close to a metal doorknob, "
             "the field in the air becomes so strong that the air itself breaks down, and charge jumps across as a spark. "
             "The voltage is high, but the amount of charge is tiny, and that's why it doesn't harm you.",
    "current": "Static electricity is charge that sits still. Electric current is charge on the move. Current is the "
               "amount of charge passing a point each second, measured in amperes. One amp is one coulomb per second.",
    "drift": "Surprisingly, electrons in a wire drift very slowly, often less than a millimeter per second. But they're "
             "all pushed at once, so the effect travels along the wire almost instantly. And by convention, current is "
             "drawn flowing from plus to minus, opposite to the electrons.",
    "circuit": "To keep current flowing, you need a closed loop: a circuit. A battery provides the voltage, wires carry "
               "the charge, and a component like a lamp uses the energy. Open the switch, and the flow stops everywhere.",
    "resistance": "Every component resists the flow. Inside a metal, moving electrons keep bumping into vibrating atoms "
                  "and defects in the crystal, losing energy as heat. That opposition is called resistance, measured in ohms.",
    "rhol": "Resistance depends on the material, and on the shape. A longer wire has more resistance. A thicker wire "
            "has less. R equals rho times L over A, where rho, the resistivity, belongs to the material itself.",
    "ohm": "And here is the most important formula in circuits: Ohm's law. Voltage equals current times resistance. "
           "Push with more voltage, and more current flows. Add resistance, and less flows. And the power turned into "
           "heat or light is voltage times current.",
    "series": "Resistors can be combined. In series, one after another, their resistances simply add. In parallel, "
              "side by side, the current has more paths to take, so the total resistance gets smaller.",
    "capacitor": "Now a different component: the capacitor. It's just two metal plates, separated by an insulator. "
                 "Connect a battery, and electrons pile up on one plate, while the other plate loses them. The charge is "
                 "stored, held by the electric field between the plates. It's static electricity, on purpose.",
    "capformula": "The charge it holds is proportional to the voltage: Q equals C times V. C is the capacitance, "
                  "measured in farads. Bigger plates, or a smaller gap, give more capacitance: C equals epsilon A over d.",
    "rc": "A capacitor doesn't charge instantly. Through a resistor, its voltage rises along a curve, reaching about "
          "sixty-three percent after one time constant: tau equals R times C. This simple timing is used everywhere, "
          "from camera flashes to computer chips.",
    "measure": "So how do we measure all this? With a multimeter. To measure voltage, connect it in parallel, across the "
               "component. The meter has a very high resistance, so it barely disturbs the circuit.",
    "ammeter": "To measure current, the charge has to flow through the meter. So you break the circuit, and connect the "
               "meter in series. In this mode, the meter has a very low resistance.",
    "ohmmeter": "To measure resistance, first disconnect the component from any power. The meter pushes a small, known "
                "current through it, measures the voltage, and uses Ohm's law to calculate R. Many meters measure "
                "capacitance in a similar way: they charge it with a known current, and time how fast the voltage rises.",
    "summary": "So here's the toolkit. Coulomb's law for the force between charges. Voltage, as energy per charge. "
               "Current, as charge per second. Ohm's law, connecting voltage, current, and resistance. Resistance from "
               "material and shape. And capacitance, storing charge. From a balloon on your hair, to the chips in your "
               "phone, it's the same physics. This is The Science Lantern.",
}
CAPS = {
    "coulomb": "Coulomb's law: F = k·q1·q2 / r². Double the distance, and the force drops to 1/4.",
    "voltage": "Voltage = energy per charge. 1 volt = 1 joule per coulomb: the electrical version of height.",
    "drift": "Electrons drift < 1 mm/s, but the push travels almost instantly. Conventional current: + to −.",
    "rhol": "Longer wire: more resistance. Thicker wire: less. R = ρL / A, with ρ the material's resistivity.",
    "capformula": "Q = C·V, capacitance C in farads. Bigger plates or a smaller gap: more C. C = εA / d.",
    "rc": "Through a resistor, a capacitor reaches ~63% after one time constant τ = R·C.",
}


def rt(x, lo=0.3):
    return max(lo, x)


def label(txt, size=26, color=WHITE, weight=NORMAL):
    return Text(txt, font_size=size, color=color, weight=weight)


def chapter(num, name):
    n = Text(f"{num:02d}", font_size=30, weight=BOLD, color=GOLD_)
    t = Text(name, font_size=30, weight=BOLD)
    row = VGroup(n, t).arrange(RIGHT, buff=0.25)
    bg = RoundedRectangle(width=row.width + 0.5, height=row.height + 0.3, corner_radius=0.18,
                          fill_color="#1A1F29", fill_opacity=0.9, stroke_color=GOLD_, stroke_width=2)
    return VGroup(bg, row.move_to(bg)).to_corner(UL, buff=0.35)


def charge(sign, r=0.18):
    col = POS if sign > 0 else NEG
    c = Circle(r, fill_color=col, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5)
    bar = Line(LEFT * r * 0.55, RIGHT * r * 0.55, stroke_color=WHITE, stroke_width=3)
    g = VGroup(c, bar)
    if sign > 0:
        g.add(Line(DOWN * r * 0.55, UP * r * 0.55, stroke_color=WHITE, stroke_width=3))
    return g


def big_charge(sign, r=0.55, text=None):
    col = POS if sign > 0 else NEG
    c = Circle(r, fill_color=col, fill_opacity=0.9, stroke_color=WHITE, stroke_width=3)
    sym = MathTex("+" if sign > 0 else "-", font_size=int(r * 110)).move_to(c)
    return VGroup(c, sym)


# ---- schematic symbols -------------------------------------------------------------------------
def resistor(a, b, color=WIRE, n=6, amp=0.16, lead=0.25):
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-d[1], d[0], 0])
    L = np.linalg.norm(b - a)
    p0, p1 = a + d * lead, b - d * lead
    pts = [a, p0]
    for k in range(1, 2 * n):
        pts.append(p0 + (p1 - p0) * k / (2 * n) + nrm * amp * (1 if k % 2 else -1))
    pts += [p1, b]
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(pts)


def battery(center, vertical=True, color=WIRE):
    c = np.array(center, float)
    if vertical:
        long_ = Line(c + LEFT * 0.35 + UP * 0.08, c + RIGHT * 0.35 + UP * 0.08, stroke_color=color, stroke_width=4)
        short = Line(c + LEFT * 0.18 + DOWN * 0.08, c + RIGHT * 0.18 + DOWN * 0.08, stroke_color=color, stroke_width=8)
        plus = MathTex("+", font_size=30, color=POS).move_to(c + RIGHT * 0.55 + UP * 0.2)
        minus = MathTex("-", font_size=30, color=NEG).move_to(c + RIGHT * 0.55 + DOWN * 0.2)
    else:
        long_ = Line(c + UP * 0.35 + LEFT * 0.08, c + DOWN * 0.35 + LEFT * 0.08, stroke_color=color, stroke_width=4)
        short = Line(c + UP * 0.18 + RIGHT * 0.08, c + DOWN * 0.18 + RIGHT * 0.08, stroke_color=color, stroke_width=8)
        plus = MathTex("+", font_size=30, color=POS).move_to(c + UP * 0.55 + LEFT * 0.2)
        minus = MathTex("-", font_size=30, color=NEG).move_to(c + UP * 0.55 + RIGHT * 0.2)
    return VGroup(long_, short, plus, minus)


def lamp(center, r=0.35, color=WIRE):
    c = Circle(r, stroke_color=color, stroke_width=4).move_to(center)
    x = VGroup(Line(c.get_center() + UL * r * 0.7, c.get_center() + DR * r * 0.7),
               Line(c.get_center() + UR * r * 0.7, c.get_center() + DL * r * 0.7)).set_stroke(color, 3)
    return VGroup(c, x)


def capacitor_sym(center, vertical=False, color=WIRE, gap=0.14, h=0.5):
    c = np.array(center, float)
    if not vertical:
        return VGroup(Line(c + LEFT * gap + UP * h, c + LEFT * gap + DOWN * h), Line(c + RIGHT * gap + UP * h, c + RIGHT * gap + DOWN * h)).set_stroke(color, 5)
    return VGroup(Line(c + UP * gap + LEFT * h, c + UP * gap + RIGHT * h), Line(c + DOWN * gap + LEFT * h, c + DOWN * gap + RIGHT * h)).set_stroke(color, 5)


def multimeter(center, reading="0.00", unit="V", mode="V", scale=1.0):
    body = RoundedRectangle(width=2.1, height=3.0, corner_radius=0.25, fill_color="#F1C40F", fill_opacity=1, stroke_color="#7D6608", stroke_width=3)
    face = RoundedRectangle(width=1.8, height=2.6, corner_radius=0.18, fill_color="#212F3D", fill_opacity=1, stroke_width=0)
    screen = Rectangle(width=1.5, height=0.62, fill_color="#A9DFBF", fill_opacity=1, stroke_width=0).move_to(face.get_top() + DOWN * 0.5)
    txt = Text(f"{reading} {unit}", font="DejaVu Sans Mono", font_size=26, color="#1B2631", weight=BOLD).move_to(screen)
    dial = Circle(0.42, fill_color="#566573", fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(face.get_center() + DOWN * 0.35)
    pointer = Line(dial.get_center(), dial.get_center() + UP * 0.38, stroke_color=WHITE, stroke_width=4)
    angle = {"V": 0.6, "A": -0.6, "Ω": 0.0, "F": 1.2}[mode]
    pointer.rotate(angle, about_point=dial.get_center())
    modes = VGroup(*[Text(m, font_size=18, color=WHITE).move_to(dial.get_center() + 0.62 * np.array([-np.sin(a), np.cos(a), 0]))
                     for m, a in (("V", 0.6), ("A", -0.6), ("Ω", 0.0), ("F", 1.2))])
    jacks = VGroup(Dot(face.get_bottom() + UP * 0.3 + LEFT * 0.4, radius=0.09, color=RED_C),
                   Dot(face.get_bottom() + UP * 0.3 + RIGHT * 0.4, radius=0.09, color=GREY_D))
    g = VGroup(body, face, screen, txt, dial, pointer, modes, jacks).move_to(center).scale(scale)
    g.screen_text = txt
    g.jacks = jacks
    return g


def probe_wire(a, b, color):
    a, b = np.array(a, float), np.array(b, float)
    mid = (a + b) / 2 + DOWN * 0.6
    return VGroup(CubicBezier(a, a + DOWN * 0.8, mid + (b - mid) * 0.5 + DOWN * 0.3, b, stroke_color=color, stroke_width=5),
                  Dot(b, radius=0.08, color=color))


class ElectricityBasics(VoiceoverScene):
    def say(self, key):
        return self.voiceover(text=N[key], subcaption=CAPS.get(key, N[key]), **CAP)

    def set_chapter(self, num, name):
        new = chapter(num, name)
        if getattr(self, "chap", None) is None:
            self.chap = new
            self.play(FadeIn(new), run_time=0.4)
        else:
            self.play(Transform(self.chap, new), run_time=0.4)

    def flow(self, path, n=14, color=NEG, reverse=False, tracker=None):
        """Dots moving along a closed path, driven by a ValueTracker 'tracker'."""
        def build():
            g = VGroup()
            for k in range(n):
                f = (tracker.get_value() * (-1 if reverse else 1) + k / n) % 1
                g.add(Dot(path.point_from_proportion(f), radius=0.07, color=color))
            return g
        return always_redraw(build)

    def construct(self):
        Text.set_default(font="Inter")
        self.set_speech_service(KokoroService(voice="af_heart", speed=1.0))
        self.chap = None

        # ---- Intro --------------------------------------------------------------------------------------
        title = Text("Electricity from Scratch", font_size=62, weight=HEAVY, color=GOLD_).to_edge(UP, buff=0.7)
        sub = Text("static charge → voltage → current → resistance → capacitance", font_size=28, color=GREY_A).next_to(title, DOWN, buff=0.25)
        bolt = VMobject(fill_color=GOLD_, fill_opacity=1, stroke_width=0).set_points_as_corners(
            [[0.2, 1.4, 0], [-0.6, -0.1, 0], [0.05, -0.1, 0], [-0.3, -1.4, 0], [0.7, 0.35, 0], [0.05, 0.35, 0], [0.2, 1.4, 0]]).move_to(DOWN * 0.8)
        with self.say("intro") as t:
            self.play(Write(title), run_time=1.2)
            self.play(DrawBorderThenFill(bolt), run_time=1.2)
            self.wait(rt(t.duration * 0.5 - 2.4, 0))
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=1.0)

        # ---- 1. Charge ------------------------------------------------------------------------------------
        nucleus = VGroup(*[charge(1, 0.17).move_to(p) for p in ([-0.12, 0.1, 0], [0.14, 0.08, 0], [0.0, -0.14, 0])])
        neutr = VGroup(*[Circle(0.17, fill_color=GREY_B, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(p)
                         for p in ([0.13, -0.16, 0], [-0.16, -0.12, 0], [0.02, 0.22, 0])])
        nuc = VGroup(neutr, nucleus).move_to(LEFT * 2.5 + DOWN * 0.2)
        orbits = VGroup(*[Ellipse(width=3.2, height=1.1, stroke_color=GREY_C, stroke_width=2).rotate(a).move_to(nuc) for a in (0, PI / 3, -PI / 3)])
        ang = ValueTracker(0)
        elec = always_redraw(lambda: VGroup(*[
            charge(-1, 0.15).move_to(orbits[i].point_from_proportion((ang.get_value() * (1 + 0.2 * i) + i / 3) % 1)) for i in range(3)]))
        info = VGroup(VGroup(charge(1, 0.2), label("proton: +e", 30)).arrange(RIGHT, buff=0.3),
                      VGroup(charge(-1, 0.2), label("electron: −e", 30)).arrange(RIGHT, buff=0.3),
                      MathTex(r"e = 1.602\times10^{-19}\ \text{C}", font_size=40),
                      label("3 protons + 3 electrons = neutral", 28, GOLD_, BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.0 + DOWN * 0.2)
        with self.say("charge") as t:
            self.play(FadeOut(VGroup(title, sub, bolt)), run_time=0.6)
            self.set_chapter(1, "Electric charge")
            self.play(FadeIn(nuc, scale=0.5), Create(orbits), run_time=1.0)
            self.add(elec)
            self.play(ang.animate.increment_value(0.6), FadeIn(info[0]), run_time=1.5, rate_func=linear)
            self.play(ang.animate.increment_value(0.6), FadeIn(info[1]), run_time=1.5, rate_func=linear)
            self.play(ang.animate.increment_value(0.5), Write(info[2]), run_time=1.2, rate_func=linear)
            rest = rt(t.duration - 5.0)
            self.play(ang.animate.increment_value(rest * 0.4), FadeIn(info[3]), run_time=rest, rate_func=linear)
        elec.clear_updaters()

        # ---- 2. Rubbing a balloon ------------------------------------------------------------------------
        head_c = LEFT * 3.2 + DOWN * 1.15
        head = Circle(1.15, fill_color="#F5CBA7", fill_opacity=1, stroke_width=0).move_to(head_c)
        eyes = VGroup(Dot(head_c + LEFT * 0.38 + UP * 0.1, radius=0.08, color="#1B2631"), Dot(head_c + RIGHT * 0.38 + UP * 0.1, radius=0.08, color="#1B2631"))
        smile = Arc(radius=0.35, start_angle=PI + 0.6, angle=PI - 1.2, color="#1B2631", stroke_width=4).move_to(head_c + DOWN * 0.35)
        roots = [head_c + 1.12 * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(0.35, PI - 0.35, 13)]

        def hair(lift=0.0, target=None):
            g = VGroup()
            for r in roots:
                out = (r - head_c) / np.linalg.norm(r - head_c)
                tip = r + out * 0.55 + np.array([0.25 * (1 if out[0] < 0 else -1), -0.35, 0]) * (1 - lift)
                if target is not None:
                    tip = tip + (target - tip) / np.linalg.norm(target - tip) * 0.9 * lift
                g.add(CubicBezier(r, r + out * 0.3, tip + out * 0.1, tip, stroke_color="#6E2C00", stroke_width=5))
            return g

        hair0 = hair()
        bal_c = head_c + UP * 2.0 + RIGHT * 0.2
        balloon = VGroup(Ellipse(width=1.5, height=1.85, fill_color="#C0392B", fill_opacity=1, stroke_width=0),
                         Triangle(fill_color="#922B21", fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI).shift(DOWN * 0.98),
                         CubicBezier(DOWN * 1.05, DOWN * 1.4 + RIGHT * 0.2, DOWN * 1.7 + LEFT * 0.2, DOWN * 2.1, stroke_color=GREY_B, stroke_width=2),
                         Ellipse(width=0.35, height=0.5, fill_color=WHITE, fill_opacity=0.35, stroke_width=0).shift(UL * 0.35))
        balloon.shift(bal_c - balloon[0].get_center() + UP * 0.35)
        hop = VGroup(*[charge(-1, 0.12).move_to(roots[k] + UP * 0.1) for k in (2, 5, 8, 11)])
        bal_neg = VGroup(*[charge(-1, 0.13).move_to(balloon[0].get_center() + np.array([0.45 * np.cos(a), 0.6 * np.sin(a) - 0.05, 0])) for a in np.linspace(PI + 0.4, TAU - 0.4, 5)])
        hair_pos = VGroup(*[charge(1, 0.13).move_to(roots[k] + (roots[k] - head_c) * 0.35) for k in (1, 4, 6, 9, 12)])
        neg_l = label("extra electrons: negative", 28, NEG, BOLD).move_to(RIGHT * 2.6 + UP * 2.0)
        pos_l = label("missing electrons: positive", 28, POS, BOLD).move_to(RIGHT * 2.6 + UP * 1.3)
        with self.say("rub") as t:
            self.play(FadeOut(VGroup(nuc, orbits, elec, info)), run_time=0.6)
            self.set_chapter(2, "Static electricity")
            self.play(FadeIn(VGroup(head, eyes, smile)), Create(hair0), FadeIn(balloon, shift=DOWN), run_time=1.0)
            self.play(balloon.animate.shift(DOWN * 0.45), run_time=0.4)
            for k in range(4):
                self.play(balloon.animate.shift(RIGHT * (0.5 if k % 2 == 0 else -0.5)), run_time=0.3)
            self.add(hop)
            self.play(LaggedStart(*[h.animate.move_to(bal_neg[i].get_center() + DOWN * 0.45) for i, h in enumerate(hop)], lag_ratio=0.2),
                      run_time=rt(t.duration * 0.15))
            self.play(balloon.animate.shift(UP * 0.45), hop.animate.shift(UP * 0.45), run_time=0.5)
            self.play(FadeIn(bal_neg), FadeOut(hop), FadeIn(neg_l), run_time=0.8)
            self.wait(rt(t.duration * 0.15, 0))
            self.play(FadeIn(hair_pos), FadeIn(pos_l), run_time=0.8)

        pair_like = VGroup(big_charge(-1, 0.45).move_to(RIGHT * 2.0 + UP * 1.4), big_charge(-1, 0.45).move_to(RIGHT * 3.6 + UP * 1.4))
        pair_op = VGroup(big_charge(-1, 0.45).move_to(RIGHT * 1.8 + DOWN * 0.9), big_charge(1, 0.45).move_to(RIGHT * 3.8 + DOWN * 0.9))
        rep = VGroup(Arrow(pair_like[0].get_left(), pair_like[0].get_left() + LEFT * 0.8, buff=0, color=WHITE),
                     Arrow(pair_like[1].get_right(), pair_like[1].get_right() + RIGHT * 0.8, buff=0, color=WHITE))
        att = VGroup(Arrow(pair_op[0].get_right(), pair_op[0].get_right() + RIGHT * 0.6, buff=0, color=GOLD_),
                     Arrow(pair_op[1].get_left(), pair_op[1].get_left() + LEFT * 0.6, buff=0, color=GOLD_))
        like_l = label("like charges repel", 28, WHITE, BOLD).next_to(pair_like, DOWN, buff=0.15).shift(UP * 0.0)
        op_l = label("opposites attract", 28, GOLD_, BOLD).next_to(pair_op, DOWN, buff=0.15)
        hair_up = hair(1.0, bal_c)
        with self.say("forces") as t:
            self.play(FadeOut(neg_l), FadeOut(pos_l), run_time=0.4)
            self.play(FadeIn(pair_like), run_time=0.5)
            self.play(pair_like[0].animate.shift(LEFT * 0.5), pair_like[1].animate.shift(RIGHT * 0.5), GrowArrow(rep[0].shift(LEFT * 0.5)),
                      GrowArrow(rep[1].shift(RIGHT * 0.5)), FadeIn(like_l), run_time=1.0)
            self.play(FadeIn(pair_op), run_time=0.5)
            self.play(pair_op[0].animate.shift(RIGHT * 0.3), pair_op[1].animate.shift(LEFT * 0.3), GrowArrow(att[0].shift(RIGHT * 0.3)),
                      GrowArrow(att[1].shift(LEFT * 0.3)), FadeIn(op_l), run_time=1.0)
            self.wait(rt(t.duration * 0.6 - 3.4, 0))
            hair_pos_up = VGroup(*[p.copy().move_to(hair_up[[1, 4, 6, 9, 12][i]].get_end()) for i, p in enumerate(hair_pos)])
            self.play(Transform(hair0, hair_up), Transform(hair_pos, hair_pos_up), run_time=rt(t.duration * 0.3))

        wall = Rectangle(width=1.0, height=5.6, fill_color="#7F8C8D", fill_opacity=1, stroke_width=0).move_to(RIGHT * 3.4 + DOWN * 0.1)
        w_pos = VGroup(*[charge(1, 0.11).move_to(wall.get_left() + RIGHT * 0.17 + UP * y) for y in np.linspace(-1.0, 1.0, 5)])
        w_neg = VGroup(*[charge(-1, 0.11).move_to(wall.get_right() + LEFT * 0.17 + UP * y) for y in np.linspace(-1.0, 1.0, 5)])
        bal2 = balloon.copy()
        b2neg = bal_neg.copy()
        wall_l = VGroup(label("neutral wall,", 26, GREY_A), label("surface slightly +", 26, POS, BOLD)).arrange(DOWN, buff=0.08).next_to(wall, LEFT, buff=0.3).shift(DOWN * 2.0)
        with self.say("wall") as t:
            self.play(FadeOut(VGroup(head, eyes, smile, hair0, hair_pos, pair_like, pair_op, rep, att, like_l, op_l)), run_time=0.6)
            self.play(FadeIn(wall), VGroup(balloon, bal_neg).animate.move_to(RIGHT * 1.6 + UP * 0.6), run_time=1.0)
            self.play(FadeIn(w_pos), FadeIn(w_neg), run_time=0.8)
            self.play(VGroup(balloon, bal_neg).animate.next_to(wall, LEFT, buff=0.02), run_time=rt(t.duration * 0.3), rate_func=rush_into)
            self.play(FadeIn(wall_l), run_time=0.6)

        # ---- 3. Coulomb ---------------------------------------------------------------------------------
        r = ValueTracker(2.0)
        qa = big_charge(1, 0.45)
        qb = big_charge(-1, 0.45)
        cen = LEFT * 3.4 + UP * 0.7

        def coulomb_pair():
            d = r.get_value()
            a = qa.copy().move_to(cen + LEFT * d / 2 * 1.4)
            b = qb.copy().move_to(cen + RIGHT * d / 2 * 1.4)
            f = min(3.2, 2.2 / d ** 2 * 2)
            fa = Arrow(a.get_right(), a.get_right() + RIGHT * f * 0.6, buff=0, color=GOLD_, stroke_width=7, max_tip_length_to_length_ratio=0.3)
            fb = Arrow(b.get_left(), b.get_left() + LEFT * f * 0.6, buff=0, color=GOLD_, stroke_width=7, max_tip_length_to_length_ratio=0.3)
            rl = DoubleArrow(a.get_center() + DOWN * 0.9, b.get_center() + DOWN * 0.9, buff=0, color=GREY_B, stroke_width=3, tip_length=0.15)
            rr = MathTex("r", font_size=36).next_to(rl, DOWN, buff=0.08)
            return VGroup(a, b, fa, fb, rl, rr)

        cp = always_redraw(coulomb_pair)
        law = MathTex(r"F", "=", "k", r"\frac{q_1 q_2}{r^2}", font_size=72).move_to(RIGHT * 3.3 + UP * 2.0)
        k_l = MathTex(r"k \approx 8.99\times10^{9}\ \text{N}\,\text{m}^2/\text{C}^2", font_size=32, color=GREY_A).next_to(law, DOWN, buff=0.25)
        axf = Axes(x_range=[0.8, 4.2, 1], y_range=[0, 3.6, 1], x_length=5.0, y_length=2.6, tips=False,
                   axis_config={"color": GREY_B, "include_ticks": False}).move_to(RIGHT * 3.3 + DOWN * 1.4)
        fcur = axf.plot(lambda x: 2.2 / x ** 2 * 1.5 / 1.0 if x > 0.8 else 3.4, x_range=[0.82, 4.1], color=GOLD_, stroke_width=5)
        fdot = always_redraw(lambda: Dot(axf.c2p(r.get_value(), 2.2 / r.get_value() ** 2 * 1.5), color=WHITE, radius=0.08))
        axl = VGroup(label("distance r", 22, GREY_B).next_to(axf, DOWN, buff=0.08), label("force", 22, GREY_B).next_to(axf, LEFT, buff=0.08))
        quarter = label("2× distance → ¼ force", 30, GOLD_, BOLD).move_to(LEFT * 3.4 + DOWN * 2.2)
        with self.say("coulomb") as t:
            self.play(FadeOut(VGroup(wall, w_pos, w_neg, balloon, bal_neg, wall_l)), run_time=0.6)
            self.set_chapter(3, "Coulomb's law")
            self.play(FadeIn(cp), Write(law), run_time=1.2)
            self.play(FadeIn(k_l), Create(axf), FadeIn(axl), Create(fcur), FadeIn(fdot), run_time=1.2)
            self.play(r.animate.set_value(1.2), run_time=rt(t.duration * 0.2))
            self.play(r.animate.set_value(2.4), run_time=rt(t.duration * 0.25))
            self.play(FadeIn(quarter), r.animate.set_value(1.2), run_time=1.0)
            self.play(r.animate.set_value(2.4), run_time=1.2)

        # ---- 4. Field ------------------------------------------------------------------------------------
        p1, p2 = LEFT * 2.2 + DOWN * 0.1, RIGHT * 2.2 + DOWN * 0.1

        def E(p):
            v = np.zeros(3)
            for q, c in ((1, p1), (-1, p2)):
                d = p - c
                n = np.linalg.norm(d) + 0.25
                v += q * d / n ** 3
            return v

        def trace_line(start, step=0.04, n=400):
            pts = [start]
            p = np.array(start, float)
            for _ in range(n):
                e = E(p)
                m = np.linalg.norm(e)
                if m < 1e-6:
                    break
                p = p + step * e / m
                pts.append(p.copy())
                if np.linalg.norm(p - p2) < 0.35 or abs(p[0]) > 7.3 or abs(p[1] + 0.1) > 3.0:
                    break
            return pts

        flines = VGroup()
        arrows_f = VGroup()
        for ang in np.linspace(0, TAU, 17)[:-1]:
            pts = trace_line(p1 + 0.45 * np.array([np.cos(ang), np.sin(ang), 0]))
            if len(pts) < 4:
                continue
            ln = VMobject(stroke_color="#5DADE2", stroke_width=3, stroke_opacity=0.85).set_points_smoothly(pts[::3] + [pts[-1]])
            flines.add(ln)
            k = len(pts) // 2
            d = pts[k + 1] - pts[k]
            arrows_f.add(Arrow(pts[k] - d * 4, pts[k] + d * 4, buff=0, color="#5DADE2", stroke_width=4,
                               max_tip_length_to_length_ratio=0.9, max_stroke_width_to_length_ratio=20))
        qp, qn = big_charge(1, 0.42).move_to(p1), big_charge(-1, 0.42).move_to(p2)
        f_l = MathTex(r"\vec E = \frac{\vec F}{q}", font_size=48).move_to(RIGHT * 5.4 + UP * 2.4)
        test_path = flines[4] if len(flines) > 4 else flines[0]
        tq = charge(1, 0.14)
        tq_t = ValueTracker(0)
        tq_m = always_redraw(lambda: tq.copy().move_to(test_path.point_from_proportion(tq_t.get_value())))
        tq_l = label("test charge", 22, POS).next_to(test_path.point_from_proportion(0.15), UP, buff=0.2)
        with self.say("field") as t:
            cp.clear_updaters(); fdot.clear_updaters()
            self.play(FadeOut(VGroup(cp, law, k_l, axf, fcur, fdot, axl, quarter)), run_time=0.6)
            self.set_chapter(4, "Electric field")
            self.play(FadeIn(qp), FadeIn(qn), run_time=0.6)
            self.play(LaggedStart(*[Create(l) for l in flines], lag_ratio=0.08), run_time=rt(t.duration * 0.35))
            self.play(FadeIn(arrows_f), FadeIn(f_l), run_time=0.7)
            self.add(tq_m)
            self.play(FadeIn(tq_l), tq_t.animate.set_value(0.95), run_time=rt(t.duration * 0.45), rate_func=smooth)
        tq_m.clear_updaters()
        stream = VGroup(flines, arrows_f, tq_m, tq_l)

        # ---- 5. Voltage ----------------------------------------------------------------------------------
        hill = VMobject(stroke_color=WHITE, stroke_width=4).set_points_smoothly([[-6, -2.2, 0], [-4, -2.1, 0], [-2, -0.5, 0], [-0.5, 1.2, 0], [0.6, 1.5, 0]])
        hill_fill = VGroup(hill.copy().set_stroke(width=0))
        ball_t = ValueTracker(0.05)
        ball = always_redraw(lambda: Circle(0.28, fill_color=POS, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
                             .move_to(hill.point_from_proportion(ball_t.get_value()) + UP * 0.3))
        hi_l = label("high voltage", 26, POS, BOLD).move_to([0.2, 2.2, 0])
        lo_l = label("low voltage", 26, NEG, BOLD).move_to([-5.2, -1.6, 0])
        vdef = MathTex(r"V", "=", r"\frac{W}{q}", font_size=72).move_to(RIGHT * 3.6 + UP * 1.4)
        vunit = MathTex(r"1\ \text{V} = 1\ \text{J/C}", font_size=46, color=GOLD_).next_to(vdef, DOWN, buff=0.4)
        with self.say("voltage") as t:
            self.play(FadeOut(VGroup(stream, qp, qn, f_l)), run_time=0.6)
            self.set_chapter(5, "Voltage")
            self.play(Create(hill), FadeIn(ball), FadeIn(lo_l), run_time=1.0)
            self.play(ball_t.animate.set_value(0.95), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(hi_l), Write(vdef), run_time=1.2)
            self.wait(rt(t.duration * 0.2, 0))
            self.play(Write(vunit), run_time=1.0)
            self.play(ball_t.animate.set_value(0.08), run_time=rt(t.duration * 0.2), rate_func=rush_into)
        ball.clear_updaters()

        finger = VGroup(RoundedRectangle(width=3.2, height=0.75, corner_radius=0.37, fill_color="#F5CBA7", fill_opacity=1, stroke_width=0),
                        Ellipse(width=0.45, height=0.35, fill_color="#FADBD8", fill_opacity=1, stroke_width=0).shift(RIGHT * 1.25 + UP * 0.12)).move_to(LEFT * 3.0 + UP * 0.3)
        knob = VGroup(Circle(0.75, fill_color="#B7950B", fill_opacity=1, stroke_color="#7D6608", stroke_width=4),
                      Rectangle(width=0.3, height=1.6, fill_color="#7D6608", fill_opacity=1, stroke_width=0).shift(RIGHT * 0.9)).move_to(RIGHT * 1.4 + UP * 0.3)
        rngs = np.random.default_rng(2)
        a_, b_ = finger.get_right() + LEFT * 0.05, knob[0].get_left() + RIGHT * 0.05
        zz = [a_] + [a_ + (b_ - a_) * k / 7 + UP * rngs.uniform(-0.25, 0.25) for k in range(1, 7)] + [b_]
        spark = VMobject(stroke_color=WHITE, stroke_width=7).set_points_as_corners(zz)
        glow = spark.copy().set_stroke("#AED6F1", width=18, opacity=0.5)
        facts = VGroup(label("you: thousands of volts", 28, POS, BOLD), label("air breaks down at ≈ 3 million V/m", 26, GREY_A),
                       label("tiny charge → harmless", 26, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.5).shift(DOWN * 1.7)
        with self.say("spark") as t:
            self.play(FadeOut(VGroup(hill, ball, hi_l, lo_l, vdef, vunit)), run_time=0.6)
            self.play(FadeIn(finger, shift=RIGHT), FadeIn(knob), run_time=0.8)
            self.play(FadeIn(facts[0]), run_time=0.6)
            self.play(finger.animate.shift(RIGHT * 0.9), run_time=rt(t.duration * 0.25))
            a_, b_ = finger.get_right() + LEFT * 0.05, knob[0].get_left() + RIGHT * 0.05
            zz = [a_] + [a_ + (b_ - a_) * k / 7 + UP * rngs.uniform(-0.2, 0.2) for k in range(1, 7)] + [b_]
            spark.set_points_as_corners(zz); glow.set_points_as_corners(zz)
            self.play(Create(glow), Create(spark), Flash((a_ + b_) / 2, color=WHITE, flash_radius=0.6, num_lines=14), run_time=0.35)
            self.play(FadeOut(spark), FadeOut(glow), run_time=0.4)
            self.play(FadeIn(facts[1]), run_time=0.6)
            self.wait(rt(t.duration * 0.2, 0))
            self.play(FadeIn(facts[2]), run_time=0.6)

        # ---- 6. Current ----------------------------------------------------------------------------------
        wire = RoundedRectangle(width=12, height=1.6, corner_radius=0.8, fill_color="#B87333", fill_opacity=0.35, stroke_color="#B87333", stroke_width=4).move_to(UP * 0.6)
        ions = VGroup(*[Circle(0.12, fill_color="#B87333", fill_opacity=0.8, stroke_width=0).move_to([x, y, 0])
                        for x in np.arange(-5.4, 5.5, 0.6) for y in (0.1, 0.6, 1.1)])
        rng_e = np.random.default_rng(3)
        e0 = [np.array([rng_e.uniform(-5.6, 5.6), rng_e.uniform(0.0, 1.2), 0]) for _ in range(30)]
        drift = ValueTracker(0)
        edots = always_redraw(lambda: VGroup(*[charge(-1, 0.09).move_to([((p[0] + 5.6 - drift.get_value()) % 11.2) - 5.6, p[1], 0]) for p in e0]))
        gate = DashedLine(UP * 1.6, DOWN * 0.4, color=GOLD_, dash_length=0.12).move_to(UP * 0.6)
        idef = MathTex(r"I", "=", r"\frac{Q}{t}", font_size=64).move_to(LEFT * 3.2 + DOWN * 1.6)
        iunit = MathTex(r"1\ \text{A} = 1\ \text{C/s}", font_size=44, color=GOLD_).move_to(RIGHT * 2.0 + DOWN * 1.6)
        with self.say("current") as t:
            self.play(FadeOut(VGroup(finger, knob, facts)), run_time=0.6)
            self.set_chapter(6, "Electric current")
            self.play(FadeIn(wire), FadeIn(ions), FadeIn(edots), run_time=0.8)
            self.play(drift.animate.increment_value(2.0), Create(gate), run_time=rt(t.duration * 0.35), rate_func=linear)
            self.play(drift.animate.increment_value(1.2), Write(idef), run_time=rt(t.duration * 0.25), rate_func=linear)
            self.play(drift.animate.increment_value(1.2), Write(iunit), run_time=rt(t.duration * 0.25), rate_func=linear)

        pulse = ValueTracker(-6)
        wave = always_redraw(lambda: Rectangle(width=1.0, height=1.6, fill_color=GOLD_, fill_opacity=0.35, stroke_width=0).move_to([pulse.get_value(), 0.6, 0]))
        slow_l = label("electrons: < 1 mm/s", 28, NEG, BOLD).move_to(LEFT * 3.4 + DOWN * 1.6)
        fast_l = label("the push: almost instant", 28, GOLD_, BOLD).move_to(RIGHT * 2.8 + DOWN * 1.6)
        conv = VGroup(Arrow(LEFT * 2.5, RIGHT * 2.5, color=POS, stroke_width=8), label("conventional current: + → −", 26, POS, BOLD)).arrange(DOWN, buff=0.1).move_to(UP * 2.75)
        eflow = VGroup(Arrow(RIGHT * 1.2, LEFT * 1.2, color=NEG, stroke_width=6), label("electron flow", 22, NEG)).arrange(RIGHT, buff=0.2).move_to(DOWN * 2.45)
        with self.say("drift") as t:
            self.play(FadeOut(idef), FadeOut(iunit), FadeOut(gate), FadeIn(slow_l), drift.animate.increment_value(0.8), run_time=rt(t.duration * 0.25), rate_func=linear)
            self.add(wave)
            self.play(pulse.animate.set_value(6), FadeIn(fast_l), drift.animate.increment_value(0.3), run_time=1.0, rate_func=linear)
            self.remove(wave)
            self.wait(rt(t.duration * 0.25 - 1.0, 0))
            self.play(FadeIn(conv), FadeIn(eflow), drift.animate.increment_value(1.6), run_time=rt(t.duration * 0.4), rate_func=linear)
        edots.clear_updaters()

        # ---- 7. Circuit -----------------------------------------------------------------------------------
        TL, TR, BR, BL = np.array([-4, 2.0, 0]), np.array([4, 2.0, 0]), np.array([4, -2.0, 0]), np.array([-4, -2.0, 0])
        loop = VMobject().set_points_as_corners([TL, TR, BR, BL, TL])
        bat = battery([-4, 0, 0], vertical=False)
        lmp = lamp([0, 2.0, 0], 0.45)
        sw_closed = ValueTracker(0)
        sw_a, sw_b = np.array([-0.6, -2.0, 0]), np.array([0.6, -2.0, 0])

        def switch():
            ang_ = (1 - sw_closed.get_value()) * 35 * DEGREES
            tip = sw_a + 1.2 * np.array([np.cos(ang_), np.sin(ang_), 0])
            return VGroup(Line(sw_a, tip, stroke_color=WIRE, stroke_width=5), Dot(sw_a, color=WIRE), Dot(sw_b, color=WIRE))

        sw = always_redraw(switch)
        wires = VGroup(Line(TL, [-0.45, 2.0, 0]), Line([0.45, 2.0, 0], TR), Line(TR, BR), Line(BR, sw_b), Line(sw_a, BL),
                       Line(BL, [-4, -0.35, 0]), Line([-4, 0.35, 0], TL)).set_stroke(WIRE, 5)
        glow_l = always_redraw(lambda: Circle(0.45 + 0.5 * sw_closed.get_value(), fill_color=GOLD_, fill_opacity=0.45 * sw_closed.get_value(), stroke_width=0).move_to([0, 2.0, 0]))
        cflow = ValueTracker(0)

        def circuit_dots():
            g = VGroup()
            if sw_closed.get_value() < 0.99:
                return g
            for k in range(22):
                f = (-cflow.get_value() + k / 22) % 1
                g.add(Dot(loop.point_from_proportion(f), radius=0.07, color=NEG))
            return g

        cdots = always_redraw(circuit_dots)
        c_lbls = VGroup(label("battery: provides voltage", 24, GREY_A).next_to(bat, LEFT, buff=0.25).shift(DOWN * 0.0),
                        label("lamp: uses the energy", 24, GREY_A).next_to(lmp, UP, buff=0.2),
                        label("switch", 24, GREY_A).next_to(sw_b, DOWN, buff=0.25).shift(LEFT * 0.6))
        c_lbls[0].scale(0.9).next_to(bat, RIGHT, buff=0.3)
        with self.say("circuit") as t:
            self.play(FadeOut(VGroup(wire, ions, edots, slow_l, fast_l, conv, eflow)), run_time=0.6)
            self.set_chapter(7, "The circuit")
            self.play(Create(wires), FadeIn(bat), FadeIn(lmp), FadeIn(sw), FadeIn(glow_l), run_time=1.2)
            self.play(FadeIn(c_lbls), run_time=0.6)
            self.play(sw_closed.animate.set_value(1), run_time=0.6)
            self.add(cdots)
            self.play(cflow.animate.increment_value(rt(t.duration * 0.6 - 2.4) * 0.12), run_time=rt(t.duration * 0.6 - 2.4), rate_func=linear)
            self.play(sw_closed.animate.set_value(0), run_time=0.5)
            self.wait(rt(t.duration * 0.4 - 0.5, 0))

        # ---- 8. Resistance ---------------------------------------------------------------------------------
        jig = ValueTracker(0)
        lat_pts = [np.array([x, y, 0]) for x in np.arange(-5.6, 5.7, 0.9) for y in np.arange(-1.6, 2.1, 0.9)]
        rng_j = np.random.default_rng(8)
        ph = rng_j.uniform(0, TAU, (len(lat_pts), 2))
        lattice = always_redraw(lambda: VGroup(*[
            Circle(0.2, fill_color="#B87333", fill_opacity=0.9, stroke_color="#F0B27A", stroke_width=2).move_to(
                p + 0.07 * np.array([np.sin(jig.get_value() * 9 + ph[i, 0]), np.sin(jig.get_value() * 11 + ph[i, 1]), 0]))
            for i, p in enumerate(lat_pts)]))
        zig = [np.array([-6.2, 0.4, 0])]
        for k in range(14):
            zig.append(zig[-1] + np.array([0.85, rng_j.uniform(-0.9, 0.9), 0]))
            zig[-1][1] = np.clip(zig[-1][1], -1.5, 2.0)
        epath = VMobject(stroke_color=NEG, stroke_width=3, stroke_opacity=0.6).set_points_as_corners(zig)
        et = ValueTracker(0)
        emover = always_redraw(lambda: charge(-1, 0.14).move_to(epath.point_from_proportion(et.get_value())))
        heat = label("collisions → heat", 30, RED_C, BOLD).move_to(UP * 2.8 + RIGHT * 3.6)
        ohm_u = label("resistance, in ohms (Ω)", 30, GOLD_, BOLD).move_to(DOWN * 2.45)
        with self.say("resistance") as t:
            self.remove(cdots, sw, glow_l)
            self.play(FadeOut(VGroup(wires, bat, lmp, c_lbls)), run_time=0.6)
            self.set_chapter(8, "Resistance")
            self.play(FadeIn(lattice), run_time=0.8)
            self.add(emover)
            self.play(et.animate.set_value(1), jig.animate.increment_value(rt(t.duration * 0.6) * 0.5), Create(epath),
                      run_time=rt(t.duration * 0.6), rate_func=linear)
            self.play(FadeIn(heat), FadeIn(ohm_u), jig.animate.increment_value(0.6), run_time=1.0, rate_func=linear)
            self.play(jig.animate.increment_value(rt(t.duration * 0.3) * 0.5), run_time=rt(t.duration * 0.3), rate_func=linear)
        lattice.clear_updaters(); emover.clear_updaters()

        Lw, Aw = ValueTracker(4.0), ValueTracker(0.5)

        def wire3d():
            L, rr = Lw.get_value(), Aw.get_value()
            c = UP * 0.9 + LEFT * 2.2
            body = Rectangle(width=L, height=2 * rr, fill_color="#B87333", fill_opacity=0.85, stroke_width=0).move_to(c)
            end_r = Ellipse(width=0.5 * rr, height=2 * rr, fill_color="#DC7633", fill_opacity=1, stroke_color="#F0B27A", stroke_width=2).move_to(c + RIGHT * L / 2)
            end_l = Ellipse(width=0.5 * rr, height=2 * rr, fill_color="#B87333", fill_opacity=1, stroke_width=0).move_to(c + LEFT * L / 2)
            Lb = DoubleArrow(c + LEFT * L / 2 + DOWN * (rr + 0.35), c + RIGHT * L / 2 + DOWN * (rr + 0.35), buff=0, color=GREY_B, tip_length=0.15, stroke_width=3)
            Ll = MathTex("L", font_size=36).next_to(Lb, DOWN, buff=0.06)
            Al = MathTex("A", font_size=36, color=GOLD_).next_to(end_r, RIGHT, buff=0.15)
            R = 1.0 * L / (rr ** 2) / 16
            Rv = MathTex(rf"R = {R:.2f}\ \Omega", font_size=44, color=GOLD_).move_to(RIGHT * 4.2 + DOWN * 1.3)
            return VGroup(end_l, body, end_r, Lb, Ll, Al, Rv)

        w3 = always_redraw(wire3d)
        rho = MathTex(r"R", "=", r"\rho", r"\frac{L}{A}", font_size=80).move_to(RIGHT * 4.2 + UP * 1.4)
        rho_cu = MathTex(r"\rho_{\text{Cu}} \approx 1.7\times10^{-8}\ \Omega\,\text{m}", font_size=34, color=GREY_A).next_to(rho, DOWN, buff=0.3)
        with self.say("rhol") as t:
            self.play(FadeOut(VGroup(lattice, emover, epath, heat, ohm_u)), run_time=0.6)
            self.play(FadeIn(w3), Write(rho), run_time=1.2)
            self.play(Lw.animate.set_value(7.0), run_time=rt(t.duration * 0.2))
            self.play(Aw.animate.set_value(0.9), run_time=rt(t.duration * 0.2))
            self.play(FadeIn(rho_cu), Lw.animate.set_value(5.0), Aw.animate.set_value(0.6), run_time=rt(t.duration * 0.3))
        w3.clear_updaters()

        # ---- 9. Ohm's law ------------------------------------------------------------------------------------
        ohm = MathTex("V", "=", "I", "R", font_size=110).move_to(LEFT * 3.6 + UP * 1.2)
        ohm[0].set_color(POS); ohm[2].set_color(NEG); ohm[3].set_color(GOLD_)
        tri = VGroup(Polygon([-1.4, -1.0, 0], [1.4, -1.0, 0], [0, 1.2, 0], stroke_color=WHITE, stroke_width=4),
                     Line([-0.95, -0.15, 0], [0.95, -0.15, 0], stroke_width=4), Line([0, -0.15, 0], [0, -1.0, 0], stroke_width=4),
                     MathTex("V", font_size=48, color=POS).move_to([0, 0.35, 0]), MathTex("I", font_size=48, color=NEG).move_to([-0.45, -0.58, 0]),
                     MathTex("R", font_size=48, color=GOLD_).move_to([0.45, -0.58, 0])).move_to(LEFT * 3.6 + DOWN * 1.35)
        axo = Axes(x_range=[0, 5, 1], y_range=[0, 10, 2], x_length=5, y_length=3.6, tips=False, axis_config={"color": GREY_B, "include_ticks": False}).move_to(RIGHT * 3.0 + UP * 0.3)
        axo_l = VGroup(label("current I", 22, NEG).next_to(axo, DOWN, buff=0.08), label("voltage V", 22, POS).rotate(PI / 2).next_to(axo, LEFT, buff=0.08))
        lines = VGroup(*[axo.plot(lambda x, k=k: k * x, x_range=[0, min(5, 10 / k)], color=c, stroke_width=5) for k, c in ((1, GREEN), (2, GOLD_), (4, RED_C))])
        lines_l = VGroup(*[label(s, 22, c, BOLD).next_to(axo.c2p(min(5, 10 / k), k * min(5, 10 / k)), UR, buff=0.05)
                           for s, k, c in (("R = 1 Ω", 1, GREEN), ("2 Ω", 2, GOLD_), ("4 Ω", 4, RED_C))])
        power = MathTex(r"P = V I = I^2 R", font_size=56, color=GOLD_).move_to(RIGHT * 3.0 + DOWN * 2.35)
        with self.say("ohm") as t:
            self.play(FadeOut(VGroup(w3, rho, rho_cu)), run_time=0.6)
            self.set_chapter(9, "Ohm's law")
            self.play(Write(ohm), run_time=1.4)
            self.play(Create(axo), FadeIn(axo_l), run_time=0.8)
            self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.4), FadeIn(lines_l), run_time=rt(t.duration * 0.3))
            self.play(FadeIn(tri), run_time=0.8)
            self.wait(rt(t.duration * 0.3 - 1.6, 0))
            self.play(Write(power), run_time=1.2)

        s_res = VGroup(resistor([-6.0, 1.2, 0], [-4.4, 1.2, 0]), resistor([-4.4, 1.2, 0], [-2.8, 1.2, 0]), resistor([-2.8, 1.2, 0], [-1.2, 1.2, 0]))
        s_lbl = VGroup(*[MathTex(f"R_{i}", font_size=34).move_to([x, 1.75, 0]) for i, x in ((1, -5.2), (2, -3.6), (3, -2.0))])
        s_f = MathTex(r"R_{\text{series}} = R_1 + R_2 + R_3", font_size=46).move_to(LEFT * 3.6 + DOWN * 0.3)
        s_t = label("series", 32, GOLD_, BOLD).move_to(LEFT * 3.6 + UP * 2.6)
        px = 3.6
        p_res = VGroup(*[resistor([px - 1.0, y, 0], [px + 1.0, y, 0]) for y in (1.9, 1.2, 0.5)])
        rails = VGroup(Line([px - 1.6, 1.9, 0], [px - 1.6, 0.5, 0]), Line([px + 1.6, 1.9, 0], [px + 1.6, 0.5, 0]),
                       *[Line([px - 1.6, y, 0], [px - 1.0, y, 0]) for y in (1.9, 1.2, 0.5)], *[Line([px + 1.0, y, 0], [px + 1.6, y, 0]) for y in (1.9, 1.2, 0.5)],
                       Line([px - 2.2, 1.2, 0], [px - 1.6, 1.2, 0]), Line([px + 1.6, 1.2, 0], [px + 2.2, 1.2, 0])).set_stroke(WIRE, 4)
        p_f = MathTex(r"\frac{1}{R_{\text{parallel}}} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}", font_size=42).move_to(RIGHT * 3.6 + DOWN * 0.6)
        p_t = label("parallel", 32, GOLD_, BOLD).move_to(RIGHT * 3.6 + UP * 2.6)
        ex = VGroup(label("three 30 Ω resistors:", 24, GREY_A), label("series → 90 Ω      parallel → 10 Ω", 26, WHITE, BOLD)).arrange(DOWN, buff=0.1).move_to(DOWN * 2.1)
        with self.say("series") as t:
            self.play(FadeOut(VGroup(ohm, tri, axo, axo_l, lines, lines_l, power)), run_time=0.6)
            self.play(FadeIn(s_t), Create(s_res), FadeIn(s_lbl), run_time=1.2)
            self.play(Write(s_f), run_time=1.0)
            self.wait(rt(t.duration * 0.35 - 2.2, 0))
            self.play(FadeIn(p_t), Create(rails), Create(p_res), run_time=1.2)
            self.play(Write(p_f), run_time=1.2)
            self.play(FadeIn(ex), run_time=0.8)

        # ---- 10. Capacitor --------------------------------------------------------------------------------
        gap = ValueTracker(1.2)
        ph_ = ValueTracker(2.4)
        qfill = ValueTracker(0)
        cc = LEFT * 2.0 + UP * 0.6

        def cap_drawing():
            g, hh = gap.get_value(), ph_.get_value()
            lp = Rectangle(width=0.18, height=hh, fill_color=WIRE, fill_opacity=1, stroke_width=0).move_to(cc + LEFT * g / 2)
            rp = Rectangle(width=0.18, height=hh, fill_color=WIRE, fill_opacity=1, stroke_width=0).move_to(cc + RIGHT * g / 2)
            diel = Rectangle(width=g - 0.18, height=hh, fill_color="#5DADE2", fill_opacity=0.12, stroke_width=0).move_to(cc)
            n = int(round(qfill.get_value() * 6))
            ys = np.linspace(-hh / 2 + 0.25, hh / 2 - 0.25, 6)
            negs = VGroup(*[charge(-1, 0.12).move_to(lp.get_left() + LEFT * 0.18 + UP * ys[k]) for k in range(n)])
            poss = VGroup(*[charge(1, 0.12).move_to(rp.get_right() + RIGHT * 0.18 + UP * ys[k]) for k in range(n)])
            field = VGroup(*[Arrow(rp.get_left() + UP * y, lp.get_right() + UP * y, buff=0.05, stroke_width=3, color=GOLD_,
                                   max_tip_length_to_length_ratio=0.25, stroke_opacity=qfill.get_value())
                             for y in np.linspace(-hh / 2 + 0.3, hh / 2 - 0.3, 4)]) if g > 0.5 else VGroup()
            leads = VGroup(Line(lp.get_left(), cc + LEFT * 3.0), Line(cc + LEFT * 3.0, cc + LEFT * 3.0 + DOWN * 2.2),
                           Line(rp.get_right(), cc + RIGHT * 3.0), Line(cc + RIGHT * 3.0, cc + RIGHT * 3.0 + DOWN * 2.2),
                           Line(cc + LEFT * 3.0 + DOWN * 2.2, cc + LEFT * 0.4 + DOWN * 2.2), Line(cc + RIGHT * 0.4 + DOWN * 2.2, cc + RIGHT * 3.0 + DOWN * 2.2)).set_stroke(WIRE, 4)
            bt = battery(cc + DOWN * 2.2, vertical=False)
            return VGroup(diel, lp, rp, field, negs, poss, leads, bt)

        capm = always_redraw(cap_drawing)
        ins_l = label("insulator", 22, "#5DADE2").move_to(cc + UP * 1.6)
        with self.say("capacitor") as t:
            self.play(FadeOut(VGroup(s_res, s_lbl, s_f, s_t, p_res, rails, p_f, p_t, ex)), run_time=0.6)
            self.set_chapter(10, "Capacitance")
            self.play(FadeIn(capm), FadeIn(ins_l), run_time=1.0)
            self.wait(rt(t.duration * 0.25 - 1.0, 0))
            self.play(qfill.animate.set_value(1), run_time=rt(t.duration * 0.4), rate_func=linear)
            stored = label("charge stored in the field", 28, GOLD_, BOLD).move_to(cc + UP * 2.1 + RIGHT * 0.5)
            self.play(FadeIn(stored), FadeOut(ins_l), run_time=0.8)

        qcv = MathTex("Q", "=", "C", "V", font_size=90).move_to(RIGHT * 3.8 + UP * 1.6)
        qcv[2].set_color(GOLD_)
        cad = MathTex(r"C = \varepsilon \frac{A}{d}", font_size=64).move_to(RIGHT * 3.8 + DOWN * 0.1)
        cval = always_redraw(lambda: MathTex(rf"C \propto {ph_.get_value() / gap.get_value():.1f}", font_size=40, color=GOLD_).move_to(RIGHT * 3.8 + DOWN * 1.5))
        farad = label("unit: farad (F)", 24, GREY_A).next_to(qcv, DOWN, buff=0.15)
        with self.say("capformula") as t:
            self.play(FadeOut(stored), Write(qcv), FadeIn(farad), run_time=1.2)
            self.wait(rt(t.duration * 0.3 - 1.2, 0))
            self.play(Write(cad), FadeIn(cval), run_time=1.0)
            self.play(ph_.animate.set_value(3.2), run_time=rt(t.duration * 0.2))
            self.play(gap.animate.set_value(0.6), run_time=rt(t.duration * 0.2))
        capm.clear_updaters(); cval.clear_updaters()

        axr = Axes(x_range=[0, 5, 1], y_range=[0, 1.1, 0.5], x_length=7, y_length=3.6, tips=False,
                   axis_config={"color": GREY_B, "include_ticks": False}).move_to(LEFT * 2.2 + UP * 0.3)
        vc = axr.plot(lambda x: 1 - np.exp(-x), x_range=[0, 5], color=GOLD_, stroke_width=6)
        v0 = DashedLine(axr.c2p(0, 1), axr.c2p(5, 1), color=GREY_C)
        tau_d = VGroup(DashedLine(axr.c2p(1, 0), axr.c2p(1, 0.632), color=WHITE), DashedLine(axr.c2p(0, 0.632), axr.c2p(1, 0.632), color=WHITE),
                       Dot(axr.c2p(1, 0.632), color=WHITE))
        tau_l = VGroup(MathTex(r"\tau", font_size=40).next_to(axr.c2p(1, 0), DOWN, buff=0.1), label("63%", 24).next_to(axr.c2p(0, 0.632), LEFT, buff=0.1),
                       label("V₀", 24, GREY_B).next_to(axr.c2p(0, 1), LEFT, buff=0.1))
        axr_l = VGroup(label("time", 22, GREY_B).next_to(axr, DOWN, buff=0.35), label("capacitor voltage", 22, GREY_B).rotate(PI / 2).next_to(axr, LEFT, buff=0.55))
        tau_f = MathTex(r"\tau = R\,C", font_size=80, color=GOLD_).move_to(RIGHT * 4.3 + UP * 1.2)
        vt_f = MathTex(r"V(t) = V_0\left(1 - e^{-t/RC}\right)", font_size=38).move_to(RIGHT * 4.3 + DOWN * 0.4)
        with self.say("rc") as t:
            self.play(FadeOut(VGroup(capm, qcv, cad, cval, farad)), run_time=0.6)
            self.play(Create(axr), FadeIn(axr_l), Create(v0), FadeIn(tau_l[2]), run_time=0.9)
            self.play(Create(vc), run_time=rt(t.duration * 0.3), rate_func=linear)
            self.play(Create(tau_d), FadeIn(tau_l[:2]), run_time=0.9)
            self.play(Write(tau_f), run_time=1.0)
            self.play(FadeIn(vt_f), run_time=0.8)

        # ---- 11. Measuring --------------------------------------------------------------------------------
        def simple_circuit(center, w=4.2, h=2.6, broken=False):
            c = np.array(center, float)
            tl, tr, br, bl = c + np.array([-w / 2, h / 2, 0]), c + np.array([w / 2, h / 2, 0]), c + np.array([w / 2, -h / 2, 0]), c + np.array([-w / 2, -h / 2, 0])
            r_a, r_b = c + np.array([w / 2, 0.75, 0]), c + np.array([w / 2, -0.75, 0])
            parts = VGroup(battery(c + np.array([-w / 2, 0, 0]), vertical=False),
                           resistor(r_a, r_b))
            wires_ = [Line(tl, tr), Line(tr, r_a), Line(r_b, br), Line(bl, c + np.array([-w / 2, -0.35, 0])), Line(c + np.array([-w / 2, 0.35, 0]), tl)]
            if broken:
                wires_ += [Line(br, c + np.array([0.6, -h / 2, 0])), Line(c + np.array([-0.6, -h / 2, 0]), bl)]
            else:
                wires_ += [Line(br, bl)]
            parts.add(VGroup(*wires_).set_stroke(WIRE, 4))
            parts.r_a, parts.r_b = r_a, r_b
            parts.gap = (c + np.array([-0.6, -h / 2, 0]), c + np.array([0.6, -h / 2, 0]))
            return parts

        circ_v = simple_circuit(LEFT * 2.8 + UP * 0.4)
        mm_v = multimeter(RIGHT * 3.6 + UP * 0.2, "9.00", "V", "V", scale=1.05)
        pv = VGroup(probe_wire(mm_v.jacks[0].get_center(), circ_v.r_a + RIGHT * 0.05, RED_C),
                    probe_wire(mm_v.jacks[1].get_center(), circ_v.r_b + RIGHT * 0.05, GREY_C))
        par_l = VGroup(label("voltmeter: in parallel", 30, GOLD_, BOLD), label("very high internal resistance", 24, GREY_A)).arrange(DOWN, buff=0.08).move_to(LEFT * 2.8 + UP * 2.6)
        with self.say("measure") as t:
            self.play(FadeOut(VGroup(axr, vc, v0, tau_d, tau_l, axr_l, tau_f, vt_f)), run_time=0.6)
            self.set_chapter(11, "Measuring with a multimeter")
            self.play(FadeIn(circ_v), FadeIn(mm_v, shift=LEFT), run_time=1.0)
            self.wait(rt(t.duration * 0.3 - 1.6, 0))
            self.play(Create(pv[0]), Create(pv[1]), run_time=1.0)
            self.play(FadeIn(par_l), Indicate(mm_v[2], color=GREEN), run_time=0.9)

        circ_a = simple_circuit(LEFT * 2.8 + UP * 0.4, broken=True)
        mm_a = multimeter(RIGHT * 3.6 + UP * 0.2, "20.0", "mA", "A", scale=1.05)
        g1, g2 = circ_a.gap
        pa = VGroup(probe_wire(mm_a.jacks[0].get_center(), g2, RED_C), probe_wire(mm_a.jacks[1].get_center(), g1, GREY_C))
        ser_l = VGroup(label("ammeter: in series", 30, GOLD_, BOLD), label("very low internal resistance", 24, GREY_A)).arrange(DOWN, buff=0.08).move_to(LEFT * 2.8 + UP * 2.6)
        cut = Cross(Square(0.5).move_to((g1 + g2) / 2), stroke_color=RED_C, stroke_width=6)
        with self.say("ammeter") as t:
            self.play(FadeOut(pv), FadeOut(par_l), run_time=0.5)
            self.play(Transform(circ_v, circ_a), FadeIn(cut), run_time=1.0)
            self.play(FadeOut(cut), Transform(mm_v, mm_a), run_time=0.6)
            self.play(Create(pa[0]), Create(pa[1]), run_time=1.0)
            self.play(FadeIn(ser_l), Indicate(mm_v[2], color=GREEN), run_time=0.9)

        lone_r = VGroup(resistor([-4.4, 0.4, 0], [-1.6, 0.4, 0]), label("470 Ω", 26, GREY_A).move_to([-3.0, 1.0, 0]))
        mm_o = multimeter(RIGHT * 3.6 + UP * 0.2, "470", "Ω", "Ω", scale=1.05)
        po = VGroup(probe_wire(mm_o.jacks[0].get_center(), [-1.6, 0.4, 0], RED_C), probe_wire(mm_o.jacks[1].get_center(), [-4.4, 0.4, 0], GREY_C))
        om_l = VGroup(label("ohmmeter: component unpowered", 30, GOLD_, BOLD), MathTex(r"R = \frac{V_{\text{measured}}}{I_{\text{known}}}", font_size=40)).arrange(DOWN, buff=0.15).move_to(LEFT * 2.6 + UP * 2.05)
        mm_c = multimeter(RIGHT * 3.6 + UP * 0.2, "10.0", "µF", "F", scale=1.05)
        cap_lone = VGroup(capacitor_sym([-3.0, 0.4, 0]), Line([-4.4, 0.4, 0], [-3.14, 0.4, 0]), Line([-2.86, 0.4, 0], [-1.6, 0.4, 0])).set_stroke(WIRE, 5)
        cap_l = label("capacitance: charge with known current, time the voltage rise", 24, GREY_A).move_to(DOWN * 2.3)
        with self.say("ohmmeter") as t:
            self.play(FadeOut(VGroup(pa, ser_l, circ_v)), run_time=0.6)
            self.play(FadeIn(lone_r), Transform(mm_v, mm_o), run_time=0.8)
            self.play(Create(po[0]), Create(po[1]), run_time=1.0)
            self.play(FadeIn(om_l), run_time=0.8)
            self.wait(rt(t.duration * 0.5 - 3.2, 0))
            self.play(FadeOut(lone_r), FadeIn(cap_lone), Transform(mm_v, mm_c), run_time=0.8)
            self.play(FadeIn(cap_l), run_time=0.8)

        # ---- Summary ------------------------------------------------------------------------------------------
        sheet = [
            (r"F = k\frac{q_1 q_2}{r^2}", "Coulomb's law"),
            (r"V = \frac{W}{q}", "voltage:\nenergy per charge"),
            (r"I = \frac{Q}{t}", "current:\ncharge per second"),
            (r"V = I R", "Ohm's law"),
            (r"R = \rho\frac{L}{A}", "resistance from\nmaterial & shape"),
            (r"P = V I", "power"),
            (r"Q = C V", "capacitor charge"),
            (r"C = \varepsilon\frac{A}{d}", "parallel-plate\ncapacitance"),
            (r"\tau = R C", "charging\ntime constant"),
            (r"R_s = R_1 + R_2", "series resistors"),
        ]
        cells = VGroup()
        for f, d in sheet:
            desc = Text(d, font_size=22, color=GREY_A, line_spacing=0.9)
            if desc.width > 2.4:
                desc.scale_to_fit_width(2.4)
            cells.add(VGroup(MathTex(f, font_size=44, color=GOLD_), desc).arrange(DOWN, buff=0.15))
        grid = VGroup(*cells).arrange_in_grid(rows=2, cols=5, buff=(0.35, 0.8)).move_to(UP * 0.5)
        if grid.width > 13.4:
            grid.scale_to_fit_width(13.4)
        brand = Text("The Science Lantern", font_size=36, weight=BOLD, color=GOLD_).move_to(DOWN * 2.3)
        with self.say("summary") as t:
            self.play(FadeOut(VGroup(mm_v, po, om_l, cap_lone, cap_l, self.chap)), run_time=0.6)
            per = rt((t.duration * 0.85 - 1.0) / len(grid), 0.3)
            for cell in grid:
                self.play(FadeIn(cell, shift=UP * 0.15), run_time=per)
            self.play(FadeIn(brand), run_time=0.6)
        self.wait(1.5)

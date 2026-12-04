"""Metallurgy Lecture 06, Workshop 6A: Schmid's law and the resolved shear stress, step by step (16:9, narrated).

    cd manim/lectures
    manim L06a_schmid.py L06aSchmid

Numbers (checked with Python):
  Ex1  BCC, F // [010], slip (110)[-111]: cos phi = 1/sqrt2 = 0.707, cos lambda = 1/sqrt3 = 0.577, m = 0.408;
       sigma = 52 MPa -> tau_R = 21.2 MPa; tau_crss = 30 MPa -> sigma_y = 73.5 MPa    (Callister Ex. 7.1)
  Ex2  FCC, F // [001], slip (111)[0-11]: cos phi = 0.577, cos lambda = 0.707, m = 0.408; slip at sigma = 2.0 MPa
       -> tau_crss = 0.82 MPa
  Ex3  phi = 60, lambda = 35 deg, tau_crss = 6.2 MPa -> sigma_y = 6.2/(0.5 x 0.819) = 15.1 MPa; best case 12.4 MPa
  Try  FCC, F // [122], slip (111)[-101], sigma = 5 MPa: cos phi = 5/(3 sqrt3) = 0.962, cos lambda = 1/(3 sqrt2) = 0.236,
       m = 0.227 -> tau_R = 1.13 MPa
"""
from met_workshop import *

N = {
    "intro": "In lecture six, we met Schmid's law: what actually moves a dislocation is the shear stress on its slip "
             "plane, in its slip direction. Exam questions give you a crystal, a force direction and a slip system, and "
             "ask for that stress. In this workshop we'll do it step by step, with Miller indices and a little vector "
             "algebra.",
    "map": "This is workshop six A, the first of two workshops for lecture six.",
    "tools": "The toolbox. Schmid's law: the resolved shear stress, tau R, equals sigma times cos phi times cos lambda. "
             "The product cos phi cos lambda is the Schmid factor, m. It can never be more than one half. Slip starts "
             "when tau R reaches the critical resolved shear stress, so the yield strength is tau critical divided by m.",
    "angles": "To get the angles from Miller indices, use the dot product. In a cubic crystal, the normal to the plane h "
              "k l is simply the direction h k l. The cosine of the angle between two directions is the dot product of "
              "their indices, divided by the product of their lengths.",
    "method": "The method. Step one: check that the slip direction lies in the slip plane: their dot product must be "
              "zero. Step two: cos phi, between the force axis and the plane normal. Step three: cos lambda, between the "
              "force axis and the slip direction. Step four: multiply by sigma to get tau R, or divide tau critical by "
              "the Schmid factor to get the yield strength.",
    "e1a": "Example one, the classic. A BCC iron crystal is pulled along the zero one zero direction with a stress of "
           "fifty-two megapascals. Find the resolved shear stress on the slip system: plane one one zero, direction "
           "minus one one one. Then, if tau critical is thirty megapascals, find the yield strength.",
    "e1b": "Step one, the check: minus one times one, plus one times one, plus one times zero: zero. The direction is in "
           "the plane. Step two: the force zero one zero against the normal one one zero. The dot product is one; the "
           "lengths are one and root two. So cos phi is one over root two: zero point seven zero seven. Phi is forty-five "
           "degrees.",
    "e1c": "Step three: zero one zero against minus one one one. Dot product: one. Lengths: one and root three. So cos "
           "lambda is one over root three: zero point five seven seven. Lambda is fifty-four point seven degrees.",
    "e1d": "Step four: the Schmid factor is zero point seven zero seven times zero point five seven seven: zero point four "
           "zero eight. Tau R is fifty-two times zero point four zero eight: twenty-one point two megapascals. And the "
           "yield strength is thirty over zero point four zero eight: seventy-three and a half megapascals.",
    "e2a": "Example two goes backwards. An FCC copper crystal is pulled along zero zero one. Slip begins on the system one "
           "one one, zero minus one one, when the applied stress reaches two megapascals. What is the critical resolved "
           "shear stress?",
    "e2b": "Check: zero, minus one, plus one: zero, good. Cos phi: zero zero one against one one one: one over root "
           "three, zero point five seven seven. Cos lambda: zero zero one against zero minus one one: one over root two, "
           "zero point seven zero seven.",
    "e2c": "So m is again zero point four zero eight, and tau critical is two megapascals times zero point four zero "
           "eight: about zero point eight two megapascals. That's typical of pure copper: tiny, because dislocations "
           "glide so easily.",
    "e3a": "Example three gives the angles directly. In a single crystal, the slip plane normal makes sixty degrees with "
           "the force, and the slip direction makes thirty-five degrees. Tau critical is six point two megapascals. At "
           "what stress does it yield? And what is the lowest possible yield stress for any orientation?",
    "e3b": "The Schmid factor is cos sixty times cos thirty-five: zero point five times zero point eight one nine, zero "
           "point four one. So sigma y is six point two over zero point four one: fifteen point one megapascals. The "
           "lowest possible yield stress uses the best Schmid factor, one half: six point two over zero point five, "
           "twelve point four megapascals.",
    "traps": "Exam traps. One: both angles are measured from the force axis, phi to the plane normal, not to the plane "
             "itself. Two: check that the slip direction really lies in the slip plane. Three: Schmid's law uses the "
             "stress, not the force: divide by the area first. Four: if your Schmid factor comes out above one half, "
             "you made a mistake.",
    "try_q": "Your turn. An FCC crystal is pulled along the one two two direction with five megapascals. Find the resolved "
             "shear stress on the slip system one one one, minus one zero one. Pause the video.",
    "try_a": "The check: minus one plus zero plus one, zero. Good. The force has length three. Cos phi is one plus two "
             "plus two, five, over three root three: zero point nine six two. Cos lambda is minus one plus zero plus two, "
             "one, over three root two: zero point two three six. The Schmid factor is zero point two two seven, and tau "
             "R is five times that: one point one three megapascals.",
    "summary": "Let's summarise. Check the slip system with a dot product of zero. Find cos phi and cos lambda with dot "
               "products over lengths. Multiply them for the Schmid factor, at most one half. Then tau R equals sigma "
               "times m, and the yield strength equals tau critical over m.",
    "next": "In workshop six B, we'll calculate grain-size strengthening with Hall-Petch, and cold work, step by step. "
            "This is The Science Lantern.",
}
CAPS = {
    "tools": "τR = σ cos φ cos λ = σ m.   m = Schmid factor ≤ 0.5.   σy = τcrss / m.",
    "angles": "Cubic: normal to (hkl) = [hkl].  cos θ = (u1u2 + v1v2 + w1w2) / (|a| |b|).",
    "e1b": "[-111]·(110) = −1 + 1 + 0 = 0 ✓.  cos φ = [010]·[110] / (1 × √2) = 0.707 → φ = 45°.",
    "e1c": "cos λ = [010]·[-111] / (1 × √3) = 0.577 → λ = 54.7°.",
    "e1d": "m = 0.408.  τR = 52 × 0.408 = 21.2 MPa.  σy = 30 / 0.408 = 73.5 MPa.",
    "e2b": "cos φ = 1/√3 = 0.577.  cos λ = 1/√2 = 0.707.",
    "e2c": "τcrss = 2.0 × 0.408 ≈ 0.82 MPa.",
    "e3b": "m = cos 60° cos 35° = 0.5 × 0.819 = 0.41.  σy = 6.2 / 0.41 = 15.1 MPa.  Minimum: 6.2 / 0.5 = 12.4 MPa.",
    "try_q": "FCC, F along [122], σ = 5 MPa.  Find τR on (111)[-101].",
    "try_a": "cos φ = 5/(3√3) = 0.962,  cos λ = 1/(3√2) = 0.236,  m = 0.227,  τR = 1.13 MPa.",
}

X0, W = -6.2, 12.4


class L06aSchmid(Workshop):
    NUM, LETTER = 6, "A"
    TITLE, SUBTITLE = "Schmid's Law & Resolved Shear Stress", "workshop: step by step, with worked examples"
    N, CAPS = N, CAPS
    SOURCES = ["W.D. Callister & D.G. Rethwisch, Materials Science and Engineering: An Introduction, 10th ed., Wiley (2018), ch. 7",
               "E. Schmid & W. Boas, Plasticity of Crystals, Hughes (1950)",
               "D. Hull & D.J. Bacon, Introduction to Dislocations, 5th ed., Butterworth-Heinemann (2011)"]

    def clear(self):
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not self.chap])), run_time=0.5)

    def run_lines(self, t, lines, fracs, run=0.9):
        for m, fr in zip(lines, fracs):
            self.at(t, fr)
            self.play(Write(m), run_time=run)

    def head(self, lbl, txt, given):
        h = self.ex_head(lbl, txt, x0=X0, y=2.55, w=W)
        g = T(given, 26, GOLD, BOLD)
        fitw(g, W)
        g.move_to([X0 + 0.3 + g.width / 2, 1.95, 0])
        return VGroup(h, g)

    def angle_fig(self, c, phi_deg, lam_deg, scale=1.0):
        """Force axis (vertical) with plane normal at phi and slip direction at lambda (schematic)."""
        L = 1.5 * scale
        ax_ = Arrow(c + DOWN * 0.2 * scale, c + UP * (L + 0.4 * scale), buff=0, color=WHITE, stroke_width=6)
        fl = MathTex(r"\sigma", font_size=40).next_to(ax_, UP, buff=0.1)
        p, l_ = np.radians(phi_deg), np.radians(lam_deg)
        n = Arrow(c, c + L * np.array([-np.sin(p), np.cos(p), 0]), buff=0, color="#5DADE2", stroke_width=6)
        d = Arrow(c, c + L * np.array([np.sin(l_), np.cos(l_), 0]), buff=0, color=GREEN_M, stroke_width=6)
        ap = Arc(radius=0.55 * scale, start_angle=PI / 2, angle=p, arc_center=c, color="#5DADE2", stroke_width=4)
        al = Arc(radius=0.75 * scale, start_angle=PI / 2 - l_, angle=l_, arc_center=c, color=GREEN_M, stroke_width=4)
        pl = MathTex(r"\phi", font_size=38, color="#5DADE2").move_to(c + 0.8 * scale * np.array([-np.sin(p / 2), np.cos(p / 2), 0]))
        ll = MathTex(r"\lambda", font_size=38, color=GREEN_M).move_to(c + 1.0 * scale * np.array([np.sin(l_ / 2), np.cos(l_ / 2), 0]))
        nl = T("normal", 20, "#5DADE2", BOLD).next_to(n.get_end(), UP, buff=0.08)
        dl = T("slip dir.", 20, GREEN_M, BOLD).next_to(d.get_end(), UP, buff=0.08)
        return VGroup(ax_, fl, n, d, ap, al, pl, ll, nl, dl)

    def construct(self):
        self.setup_lecture()
        tc = self.title_card()
        with self.say("intro") as t:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tc], lag_ratio=0.25), run_time=1.8)
        wm = self.workshop_map()
        with self.say("map") as t:
            self.play(FadeOut(tc), run_time=0.5)
            self.play(FadeIn(wm[0]), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in wm[1]], lag_ratio=0.15), run_time=rt(t.duration * 0.6))
            self.play(Indicate(wm[1][0], color=GOLD, scale_factor=1.04), run_time=1.0)

        fig = self.angle_fig(LEFT * 4.2 + DOWN * 0.9, 45, 55, 1.3)
        tb = VGroup(MathTex(r"\tau_R = \sigma\,\cos\phi\,\cos\lambda = \sigma\, m", font_size=50),
                    MathTex(r"m = \cos\phi\,\cos\lambda \ \le\ 0.5", font_size=46),
                    MathTex(r"\text{slip when } \tau_R = \tau_{crss} \ \Rightarrow\ \sigma_y = \frac{\tau_{crss}}{m}", font_size=46, color=GOLD)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 2.5 + DOWN * 0.1)
        with self.say("tools") as t:
            self.play(FadeOut(wm), run_time=0.5)
            self.set_chapter(1, "The toolbox")
            self.play(FadeIn(fig), run_time=0.8)
            for k, f in enumerate((0.05, 0.4, 0.62)):
                self.at(t, f)
                self.play(Write(tb[k]), run_time=1.1)

        an = VGroup(MathTex(r"\text{cubic: normal to } (hkl) = [hkl]", font_size=48),
                    MathTex(r"\cos\theta = \frac{u_1u_2 + v_1v_2 + w_1w_2}{\sqrt{u_1^2+v_1^2+w_1^2}\ \sqrt{u_2^2+v_2^2+w_2^2}}", font_size=48, color=GOLD),
                    MathTex(r"\text{e.g. } [100]\cdot[110]: \ \cos\theta = \frac{1}{1 \times \sqrt{2}} = 0.707 \ \Rightarrow\ \theta = 45^\circ", font_size=42)
                    ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.1)
        with self.say("angles") as t:
            self.clear()
            self.set_chapter(2, "Angles from Miller indices")
            self.play(Write(an[0]), run_time=1.0)
            self.at(t, 0.4)
            self.play(Write(an[1]), run_time=1.4)
            self.at(t, 0.75)
            self.play(FadeIn(an[2], shift=UP * 0.2), run_time=0.8)

        mc = self.method_card(["check: slip direction · plane normal = 0",
                               "cos φ: force axis vs plane normal",
                               "cos λ: force axis vs slip direction",
                               "τR = σ m    or    σy = τcrss / m"]).move_to(ORIGIN)
        with self.say("method") as t:
            self.clear()
            self.set_chapter(3, "The method")
            self.play(FadeIn(mc[0]), FadeIn(mc[1][0]), run_time=0.6)
            for k, f in enumerate((0.05, 0.3, 0.5, 0.7)):
                self.at(t, f)
                self.play(FadeIn(mc[1][1][k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- example 1 ------------------------------------------------------------------------------------------------------
        h1 = self.head("EXAMPLE 1", "BCC Fe: resolved shear stress and yield", "given:  F along [010],  σ = 52 MPa,  slip system (110)[-111],  τcrss = 30 MPa")
        f1 = self.angle_fig(LEFT * 5.0 + DOWN * 1.0, 45, 54.7, 0.9)
        l1 = self.math_lines([r"\text{1. } [\bar{1}11]\cdot(110) = -1 + 1 + 0 = 0 \ \checkmark",
                              r"\text{2. } \cos\phi = \frac{[010]\cdot[110]}{1 \times \sqrt{2}} = \frac{1}{\sqrt{2}} = 0.707 \quad (\phi = 45^\circ)",
                              r"\text{3. } \cos\lambda = \frac{[010]\cdot[\bar{1}11]}{1 \times \sqrt{3}} = \frac{1}{\sqrt{3}} = 0.577 \quad (\lambda = 54.7^\circ)",
                              r"\text{4. } m = 0.707 \times 0.577 = 0.408",
                              r"\tau_R = 52 \times 0.408 = 21.2\ \text{MPa}, \qquad \sigma_y = \frac{30}{0.408} = 73.5\ \text{MPa}"],
                             x0=-3.0, top=1.5, size=38, w=9.4, buff=0.3)
        l1[4].set_color(GOLD)
        with self.say("e1a") as t:
            self.clear()
            self.set_chapter(4, "Worked examples")
            self.play(FadeIn(h1), run_time=0.7)
            self.at(t, 0.4)
            self.play(FadeIn(f1), run_time=0.8)
        with self.say("e1b") as t:
            self.run_lines(t, l1[:2], [0.02, 0.4], run=1.2)
        with self.say("e1c") as t:
            self.run_lines(t, l1[2:3], [0.05], run=1.2)
        with self.say("e1d") as t:
            self.run_lines(t, l1[3:], [0.02, 0.35], run=1.2)
            self.play(Circumscribe(l1[4], color=GOLD), run_time=0.8)

        # ---- example 2 ------------------------------------------------------------------------------------------------------
        h2 = self.head("EXAMPLE 2", "FCC Cu, backwards: find τcrss", "given:  F along [001],  slip system (111)[0-11],  slip starts at σ = 2.0 MPa")
        l2 = self.math_lines([r"\text{1. } [0\bar{1}1]\cdot(111) = 0 - 1 + 1 = 0 \ \checkmark",
                              r"\text{2. } \cos\phi = \frac{[001]\cdot[111]}{1 \times \sqrt{3}} = 0.577",
                              r"\text{3. } \cos\lambda = \frac{[001]\cdot[0\bar{1}1]}{1 \times \sqrt{2}} = 0.707",
                              r"\text{4. } \tau_{crss} = \sigma\, m = 2.0 \times 0.408 \approx 0.82\ \text{MPa}"],
                             x0=X0 + 0.3, top=1.45, size=42, w=12.0, buff=0.34)
        l2[3].set_color(GOLD)
        with self.say("e2a") as t:
            self.clear()
            self.play(FadeIn(h2), run_time=0.7)
        with self.say("e2b") as t:
            self.run_lines(t, l2[:3], [0.02, 0.3, 0.65], run=1.1)
        with self.say("e2c") as t:
            self.run_lines(t, l2[3:], [0.02], run=1.2)
            self.play(Circumscribe(l2[3], color=GOLD), run_time=0.8)

        # ---- example 3 ------------------------------------------------------------------------------------------------------
        h3 = self.head("EXAMPLE 3", "Angles given: yield stress, and the best case", "given:  φ = 60°,  λ = 35°,  τcrss = 6.2 MPa")
        f3 = self.angle_fig(LEFT * 5.0 + DOWN * 1.0, 60, 35, 0.9)
        l3 = self.math_lines([r"m = \cos 60^\circ \cos 35^\circ = 0.5 \times 0.819 = 0.41",
                              r"\sigma_y = \frac{\tau_{crss}}{m} = \frac{6.2}{0.41} = 15.1\ \text{MPa}",
                              r"\text{best case } m = 0.5: \ \sigma_{y,\min} = \frac{6.2}{0.5} = 12.4\ \text{MPa}"],
                             x0=-3.0, top=1.4, size=42, w=9.4, buff=0.4)
        l3[1].set_color(GOLD)
        l3[2].set_color(GOLD)
        with self.say("e3a") as t:
            self.clear()
            self.play(FadeIn(h3), run_time=0.7)
            self.at(t, 0.3)
            self.play(FadeIn(f3), run_time=0.8)
        with self.say("e3b") as t:
            self.run_lines(t, l3, [0.02, 0.35, 0.62], run=1.1)

        # ---- traps ------------------------------------------------------------------------------------------------------------
        tp = VGroup(chip("EXAM TRAPS", "#EC7063", 26, WHITE),
                    T("1.  φ is to the plane NORMAL, not the plane", 32, WHITE, BOLD),
                    T("2.  check: slip direction · plane normal = 0", 32, WHITE, BOLD),
                    T("3.  use stress σ = F / A, not the force", 32, WHITE, BOLD),
                    T("4.  m > 0.5?  You made a mistake", 32, WHITE, BOLD)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
        for m in tp[2:]:
            m.align_to(tp[1], LEFT)
        with self.say("traps") as t:
            self.clear()
            self.set_chapter(5, "Exam traps")
            self.play(FadeIn(tp[0]), run_time=0.5)
            for k, f in enumerate((0.02, 0.3, 0.52, 0.75)):
                self.at(t, f)
                self.play(FadeIn(tp[1 + k], shift=RIGHT * 0.2), run_time=0.6)

        # ---- your turn -------------------------------------------------------------------------------------------------------
        yt = self.your_turn("FCC crystal pulled along [122] with σ = 5 MPa.\nFind the resolved shear stress on the slip system (111)[-101].").move_to(UP * 1.6)
        pb = self.pause_badge().move_to(DOWN * 0.6)
        with self.say("try_q") as t:
            self.clear()
            self.set_chapter(6, "Your turn")
            self.play(FadeIn(yt, shift=DOWN * 0.2), run_time=0.8)
            self.at(t, 0.7)
            self.play(FadeIn(pb), run_time=0.5)
        self.wait(5.0)
        la = self.math_lines([r"[\bar{1}01]\cdot(111) = -1 + 0 + 1 = 0 \ \checkmark, \qquad |[122]| = 3",
                              r"\cos\phi = \frac{1+2+2}{3\sqrt{3}} = 0.962, \qquad \cos\lambda = \frac{-1+0+2}{3\sqrt{2}} = 0.236",
                              r"m = 0.227, \qquad \tau_R = 5 \times 0.227 = 1.13\ \text{MPa}"], x0=-5.8, top=1.2, size=42, w=11.6, buff=0.45)
        la[2].set_color(GOLD)
        with self.say("try_a") as t:
            self.play(FadeOut(pb), yt.animate.scale(0.8).move_to(UP * 2.35), run_time=0.5)
            self.run_lines(t, la, [0.02, 0.3, 0.78], run=1.2)

        # ---- summary ----------------------------------------------------------------------------------------------------------
        sm = VGroup(T("check  →  cos φ  →  cos λ  →  m", 34, GOLD, HEAVY),
                    MathTex(r"\cos\theta = \frac{\vec a \cdot \vec b}{|\vec a|\,|\vec b|}", font_size=52),
                    MathTex(r"\tau_R = \sigma\, m, \qquad \sigma_y = \frac{\tau_{crss}}{m}, \qquad m \le 0.5", font_size=50)).arrange(DOWN, buff=0.6).move_to(UP * 0.1)
        with self.say("summary") as t:
            self.clear()
            self.set_chapter(7, "Summary")
            self.play(FadeIn(sm[0]), run_time=0.6)
            self.play(Write(sm[1]), run_time=1.2)
            self.at(t, 0.55)
            self.play(Write(sm[2]), run_time=1.2)

        nxt = VGroup(T("NEXT", 26, GREY_B, BOLD), chip("WORKSHOP 6B", "#5DADE2", 28), T("Hall-Petch & cold work", 56, WHITE, HEAVY),
                     T("grain size, %CW, and designing a drawing step", 32, GOLD, BOLD)).arrange(DOWN, buff=0.4)
        with self.say("next") as t:
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.5)
            self.chap = None
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in nxt], lag_ratio=0.25), run_time=rt(t.duration * 0.5))

        self.outro()

"""Maths 80/80 long: Manim clips (1920x1080, 30 fps). Content sits in the left ~2/3; the right third is kept for HTML cards.
manim -q h --fps 30 -r 1920,1080 manim_scenes.py CD AOD INT AREA LPP"""
from manim import *
BG = "#081430"; Y = "#ffd23f"; G = "#3ee07a"; B = "#5cc8ff"; R = "#ff5a6e"; C = "#3ff0ff"; MUT = "#8fa3cf"
config.background_color = BG
SH = LEFT * 2.3


class CD(Scene):  # Continuity & Differentiability: substitution trick
    def construct(self):
        e1 = MathTex(r"\sqrt{1-x^2}", "+", r"\sqrt{1-y^2}", "=", r"a(x-y)", color=WHITE).scale(1.15).move_to(SH + UP * 2.9)
        self.play(Write(e1), run_time=1.6)
        sub = MathTex(r"x=\sin A", r",\quad", r"y=\sin B", color=Y).scale(1.15).next_to(e1, DOWN, buff=.55)
        self.play(FadeIn(sub, shift=DOWN * .3), run_time=.8)
        e2 = MathTex(r"\cos A", "+", r"\cos B", "=", r"a(\sin A-\sin B)", color=WHITE).scale(1.2).next_to(sub, DOWN, buff=.55)
        self.play(TransformMatchingTex(e1.copy(), e2), run_time=1.4)
        e3 = MathTex(r"2\cos\tfrac{A+B}{2}\cos\tfrac{A-B}{2}", "=", r"2a\cos\tfrac{A+B}{2}\sin\tfrac{A-B}{2}", color=WHITE).scale(.95).next_to(e2, DOWN, buff=.45)
        self.play(Write(e3), run_time=1.6)
        e4 = MathTex(r"A-B", "=", r"2\cot^{-1}a", r"\;\Rightarrow\;", r"\frac{dy}{dx}=\sqrt{\frac{1-y^2}{1-x^2}}", color=G).scale(1.0).next_to(e3, DOWN, buff=.45)
        self.play(Write(e4), run_time=1.6)
        box = SurroundingRectangle(e4[4], color=Y, buff=.15, stroke_width=5)
        self.play(Create(box), Flash(box, color=Y), run_time=.8)
        self.wait(3)


class AOD(Scene):  # Application of Derivatives: f'=0, f''<0 max
    def construct(self):
        ax = Axes(x_range=[-.5, 5.5, 1], y_range=[-1, 6, 1], x_length=8.4, y_length=5.6, tips=False,
                  axis_config={"color": MUT, "stroke_width": 3}).move_to(SH + DOWN * .2)
        f = lambda x: .25 * (x - 1) * (x - 3.4) * (x - 5.2) + 2.6
        df = lambda x: .25 * ((x - 3.4) * (x - 5.2) + (x - 1) * (x - 5.2) + (x - 1) * (x - 3.4))
        g = ax.plot(f, x_range=[0, 5.4], color=C, stroke_width=7)
        self.play(Create(ax), run_time=.7); self.play(Create(g), run_time=1.4)
        t = ValueTracker(.3)
        def tan():
            x = t.get_value(); m = df(x); p = ax.c2p(x, f(x))
            d = np.array([1, m * (5.6 / 7) / (8.4 / 6), 0]); d = d / np.linalg.norm(d)
            col = Y if abs(m) < .12 else WHITE
            return VGroup(Line(p - d * 1.3, p + d * 1.3, color=col, stroke_width=5), Dot(p, color=col, radius=.09))
        tg = always_redraw(tan); self.add(tg)
        # stationary points of f
        import numpy as _np
        roots = sorted(_np.roots([.75, -2 * .25 * (1 + 3.4 + 5.2), .25 * (1 * 3.4 + 1 * 5.2 + 3.4 * 5.2)]).real)
        x1, x2 = roots
        self.play(t.animate.set_value(x1), run_time=1.6, rate_func=smooth)
        l1 = MathTex(r"f'(x)=0", color=Y).scale(.9).next_to(ax.c2p(x1, f(x1)), UP, buff=.35)
        self.play(Write(l1), run_time=.6)
        l2 = MathTex(r"f''(x)<0\Rightarrow", r"\text{MAX}", color=G).scale(.85).next_to(l1, UP, buff=.2)
        self.play(Write(l2), Flash(ax.c2p(x1, f(x1)), color=G), run_time=.8)
        self.play(t.animate.set_value(x2), run_time=1.6, rate_func=smooth)
        l3 = MathTex(r"f''(x)>0\Rightarrow", r"\text{MIN}", color=R).scale(.85).next_to(ax.c2p(x2, f(x2)), DOWN, buff=.35)
        self.play(Write(l3), Flash(ax.c2p(x2, f(x2)), color=R), run_time=.8)
        steps = VGroup(*[Text(s, font="Poppins", weight=BOLD, color=c).scale(.72) for s, c in
                         [("1  function likho", WHITE), ("2  f′(x) = 0", Y), ("3  f″(x) se confirm", G)]]).arrange(DOWN, aligned_edge=LEFT, buff=.25)
        steps.to_corner(UR, buff=.8)
        for s in steps: self.play(FadeIn(s, shift=RIGHT * .3), run_time=.45)
        self.wait(3)


class INT(Scene):  # Integrals: x^2 = t partial fractions + odd function = 0
    def construct(self):
        e1 = MathTex(r"\int", r"\frac{x^2}{(x^2+a^2)(x^2+b^2)}", r"dx", color=WHITE).scale(1.2).move_to(SH + UP * 2.4)
        self.play(Write(e1), run_time=1.4)
        tt = MathTex(r"x^2 = t", color=Y).scale(1.1).next_to(e1, DOWN, buff=.55)
        self.play(FadeIn(tt, scale=1.3), run_time=.6)
        e2 = MathTex(r"\frac{t}{(t+a^2)(t+b^2)}", "=", r"\frac{A}{t+a^2}", "+", r"\frac{B}{t+b^2}", color=WHITE).scale(1.0).next_to(tt, DOWN, buff=.55)
        self.play(Write(e2[0]), run_time=.9)
        self.play(Write(e2[1:]), run_time=1.1)
        for k in (2, 4):
            self.play(Indicate(e2[k], color=G), run_time=.5)
        e3 = MathTex(r"\Rightarrow\; \tan^{-1}", r"\text{ wale do simple integrals}", color=G).scale(.85).next_to(e2, DOWN, buff=.5)
        self.play(FadeIn(e3, shift=UP * .2), run_time=.7)
        self.wait(1.2)
        self.play(FadeOut(VGroup(e1, tt, e2, e3)), run_time=.6)
        ax = Axes(x_range=[-2.2, 2.2, 1], y_range=[-2.5, 2.5, 1], x_length=7, y_length=4.6, tips=False,
                  axis_config={"color": MUT, "stroke_width": 3}).move_to(SH + DOWN * .5)
        f = ax.plot(lambda x: x ** 3 / 3, x_range=[-1.9, 1.9], color=C, stroke_width=6)
        lab = MathTex(r"\int_{-a}^{a} f_{\text{odd}}(x)\,dx", "=", "0", color=WHITE).scale(1.05).move_to(SH + UP * 2.6)
        self.play(Create(ax), Create(f), Write(lab[0]), run_time=1.2)
        ap = ax.get_area(f, x_range=[0, 1.6], color=G, opacity=.5); an = ax.get_area(f, x_range=[-1.6, 0], color=R, opacity=.5)
        pl = MathTex("+", color=G).scale(1.4).move_to(ax.c2p(1.1, .35)); mi = MathTex("-", color=R).scale(1.4).move_to(ax.c2p(-1.1, -.35))
        self.play(FadeIn(ap), Write(pl), run_time=.6); self.play(FadeIn(an), Write(mi), run_time=.6)
        self.play(Write(lab[1:]), lab[2].animate.set_color(Y), run_time=.7)
        self.play(Flash(lab[2], color=Y), run_time=.6)
        self.wait(3)


class AREA(Scene):  # Application of Integrals: x^2 = y and y = x + 2
    def construct(self):
        ax = Axes(x_range=[-2.2, 3, 1], y_range=[-.5, 5.2, 1], x_length=7.6, y_length=5.8, tips=False,
                  axis_config={"color": MUT, "stroke_width": 3}).move_to(SH + DOWN * .2)
        p = ax.plot(lambda x: x * x, x_range=[-2.1, 2.25], color=C, stroke_width=6)
        l = ax.plot(lambda x: x + 2, x_range=[-2.1, 3], color=Y, stroke_width=6)
        pl = MathTex(r"y=x^2", color=C).scale(.95).next_to(ax.c2p(-2.1, 4.4), RIGHT, buff=.2)
        ll = MathTex(r"y=x+2", color=Y).scale(.95).next_to(ax.c2p(2.7, 4.2), RIGHT, buff=.25)
        self.play(Create(ax), run_time=.6)
        self.play(Create(p), Write(pl), run_time=1.1); self.play(Create(l), Write(ll), run_time=1.0)
        reg = ax.get_area(l, x_range=[-1, 2], bounded_graph=p, color=G, opacity=.5)
        self.play(FadeIn(reg), run_time=1.0)
        d1 = Dot(ax.c2p(-1, 1), color=WHITE); d2 = Dot(ax.c2p(2, 4), color=WHITE)
        v1 = DashedLine(ax.c2p(-1, 1), ax.c2p(-1, 0), color=WHITE); v2 = DashedLine(ax.c2p(2, 4), ax.c2p(2, 0), color=WHITE)
        t1 = MathTex("-1", color=WHITE).next_to(ax.c2p(-1, 0), DOWN); t2 = MathTex("2", color=WHITE).next_to(ax.c2p(2, 0), DOWN)
        self.play(FadeIn(d1, d2), Create(v1), Create(v2), Write(t1), Write(t2), run_time=1.0)
        f = MathTex(r"A=\int_{-1}^{2}\big[(x+2)-x^2\big]dx", "=", r"\tfrac{9}{2}", color=WHITE).scale(.9).to_corner(UR, buff=.6)
        f[2].set_color(Y)
        self.play(Write(f), run_time=1.6)
        self.play(Flash(f[2], color=Y), run_time=.6)
        self.wait(3)


class LPP(Scene):  # LPP 2026 Q30: min Z = 13x - 15y, x + y <= 7, 2x - 3y + 6 >= 0
    def construct(self):
        ax = Axes(x_range=[-.5, 8, 1], y_range=[-.5, 7.5, 1], x_length=7.4, y_length=6.2, tips=False,
                  axis_config={"color": MUT, "stroke_width": 3, "include_numbers": True, "font_size": 26}).move_to(SH + DOWN * .1)
        self.play(Create(ax), run_time=.7)
        l1 = ax.plot(lambda x: 7 - x, x_range=[0, 7], color=C, stroke_width=5)
        l2 = ax.plot(lambda x: (2 * x + 6) / 3, x_range=[0, 7.5], color=Y, stroke_width=5)
        t1 = MathTex(r"x+y=7", color=C).scale(.8).next_to(ax.c2p(6.2, .8), UP + RIGHT * .2)
        t2 = MathTex(r"2x-3y+6=0", color=Y).scale(.8).next_to(ax.c2p(7, 6.6), LEFT, buff=.15)
        self.play(Create(l1), Write(t1), run_time=.9); self.play(Create(l2), Write(t2), run_time=.9)
        reg = Polygon(ax.c2p(0, 0), ax.c2p(7, 0), ax.c2p(3, 4), ax.c2p(0, 2), color=G, fill_opacity=.4, stroke_width=0)
        self.play(FadeIn(reg), run_time=.9)
        pts = [((0, 0), "0"), ((7, 0), "91"), ((3, 4), "-21"), ((0, 2), "-30")]
        tbl = VGroup(MathTex(r"\text{Corner}", r"\quad Z=13x-15y", color=MUT).scale(.62))
        rows = []
        for (x, y), z in pts:
            d = Dot(ax.c2p(x, y), color=WHITE, radius=.1)
            r = MathTex(f"({x},{y})", r"\quad", z, color=WHITE).scale(.75); rows.append((d, r))
        tbl.add(*[r for _, r in rows]); tbl.arrange(DOWN, aligned_edge=LEFT, buff=.28).to_corner(UR, buff=.7).shift(DOWN * .3)
        bg = SurroundingRectangle(tbl, color=MUT, buff=.22, stroke_width=2, fill_color="#0d1d44", fill_opacity=.9, corner_radius=.15)
        self.play(FadeIn(bg), Write(tbl[0]), run_time=.5)
        for d, r in rows:
            self.play(FadeIn(d, scale=2), Write(r), run_time=.55)
        best = rows[3]
        self.play(best[1].animate.set_color(Y), best[0].animate.set_color(Y).scale(1.5), Flash(best[0], color=Y), run_time=.8)
        m = MathTex(r"Z_{\min}=-30\ \text{at}\ (0,2)", color=Y).scale(.8).next_to(bg, DOWN, buff=.3)
        self.play(Write(m), run_time=.8)
        self.wait(3)

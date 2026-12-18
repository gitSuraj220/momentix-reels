"""Same-prompt test: Q10 area (y = x|x|, x = -1..1) in Manim, Momentix colours. 1920x1080, 30 fps, ~12 s."""
from manim import *
NAVY = "#0b1630"; Y = "#ffd23f"; G = "#3ee07a"; B = "#6cb6ff"; R = "#ff5a52"
config.background_color = NAVY
class Q10(Scene):
    def construct(self):
        ax = Axes(x_range=[-1.4, 1.4, 1], y_range=[-1.3, 1.3, 1], x_length=6.6, y_length=5.6, tips=False,
                  axis_config={"color": "#9fb0d6", "stroke_width": 3}).shift(LEFT * 2.6)
        f = ax.plot(lambda x: x * abs(x), x_range=[-1, 1], color=Y, stroke_width=7)
        lbl = MathTex(r"y = x|x|", color=Y).scale(1.2).next_to(ax.c2p(1, 1), UP + LEFT * .3)
        self.play(Create(ax), run_time=.8)
        self.play(Create(f), Write(lbl), run_time=1.4)
        r = ax.get_area(f, x_range=[0, 1], color=G, opacity=.45)
        l = ax.get_area(f, x_range=[-1, 0], color=G, opacity=.45)
        tr = MathTex(r"x^2", color=WHITE).move_to(ax.c2p(.75, .3)); tl = MathTex(r"-x^2", color=WHITE).move_to(ax.c2p(-.7, -.3))
        self.play(FadeIn(r), Write(tr), run_time=.8)
        self.play(FadeIn(l), Write(tl), run_time=.8)
        # trap: signed integral cancels
        t1 = MathTex(r"\int_{-1}^{1} x|x|\,dx", "=", "0", color=WHITE).scale(1.1).move_to(RIGHT * 3.6 + UP * 2.6)
        t1[2].set_color(R)
        cross = Text("✗ area kabhi negative nahi", font="Poppins", color=R, weight=BOLD).scale(.5).next_to(t1, DOWN, buff=.25)
        self.play(Write(t1), run_time=1); self.play(FadeIn(cross, shift=UP * .2), run_time=.5)
        # correct: flip the lower area up, equal halves
        tl2 = MathTex(r"x^2", color=WHITE).move_to(ax.c2p(-.75, .3))
        self.play(l.animate.flip(RIGHT, about_point=ax.c2p(0, 0)).set_color(G), Transform(tl, tl2), run_time=1)
        s1 = MathTex(r"A", "=", r"2\int_{0}^{1} x^2\,dx", color=WHITE).scale(1.0).next_to(cross, DOWN, buff=.5)
        s2 = MathTex(r"=", r"2\cdot\frac{1}{3}", color=WHITE).scale(1.0).next_to(s1, DOWN, buff=.35).align_to(s1[1], LEFT)
        s3 = MathTex(r"=", r"\frac{2}{3}", color=Y).scale(1.25).next_to(s2, DOWN, buff=.3).align_to(s1[1], LEFT)
        self.play(TransformMatchingTex(t1.copy(), s1), run_time=1.1)
        self.play(Write(s2), run_time=.8)
        self.play(Write(s3), run_time=.7)
        box = SurroundingRectangle(s3, color=Y, buff=.15, stroke_width=4)
        self.play(Create(box), Flash(box, color=Y), run_time=.7)
        self.wait(1)

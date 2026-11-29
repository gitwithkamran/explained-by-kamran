"""Animated scenes for 'What is an API?' (Manim CE). Each scene stretches to its voiceover length (durations.json)."""
import json
from manim import *

config.background_color = "#0b1120"
DUR = json.load(open("build/durations.json")) if __import__("os").path.exists("build/durations.json") else {}
GREEN, BLUE, ORANGE, GREY, WHITE_ = "#22c55e", "#38bdf8", "#ff9900", "#94a3b8", "#e2e8f0"
FONT = "Segoe UI"
SFX = __import__("os").path.abspath("../../tools/sfx")
def sfx(scene, name, gain=-6): scene.add_sound(f"{SFX}/{name}.wav", gain=gain)

def badge(scene):
    b = RoundedRectangle(corner_radius=0.18, width=3.4, height=0.5, fill_color=GREEN, fill_opacity=1, stroke_width=0)
    t = Text("CODING EXPLAINED", font=FONT, weight=BOLD, font_size=20, color="#0b1120")
    g = VGroup(b, t).to_corner(UL, buff=0.4); scene.add(g)

def fill(scene, key, used):
    rest = DUR.get(key, used + 1) - used
    if rest > 0: scene.wait(rest)

def box(label, color, w=2.6, h=1.6, icon=None):
    r = RoundedRectangle(corner_radius=0.25, width=w, height=h, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.12)
    t = Text(label, font=FONT, weight=BOLD, font_size=30, color=WHITE_)
    if t.width > w - 0.4: t.scale_to_fit_width(w - 0.4)
    t.move_to(r)
    return VGroup(r, t)

class S1Title(Scene):
    def construct(self):
        badge(self)
        dots = VGroup(*[Dot(radius=0.04, color=GREEN).move_to([np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0]) for _ in range(60)]).set_opacity(0.4)
        self.add(dots)
        title = Text("What is an", font=FONT, weight=BOLD, font_size=80, color=WHITE_)
        api = Text("API?", font=FONT, weight=BOLD, font_size=170, color=GREEN)
        g = VGroup(title, api).arrange(DOWN, buff=0.2)
        sub = Text("Explained with a real, live example", font=FONT, font_size=34, color=GREY).next_to(g, DOWN, buff=0.5)
        self.play(Write(title), run_time=1.0)
        sfx(self,"whoosh"); self.play(GrowFromCenter(api), dots.animate.shift(UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.3), run_time=0.8)
        self.play(api.animate.scale(1.06), rate_func=there_and_back, run_time=1.2)
        fill(self, "s1", 4.0)

class S2Waiter(Scene):
    def construct(self):
        badge(self)
        you = box("You\n(the app)", BLUE).shift(LEFT * 4.6)
        waiter = box("Waiter\n= API", GREEN).shift(ORIGIN)
        kitchen = box("Kitchen\n(server)", ORANGE).shift(RIGHT * 4.6)
        sfx(self,"whoosh"); self.play(LaggedStart(FadeIn(you, shift=UP), FadeIn(kitchen, shift=UP), lag_ratio=0.3), run_time=1.4)
        wall = DashedLine(UP * 2.2 + RIGHT * 2.3, DOWN * 2.2 + RIGHT * 2.3, color=GREY)
        no = Text("you never enter the kitchen", font=FONT, font_size=24, color=GREY).next_to(wall, UP, buff=0.2)
        self.play(Create(wall), FadeIn(no), run_time=1.0)
        sfx(self,"pop"); self.play(GrowFromCenter(waiter), run_time=0.8)
        order = RoundedRectangle(corner_radius=0.1, width=1.5, height=0.55, fill_color=BLUE, fill_opacity=1, stroke_width=0)
        ot = Text("order", font=FONT, font_size=24, color="#0b1120").move_to(order); o = VGroup(order, ot).next_to(you, UP, buff=0.2)
        self.play(FadeIn(o, scale=0.5), run_time=0.5)
        sfx(self,"whoosh",-10); self.play(o.animate.next_to(waiter, UP, buff=0.2), run_time=1.0)
        sfx(self,"whoosh",-10); self.play(o.animate.next_to(kitchen, UP, buff=0.2), run_time=1.0)
        food = RoundedRectangle(corner_radius=0.1, width=1.5, height=0.55, fill_color=ORANGE, fill_opacity=1, stroke_width=0)
        ft = Text("data", font=FONT, font_size=24, color="#0b1120").move_to(food); f = VGroup(food, ft).next_to(kitchen, DOWN, buff=0.2)
        self.play(FadeOut(o), FadeIn(f, scale=0.5), run_time=0.6)
        sfx(self,"whoosh",-10); self.play(f.animate.next_to(waiter, DOWN, buff=0.2), run_time=1.0)
        sfx(self,"whoosh",-10); self.play(f.animate.next_to(you, DOWN, buff=0.2), run_time=1.0)
        sfx(self,"ding",-8)
        self.play(Indicate(waiter, color=GREEN, scale_factor=1.15), run_time=1.2)
        full = Text("API = Application Programming Interface", font=FONT, weight=BOLD, font_size=34, color=GREEN).to_edge(DOWN, buff=0.6)
        self.play(Write(full), run_time=1.5)
        fill(self, "s2", 11.0)

class S3Anatomy(Scene):
    def construct(self):
        badge(self)
        head = Text("Anatomy of an API call", font=FONT, weight=BOLD, font_size=50, color=WHITE_).to_edge(UP, buff=1.0)
        self.play(FadeIn(head, shift=DOWN * 0.3), run_time=0.7)
        rows = [("1", "GET", ORANGE, "Method", "give me data"),
                ("2", "api.open-meteo.com/v1/forecast", BLUE, "URL", "the address of the service"),
                ("3", "?latitude=39.47&longitude=-0.38", GREEN, "Parameters", "the details of your order"),
                ("4", '{ "temperature_2m": 9 }', "#facc15", "Response", "JSON: data with names")]
        y = 1.3
        for num, code, col, name, desc in rows:
            circle = Circle(radius=0.32, color=col, fill_opacity=1).move_to([-6.2, y, 0])
            n = Text(num, font=FONT, weight=BOLD, font_size=28, color="#0b1120").move_to(circle)
            c = Text(code, font="Consolas", font_size=30, color=col)
            if c.width > 7.6: c.scale_to_fit_width(7.6)
            c.next_to(circle, RIGHT, buff=0.35)
            lab = VGroup(Text(name, font=FONT, weight=BOLD, font_size=30, color=WHITE_),
                         Text(desc, font=FONT, font_size=24, color=GREY)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            lab.next_to([2.5, y, 0], RIGHT, buff=0)
            sfx(self, "click", -8)
            self.play(GrowFromCenter(VGroup(circle, n)), run_time=0.35)
            self.play(AddTextLetterByLetter(c), run_time=0.9)
            self.play(FadeIn(lab, shift=LEFT * 0.4), run_time=0.45)
            y -= 1.25
        note = Text("(9 °C was the live value in Valencia when we recorded)", font=FONT, font_size=20, color=GREY).to_edge(DOWN, buff=0.35)
        sfx(self, "ding", -8); self.play(FadeIn(note), run_time=0.6)
        fill(self, "s3", 9.6)

class S4Everyday(Scene):
    def construct(self):
        badge(self)
        head = Text("You use APIs every day", font=FONT, weight=BOLD, font_size=48, color=WHITE_).to_edge(UP, buff=1.1)
        self.play(FadeIn(head, shift=DOWN * 0.3), run_time=0.7)
        items = [("Weather app", BLUE), ("Online payment", GREEN), ("Sign in with Google", ORANGE),
                 ("Maps", "#a78bfa"), ("Flights", "#f472b6"), ("AI chatbots", "#facc15")]
        cards = VGroup(*[box(t, c, w=3.8, h=1.15) for t, c in items])
        ys = [1.2, -0.4, -2.0]
        for k, c in enumerate(cards):
            c.move_to([-4.6 if k < 3 else 4.6, ys[k % 3], 0])
        for c in cards:
            sfx(self,"pop",-9); self.play(FadeIn(c, scale=0.6), run_time=0.45)
        hub = box("API", GREEN, w=2.0, h=1.2).move_to([0, -0.4, 0])
        lines = VGroup(*[Line(hub.get_edge_center(LEFT if k < 3 else RIGHT), c.get_edge_center(RIGHT if k < 3 else LEFT),
                              color=GREEN, stroke_opacity=0.6) for k, c in enumerate(cards)])
        sfx(self,"ding",-8); self.play(GrowFromCenter(hub), Create(lines), run_time=1.0)
        self.play(LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(width=8), time_width=0.5) for l in lines], lag_ratio=0.15), run_time=2.0)
        self.play(Indicate(hub, color=GREEN, scale_factor=1.12), run_time=1.0)
        fill(self, "s4", 7.4)

class S5Outro(Scene):
    def construct(self):
        badge(self)
        a = Text("Request in", font=FONT, weight=BOLD, font_size=60, color=BLUE)
        arr = Arrow(LEFT, RIGHT, color=GREEN).scale(1.4)
        b = Text("Data out", font=FONT, weight=BOLD, font_size=60, color=ORANGE)
        g = VGroup(a, arr, b).arrange(RIGHT, buff=0.5).shift(UP * 0.8)
        self.play(FadeIn(a, shift=RIGHT), run_time=0.6); self.play(GrowArrow(arr), run_time=0.6); self.play(FadeIn(b, shift=LEFT), run_time=0.6)
        nxt = Text("Next: Python in 10 minutes", font=FONT, font_size=36, color=WHITE_).shift(DOWN * 0.8)
        sub = RoundedRectangle(corner_radius=0.3, width=4.4, height=0.9, fill_color="#ef4444", fill_opacity=1, stroke_width=0).shift(DOWN * 2.2)
        st = Text("SUBSCRIBE", font=FONT, weight=BOLD, font_size=36, color=WHITE).move_to(sub)
        self.play(Write(nxt), run_time=1.0)
        sfx(self,"pop"); self.play(GrowFromCenter(VGroup(sub, st)), run_time=0.6)
        self.play(Wiggle(VGroup(sub, st)), run_time=1.2)
        fill(self, "s5", 4.6)

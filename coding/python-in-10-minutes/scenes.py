"""Animated scenes for 'Python in 10 Minutes' (coding theme). All values match the real recorded outputs."""
import sys, os
sys.path.insert(0, os.path.abspath("../../tools"))
from mkit import *

G, B, O, W_, GR = T["acc"], T["acc2"], T["warm"], T["fg"], T["grey"]

class S1Title(Scene):
    def construct(self):
        badge(self)
        logo = Text("Python", font=FONT, weight=BOLD, font_size=130, color=W_)
        sub = Text("in 10 minutes", font=FONT, weight=BOLD, font_size=64, color=G)
        g = VGroup(logo, sub).arrange(DOWN, buff=0.15).shift(UP * 0.9)
        sfx(self, "whoosh"); self.play(FadeIn(logo, shift=UP * 0.5), run_time=0.8)
        self.play(Write(sub), run_time=0.8)
        res = VGroup(code("Subtotal: 23.74", 34, W_), code("With 21% VAT: 28.73", 34, G)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        frame = SurroundingRectangle(res, color=G, buff=0.3, corner_radius=0.15)
        lab = Text("you will build this", font=FONT, font_size=26, color=GR).next_to(frame, UP, buff=0.15)
        VGroup(lab, frame, res).next_to(g, DOWN, buff=0.6)
        sfx(self, "pop"); self.play(Create(frame), FadeIn(res, shift=UP * 0.2), FadeIn(lab), run_time=0.9)
        sfx(self, "ding", -8); self.play(Indicate(res[1], color=G), run_time=1.0)
        fill(self, "s1", 3.5)

class S2Why(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("Why Python?"), shift=DOWN * 0.3), run_time=0.6)
        items = [("AI & ChatGPT-style apps", "#a78bfa"), ("Data & Excel automation", G), ("Websites & APIs", B), ("Automating boring tasks", O)]
        cards = VGroup(*[box(t, c, w=5.6, h=1.1, size=28) for t, c in items]).arrange_in_grid(2, 2, buff=0.4).shift(DOWN * 0.2)
        for c in cards: sfx(self, "pop", -9); self.play(FadeIn(c, scale=0.7), run_time=0.4)
        eng = Text("Reads almost like English", font=FONT, weight=BOLD, font_size=36, color=G).to_edge(DOWN, buff=0.7)
        self.play(Write(eng), run_time=1.0)
        fill(self, "s2", 3.2)

class S3Variables(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("Variables = labelled boxes"), shift=DOWN * 0.3), run_time=0.6)
        rows = [("name", '"Ana"', "str  (text)", B), ("age", "25", "int  (whole number)", G),
                ("price", "19.99", "float  (decimal)", O), ("is_student", "True", "bool  (True / False)", "#a78bfa")]
        y = 1.3
        for n, v, t, c in rows:
            lbl = Text(n, font=MONO, font_size=30, color=W_).move_to([-4.6, y, 0])
            bx = box(v, c, w=2.4, h=0.85, size=30, mono=True).move_to([-1.2, y, 0])
            arr = Arrow(lbl.get_right(), bx.get_left(), buff=0.15, color=GR, stroke_width=3)
            tp = Text(t, font=FONT, font_size=24, color=c).next_to(bx, RIGHT, buff=0.5)
            sfx(self, "click", -9)
            self.play(FadeIn(lbl, shift=RIGHT * 0.2), GrowArrow(arr), FadeIn(bx, scale=0.6), run_time=0.5)
            self.play(FadeIn(tp, shift=LEFT * 0.2), run_time=0.3); y -= 1.1
        fill(self, "s3", 3.6)

class S4Lists(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("A list keeps items in order"), shift=DOWN * 0.3), run_time=0.6)
        names = ["apple", "banana", "mango"]
        cells = VGroup(*[box(f'"{n}"', B, w=2.6, h=1.0, size=26, mono=True) for n in names]).arrange(RIGHT, buff=0.15).shift(UP * 0.2 + LEFT * 1.4)
        idx = VGroup(*[Text(str(i), font=MONO, font_size=28, color=O).next_to(c, DOWN, buff=0.2) for i, c in enumerate(cells)])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cells], lag_ratio=0.2), run_time=1.0)
        note = Text("positions start at 0", font=FONT, font_size=26, color=O).next_to(idx, DOWN, buff=0.3)
        self.play(FadeIn(idx), FadeIn(note), run_time=0.6)
        sfx(self, "ding", -9); self.play(Indicate(cells[0], color=G), run_time=0.8)
        kiwi = box('"kiwi"', G, w=2.6, h=1.0, size=26, mono=True).next_to(cells, RIGHT, buff=0.15).shift(UP * 2)
        sfx(self, "whoosh", -8); self.play(FadeIn(kiwi), run_time=0.3)
        self.play(kiwi.animate.shift(DOWN * 2), run_time=0.7)
        i3 = Text("3", font=MONO, font_size=28, color=O).next_to(kiwi, DOWN, buff=0.2); self.play(FadeIn(i3), run_time=0.3)
        ln = code("len(fruits)  ->  4", 32, G).to_edge(DOWN, buff=0.7); self.play(Write(ln), run_time=0.8)
        fill(self, "s4", 5.6)

class S5If(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("if / else: a decision"), shift=DOWN * 0.3), run_time=0.6)
        q = Square(side_length=1.9, color=O, fill_opacity=0.12).rotate(PI / 4).shift(UP * 0.4)
        qt = Text("age >= 18 ?", font=MONO, font_size=24, color=W_).move_to(q)
        age = pill("age = 17", B).next_to(q, LEFT, buff=1.2)
        yes = box("You can vote", G, w=3.6, h=0.9, size=26).move_to([-4, -1.8, 0])
        no = box("Not yet, wait 1 year", O, w=4.2, h=0.9, size=26).move_to([4, -1.8, 0])
        ay = Arrow(q.get_left(), yes.get_top(), color=G, buff=0.1); an = Arrow(q.get_right(), no.get_top(), color=O, buff=0.1)
        ly = Text("True", font=MONO, font_size=24, color=G).next_to(ay, LEFT, buff=0.05); lnn = Text("False", font=MONO, font_size=24, color=O).next_to(an, RIGHT, buff=0.05)
        self.play(FadeIn(age, shift=DOWN * 0.3), run_time=0.5)
        sfx(self, "pop", -8); self.play(DrawBorderThenFill(q), Write(qt), run_time=0.9)
        self.play(GrowArrow(ay), GrowArrow(an), FadeIn(ly), FadeIn(lnn), FadeIn(yes), FadeIn(no), run_time=0.9)
        dot = Dot(color=O, radius=0.12).move_to(q.get_right())
        sfx(self, "whoosh", -9); self.play(MoveAlongPath(dot, an.copy()), run_time=1.0)
        sfx(self, "ding", -8); self.play(Indicate(no, color=O), FadeOut(dot), yes.animate.set_opacity(0.3), run_time=0.9)
        fill(self, "s5", 4.4)

class S6Loop(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("A for loop repeats for each item"), shift=DOWN * 0.3), run_time=0.6)
        names = ["apple", "banana", "mango"]
        cells = VGroup(*[box(f'"{n}"', B, w=2.6, h=1.0, size=26, mono=True) for n in names]).arrange(RIGHT, buff=0.2).shift(UP * 0.8)
        self.play(FadeIn(cells), run_time=0.5)
        ptr = Arrow(UP, DOWN, color=G).scale(0.5).next_to(cells[0], UP, buff=0.1)
        outs = VGroup()
        self.play(GrowArrow(ptr), run_time=0.3)
        for i, n in enumerate(names):
            if i: sfx(self, "whoosh", -12); self.play(ptr.animate.next_to(cells[i], UP, buff=0.1), run_time=0.5)
            self.play(Indicate(cells[i], color=G), run_time=0.4)
            o = code(f"I like {n}", 30, W_)
            o.move_to([0, -1.0 - 0.6 * i, 0]); sfx(self, "click", -9); self.play(FadeIn(o, shift=UP * 0.2), run_time=0.35); outs.add(o)
        fill(self, "s6", 4.6)

class S7Function(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("A function is a reusable machine"), shift=DOWN * 0.3), run_time=0.6)
        m = box("add_vat()\nx 1.21, round", "#a78bfa", w=4.2, h=1.8, size=30).shift(DOWN * 0.2)
        self.play(FadeIn(m, scale=0.8), run_time=0.6)
        for i, (a, b) in enumerate([("100", "121.0"), ("19.99", "24.19")]):
            inp = pill(a, B, 32).move_to([-6, -0.2, 0]); out = pill(b, G, 32)
            sfx(self, "whoosh", -10); self.play(FadeIn(inp), inp.animate.move_to(m.get_left() + LEFT * 0.2), run_time=0.8)
            self.play(FadeOut(inp, scale=0.3), Wiggle(m), run_time=0.6)
            out.move_to(m.get_right() + RIGHT * 0.3); self.add(out)
            sfx(self, "pop", -8); self.play(out.animate.move_to([5.4, 0.7 - 1.1 * i, 0]), run_time=0.8)
        fill(self, "s7", 5.0)

class S8Recap(Scene):
    def construct(self):
        badge(self); self.play(FadeIn(title("You now know the 5 basics"), shift=DOWN * 0.3), run_time=0.6)
        items = ["Variables", "Lists", "if / else", "for loops", "Functions"]
        rows = VGroup(*[Text("✓  " + t, font=FONT, weight=BOLD, font_size=36, color=W_) for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.28).shift(LEFT * 2.5 + DOWN * 0.2)
        for r in rows: sfx(self, "pop", -10); self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.35)
        side = VGroup(Text("Free playground + code", font=FONT, font_size=28, color=G),
                      Text("link in the description", font=FONT, font_size=24, color=GR)).arrange(DOWN, buff=0.1).shift(RIGHT * 3.6 + UP * 0.4)
        sub = pill("SUBSCRIBE", "#ef4444", 34).next_to(side, DOWN, buff=0.6)
        self.play(FadeIn(side), run_time=0.5); sfx(self, "ding", -8); self.play(GrowFromCenter(sub), run_time=0.5); self.play(Wiggle(sub), run_time=1.0)
        fill(self, "s8", 5.4)

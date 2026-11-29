"""Shared Manim helpers for Explained by Kamran: per-playlist theme, badge, boxes, sound effects, voice-length padding."""
import json, os
from manim import *

THEME_KEY = os.environ.get("EBK_THEME", "coding")
THEMES = {
    "ai":      dict(bg="#120a26", fg="#f0ecff", grey="#aaa0d2", acc="#a78bfa", acc2="#22d3ee", warm="#f472b6", badge="AI EXPLAINED"),
    "excel":   dict(bg="#0f1f17", fg="#eafaf1", grey="#9cc4ad", acc="#21a366", acc2="#7ee0a8", warm="#facc15", badge="EXCEL EXPLAINED"),
    "coding":  dict(bg="#0b1120", fg="#e2e8f0", grey="#94a3b8", acc="#22c55e", acc2="#38bdf8", warm="#ff9900", badge="CODING EXPLAINED"),
    "money":   dict(bg="#10100e", fg="#f5f0e1", grey="#b4aa8c", acc="#eab308", acc2="#fde047", warm="#22c55e", badge="MONEY EXPLAINED"),
    "selling": dict(bg="#0f1115", fg="#e9ecf1", grey="#9aa3b2", acc="#ff9900", acc2="#ffc45c", warm="#38bdf8", badge="SELLING ONLINE EXPLAINED"),
    "career":  dict(bg="#0e1a3a", fg="#f1f5ff", grey="#a5b4d8", acc="#3b82f6", acc2="#0ea5e9", warm="#facc15", badge="CAREER EXPLAINED"),
}
T = THEMES[THEME_KEY]
config.background_color = T["bg"]
FONT, MONO = "Segoe UI", "Consolas"
SFX = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "sfx"))
DUR = json.load(open("build/durations.json")) if os.path.exists("build/durations.json") else {}

def sfx(scene, name, gain=-6):
    scene.add_sound(os.path.join(SFX, f"{name}.wav"), gain=gain)

def badge(scene):
    t = Text(T["badge"], font=FONT, weight=BOLD, font_size=20, color=T["bg"])
    b = RoundedRectangle(corner_radius=0.18, width=t.width + 0.5, height=0.5, fill_color=T["acc"], fill_opacity=1, stroke_width=0)
    scene.add(VGroup(b, t.move_to(b)).to_corner(UL, buff=0.4))

def fill(scene, key, used):
    """Hold the last frame until the voiceover for this scene ends."""
    rest = DUR.get(key, used + 1) - used
    if rest > 0: scene.wait(rest)

def title(txt, size=50):
    t = Text(txt, font=FONT, weight=BOLD, font_size=size, color=T["fg"])
    if t.width > 12.5: t.scale_to_fit_width(12.5)
    return t.to_edge(UP, buff=1.0)

def box(label, color, w=2.6, h=1.4, size=30, mono=False):
    r = RoundedRectangle(corner_radius=0.22, width=w, height=h, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.14)
    t = Text(label, font=MONO if mono else FONT, weight=NORMAL if mono else BOLD, font_size=size, color=T["fg"])
    if t.width > w - 0.35: t.scale_to_fit_width(w - 0.35)
    if t.height > h - 0.25: t.scale_to_fit_height(h - 0.25)
    return VGroup(r, t.move_to(r))

def code(txt, size=30, color=None):
    t = Text(txt, font=MONO, font_size=size, color=color or T["acc2"])
    if t.width > 12.5: t.scale_to_fit_width(12.5)
    return t

def pill(txt, color, size=26):
    t = Text(txt, font=FONT, weight=BOLD, font_size=size, color=T["bg"])
    r = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5, height=t.height + 0.35, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(r, t.move_to(r))

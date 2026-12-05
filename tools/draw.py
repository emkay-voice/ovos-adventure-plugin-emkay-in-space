"""Emkay in space's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size). AURA's lamp is a voice's picture: aura_on while she
speaks, aura_off while she listens. Plain SVG: shapes and gradients, no
scripts, no animation, no images inside - so they show on every screen.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(11)                     # the same pictures every time


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def stars(n, x0=0, y0=0, x1=800, y1=500):
    return "".join(f'<circle cx="{random.uniform(x0, x1):.0f}" cy="{random.uniform(y0, y1):.0f}" r="{random.uniform(0.6, 2):.1f}" '
                   f'fill="#fff" fill-opacity="{random.uniform(0.4, 1):.2f}"/>' for _ in range(n))


def room(top, bottom, *parts, floor="#1d2633"):
    """A room of the ship: walls with panels, a floor."""
    panels = "".join(f'<rect x="{x}" y="40" width="96" height="330" rx="8" fill="#000" fill-opacity="0.12"/>'
                     for x in range(20, 800, 112))
    return svg(800, 500, gradient("wall", top, bottom), '<rect width="800" height="500" fill="url(#wall)"/>', panels,
               f'<rect y="400" width="800" height="100" fill="{floor}"/><rect y="400" width="800" height="5" fill="#9fb8d0" fill-opacity="0.25"/>',
               *parts)


def door(x, y=220, w=110, h=180, colour="#0b1018"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#5b6b80"/>'
            f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="{h - 10}" rx="10" fill="{colour}"/>')


# ---- rooms ------------------------------------------------------------------

def cryo():
    glow = '<rect y="390" width="800" height="20" fill="#5ad1ff" fill-opacity="0.35"/>'
    return room("#1b3550", "#0d1b2a", glow, door(640), floor="#132436")


def corridor():
    lines = "".join(f'<line x1="{x}" y1="60" x2="{x}" y2="400" stroke="#2b3a4d" stroke-width="3"/>' for x in range(60, 800, 90))
    ladder = ('<rect x="200" y="60" width="10" height="340" fill="#6b7d94"/><rect x="250" y="60" width="10" height="340" fill="#6b7d94"/>'
              + "".join(f'<rect x="200" y="{y}" width="60" height="8" fill="#6b7d94"/>' for y in range(80, 400, 36)))
    big = ('<rect x="590" y="200" width="200" height="200" rx="18" fill="#7a2230"/><rect x="602" y="212" width="176" height="188" rx="12" fill="#3b0f17"/>'
           '<text x="690" y="320" font-family="sans-serif" font-size="30" fill="#ffb3b3" text-anchor="middle">POD</text>')
    return room("#151d29", "#0a0f16", lines, door(30), ladder, door(300, 230, 100, 170), door(440, 230, 100, 170), big)


def galley():
    food = "".join(f'<rect x="{x}" y="{y}" width="40" height="14" rx="5" fill="{c}" transform="rotate({r} {x + 20} {y + 7})"/>'
                   for x, y, c, r in ((430, 180, "#f2b134", 12), (520, 140, "#7bc96f", -18), (600, 210, "#e86b5a", 30)))
    counter = '<rect x="380" y="300" width="300" height="100" fill="#4d5f75"/><rect x="370" y="290" width="320" height="16" fill="#8fa3ba"/>'
    return room("#2a3b4f", "#16212e", counter, food, door(700, 220, 90, 180))


def workshop():
    tools = "".join(f'<rect x="{x}" y="90" width="8" height="{h}" fill="#9aa9bb"/>' for x, h in ((470, 70), (500, 90), (530, 60), (560, 80)))
    wires = '<path d="M440 60 Q480 160 520 70 T620 80" fill="none" stroke="#e8b04a" stroke-width="5"/>'
    bench = ('<rect x="240" y="400" width="360" height="14" fill="#8fa3ba"/><rect x="250" y="410" width="16" height="90" fill="#5b6b80"/>'
             '<rect x="574" y="410" width="16" height="90" fill="#5b6b80"/>')
    return room("#26324a", "#141b29", '<rect x="440" y="80" width="200" height="120" rx="8" fill="#1b2433"/>', tools, wires, bench, door(40))


def bridge():
    window = ('<path d="M60 40 H740 L700 300 H100 Z" fill="#020611"/>' + stars(90, 70, 45, 730, 295)
              + '<circle cx="230" cy="190" r="80" fill="#2f74c0"/>'
              + '<path d="M170 150 q40 20 80 -10 q30 30 60 10" fill="none" stroke="#7fd3ff" stroke-width="10" opacity="0.6"/>'
              + '<path d="M60 40 H740 L700 300 H100 Z" fill="none" stroke="#8fa3ba" stroke-width="10"/>')
    console = '<path d="M80 400 L130 320 H670 L720 400 Z" fill="#33445a"/>' + "".join(
        f'<circle cx="{x}" cy="350" r="6" fill="{c}"/>' for x, c in ((200, "#4cd28a"), (240, "#f5c518"), (280, "#22a7f0"), (520, "#4cd28a"), (600, "#ef5b5b")))
    return room("#1a2433", "#0b111a", window, console, door(20, 260, 70, 140))


def podbay():
    rails = '<rect y="380" width="800" height="10" fill="#6b7d94"/><rect y="395" width="800" height="5" fill="#6b7d94"/>'
    pod = ('<ellipse cx="460" cy="290" rx="190" ry="95" fill="#d9e1ea"/><ellipse cx="460" cy="290" rx="190" ry="95" fill="none" stroke="#8fa3ba" stroke-width="6"/>'
           '<rect x="420" y="232" width="110" height="80" rx="30" fill="#1b2433"/><circle cx="600" cy="290" r="18" fill="#22a7f0"/>')
    return room("#22303f", "#10171f", rails, pod, door(20))


def pod():
    ship = ('<g transform="translate(560 140) rotate(-10)"><rect x="-90" y="-20" width="180" height="40" rx="16" fill="#8fa3ba"/>'
            '<rect x="-40" y="-50" width="60" height="30" fill="#5b6b80"/><circle cx="60" cy="-4" r="5" fill="#ef5b5b"/></g>')
    return svg(800, 500, '<rect width="800" height="500" fill="#020611"/>', stars(160),
               '<circle cx="180" cy="430" r="230" fill="#2f74c0"/>'
               '<path d="M40 330 q80 30 160 -20 q60 40 140 0" fill="none" stroke="#7fd3ff" stroke-width="14" opacity="0.5"/>',
               ship, '<rect width="800" height="500" fill="none" stroke="#1b2433" stroke-width="60" rx="120"/>')


# ---- things -----------------------------------------------------------------

def torch():
    return svg(100, 100, '<rect x="14" y="40" width="54" height="22" rx="8" fill="#5b6b80"/>',
               '<path d="M68 36 L86 28 V74 L68 66 Z" fill="#8fa3ba"/><path d="M86 30 L100 22 V80 L86 72 Z" fill="#fff6c8" fill-opacity="0.7"/>')


def pods():
    one = lambda x: (f'<rect x="{x}" y="10" width="28" height="86" rx="14" fill="#cfe4f2"/>'
                     f'<rect x="{x + 5}" y="18" width="18" height="60" rx="9" fill="#5ad1ff" fill-opacity="0.35"/>')
    return svg(100, 100, one(2), one(36), one(70))


def fridge():
    return svg(100, 100, '<rect x="22" y="2" width="56" height="96" rx="8" fill="#c7d0da"/>',
               '<line x1="22" y1="38" x2="78" y2="38" stroke="#8a96a3" stroke-width="3"/>',
               '<rect x="68" y="14" width="4" height="16" fill="#6b7480"/><rect x="68" y="48" width="4" height="22" fill="#6b7480"/>',
               '<path d="M36 52 l6 -12 l6 12 z" fill="#ef5b5b"/>')


def battery():
    return svg(100, 100, '<rect x="20" y="22" width="56" height="60" rx="8" fill="#2f3b4c"/><rect x="38" y="14" width="20" height="10" fill="#8fa3ba"/>',
               '<path d="M52 32 L38 56 H50 L44 74 L62 46 H50 Z" fill="#f5c518"/>')


def emkay():
    """Emkay: a black head with its face (grey rings, white arcs, a smile) on a little body with wheels."""
    face = ('<g fill="none" stroke-width="5" stroke-linecap="round">'
            '<circle cx="36" cy="34" r="9" stroke="#555"/><path d="M27 34 a9 9 0 0 1 18 0" stroke="#fff"/>'
            '<circle cx="64" cy="34" r="9" stroke="#555"/><path d="M55 34 a9 9 0 0 1 18 0" stroke="#fff"/>'
            '<path d="M38 50 q12 9 24 0" stroke="#22a7f0"/></g>')
    return svg(100, 100, '<rect x="14" y="10" width="72" height="54" rx="18" fill="#000"/>', face,
               '<rect x="30" y="64" width="40" height="22" rx="6" fill="#2b3442"/>',
               '<circle cx="34" cy="90" r="8" fill="#5b6b80"/><circle cx="66" cy="90" r="8" fill="#5b6b80"/>')


def vent():
    slats = "".join(f'<rect x="12" y="{y}" width="76" height="6" rx="3" fill="#2b3442"/>' for y in range(30, 76, 12))
    return svg(100, 100, '<rect x="6" y="20" width="88" height="64" rx="8" fill="#5b6b80"/>', slats)


def logbook():
    return svg(100, 100, '<path d="M8 30 Q30 20 50 30 V86 Q30 76 8 86 Z" fill="#e9dfc6"/>',
               '<path d="M92 30 Q70 20 50 30 V86 Q70 76 92 86 Z" fill="#f4ecd8"/>',
               "".join(f'<line x1="{x0}" y1="{y}" x2="{x0 + 30}" y2="{y}" stroke="#8a7a5a" stroke-width="2"/>'
                       for x0 in (14, 56) for y in range(42, 78, 8)))


def keycard():
    return svg(100, 100, '<rect x="8" y="26" width="84" height="52" rx="8" fill="#d4af37"/>',
               '<rect x="16" y="36" width="22" height="16" rx="3" fill="#8a6d1c"/>',
               '<text x="66" y="64" font-family="sans-serif" font-weight="bold" font-size="16" fill="#5a4410" text-anchor="middle">POD</text>')


def core():
    return svg(100, 100, gradient("glass", "#1b2433", "#000"), '<rect x="30" y="0" width="40" height="100" rx="10" fill="url(#glass)"/>',
               '<rect x="34" y="4" width="6" height="92" rx="3" fill="#fff" fill-opacity="0.12"/>')


def aura(on):
    """AURA's red lamp: lit while she speaks."""
    lit = ('<circle cx="50" cy="50" r="48" fill="#ff3b30" fill-opacity="0.25"/><circle cx="50" cy="50" r="36" fill="#ff3b30" fill-opacity="0.35"/>'
           '<circle cx="50" cy="50" r="24" fill="#ff453a"/><circle cx="42" cy="42" r="7" fill="#fff" fill-opacity="0.7"/>')
    dark = '<circle cx="50" cy="50" r="24" fill="#4a1010"/><circle cx="43" cy="43" r="5" fill="#fff" fill-opacity="0.15"/>'
    return svg(100, 100, '<circle cx="50" cy="50" r="30" fill="#2b3442"/>', lit if on else dark)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    drawings = {"cryo": cryo, "corridor": corridor, "galley": galley, "workshop": workshop, "bridge": bridge,
                "podbay": podbay, "pod": pod, "torch": torch, "pods": pods, "fridge": fridge, "battery": battery,
                "emkay": emkay, "vent": vent, "logbook": logbook, "keycard": keycard, "core": core,
                "aura_on": lambda: aura(True), "aura_off": lambda: aura(False)}
    for name, draw in drawings.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
        print(name)

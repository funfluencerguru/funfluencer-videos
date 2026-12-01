"""Spot-the-difference scene: sardi ki sabzi mandi (winter veggie cart). draw(changes) -> SVG 500x900.
Picture A = draw(set()), picture B = draw(set(DIFFS)). Each key in DIFFS is one deliberate change."""
import math

SCENE = "Sardi ki sabzi mandi"
# key -> Hinglish answer line (top to bottom)
DIFFS = {
    "bird": "Chhat (awning) pe ek chidiya aa gayi",
    "price": "Board pe gajar ka rate ₹40 se ₹60 ho gaya",
    "tomato": "Tamatar ke dher se ek tamatar gayab hai",
    "bag": "Aunty ka thaila peela se pink ho gaya",
    "wheel": "Thele ke left pahiye mein 4 ki jagah 6 spokes",
}

S = 'stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
T = 'stroke="#111" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def draw(ch=frozenset()):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 900" width="500" height="900">',
         '<rect width="500" height="900" fill="#cfe8fb"/>']
    # winter sun + cloud
    o.append(f'<circle cx="420" cy="70" r="38" fill="#ffe680" {S}/>')
    o.append(f'<path d="M40 110 q10 -35 45 -25 q15 -30 50 -10 q35 -5 35 30 z" fill="#fff" {T}/>')
    # stall poles
    o.append(f'<rect x="30" y="200" width="16" height="420" fill="#8b5a2b" {S}/>')
    o.append(f'<rect x="454" y="200" width="16" height="420" fill="#8b5a2b" {S}/>')
    # striped awning
    o.append('<clipPath id="aw"><path d="M10 160 L490 160 L470 250 L30 250 Z"/></clipPath>')
    o.append('<g clip-path="url(#aw)">')
    for i in range(10):
        c = "#e63946" if i % 2 == 0 else "#ffffff"
        o.append(f'<rect x="{i*50}" y="150" width="50" height="110" fill="{c}"/>')
    o.append('</g>')
    o.append(f'<path d="M10 160 L490 160 L470 250 L30 250 Z" fill="none" {S}/>')
    for i in range(9):  # scalloped edge
        x = 30 + i * 49
        c = "#e63946" if i % 2 == 0 else "#ffffff"
        o.append(f'<path d="M{x} 250 q24.5 34 49 0 z" fill="{c}" {T}/>')
    if "bird" in ch:
        bx, by = 360, 150
        o.append(f'<ellipse cx="{bx}" cy="{by-12}" rx="20" ry="14" fill="#8d6e63" {T}/>')
        o.append(f'<circle cx="{bx+16}" cy="{by-26}" r="10" fill="#8d6e63" {T}/>')
        o.append(f'<path d="M{bx+25} {by-27} l10 3 l-10 3 z" fill="#ffb703" stroke="#111" stroke-width="2"/>')
        o.append(f'<circle cx="{bx+18}" cy="{by-28}" r="2.5" fill="#111"/>')
        o.append(f'<path d="M{bx-18} {by-14} l-14 -8 l4 12 z" fill="#6d4c41" stroke="#111" stroke-width="2"/>')
    # price board hanging under awning
    o.append(f'<line x1="300" y1="285" x2="300" y2="300" {T}/><line x1="420" y1="285" x2="420" y2="300" {T}/>')
    o.append(f'<rect x="285" y="300" width="150" height="96" rx="8" fill="#2b2d42" {S}/>')
    o.append('<text x="360" y="332" font-family="Arial,sans-serif" font-size="24" font-weight="900" fill="#ffd166" text-anchor="middle">GAJAR</text>')
    price = "₹60/kg" if "price" in ch else "₹40/kg"
    o.append(f'<text x="360" y="382" font-family="Arial,sans-serif" font-size="46" font-weight="900" fill="#fff" text-anchor="middle" textLength="134" lengthAdjust="spacingAndGlyphs">{price}</text>')
    # sabziwala behind the cart (left) with woolly cap + shawl
    sx = 140
    o.append(f'<path d="M{sx-45} 490 L{sx+45} 490 L{sx+55} 560 L{sx-55} 560 Z" fill="#457b9d" {S}/>')
    o.append(f'<path d="M{sx+40} 505 L{sx+80} 470 L{sx+92} 430" fill="none" {S}/>')
    o.append(f'<circle cx="{sx+94}" cy="424" r="10" fill="#ffd7b0" {T}/>')
    o.append(f'<circle cx="{sx}" cy="440" r="40" fill="#ffd7b0" {S}/>')
    o.append(f'<path d="M{sx-40} 432 Q{sx-40} 392 {sx} 392 Q{sx+40} 392 {sx+40} 432 Z" fill="#6a4c93" {S}/>')
    o.append(f'<circle cx="{sx}" cy="388" r="9" fill="#ffd166" {T}/>')
    o.append(f'<circle cx="{sx-13}" cy="445" r="4.5" fill="#111"/><circle cx="{sx+13}" cy="445" r="4.5" fill="#111"/>')
    o.append(f'<path d="M{sx-14} 462 Q{sx} 474 {sx+14} 462" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<path d="M{sx-16} 456 q8 -6 16 0 q8 -6 16 0" fill="none" stroke="#111" stroke-width="4"/>')
    # cart (thela)
    o.append(f'<rect x="20" y="560" width="400" height="60" rx="6" fill="#c97b3d" {S}/>')
    for x in (100, 200, 300):
        o.append(f'<line x1="{x}" y1="566" x2="{x}" y2="614" stroke="#8b5a2b" stroke-width="5"/>')
    o.append(f'<line x1="420" y1="590" x2="485" y2="575" {S}/>')
    # veggies on cart: carrots (left), cauliflower, tomatoes, peas (right)
    for i, (x, a) in enumerate(((40, -20), (62, -8), (84, 6), (55, 12), (100, -14))):
        o.append(f'<g transform="rotate({a} {x+10} 540)"><path d="M{x} 520 L{x+20} 520 L{x+10} 560 Z" fill="#f77f00" {T}/>'
                 f'<path d="M{x+4} 520 l-4 -14 M{x+10} 520 l0 -16 M{x+16} 520 l4 -14" stroke="#2d6a4f" stroke-width="4" stroke-linecap="round"/></g>')
    # cauliflower (gobhi)
    o.append(f'<path d="M150 560 Q140 520 160 515 L200 515 Q220 520 210 560 Z" fill="#52b788" {T}/>')
    for x, y in ((165, 520), (182, 512), (198, 522), (175, 530), (192, 534)):
        o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff8e1" {T}/>')
    # tomatoes pile
    toms = [(250, 548), (274, 548), (298, 548), (262, 528), (286, 528), (274, 508)]
    if "tomato" in ch:
        toms.remove((274, 508))
    for x, y in toms:
        o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#e63946" {T}/>')
        o.append(f'<path d="M{x-4} {y-11} l4 4 l4 -4" fill="none" stroke="#2d6a4f" stroke-width="3"/>')
    # peas (matar) basket
    o.append(f'<path d="M330 530 L410 530 L400 560 L340 560 Z" fill="#d4a373" {T}/>')
    for x in (342, 358, 374, 390):
        o.append(f'<ellipse cx="{x+6}" cy="526" rx="11" ry="6" fill="#80b918" stroke="#111" stroke-width="3" transform="rotate(-15 {x+6} 526)"/>')
    # wheels
    for wx, key in ((80, "wheel"), (290, None)):
        o.append(f'<circle cx="{wx}" cy="660" r="44" fill="#ffd166" {S}/>')
        n = 6 if (key and key in ch) else 4
        for k in range(n):
            a = math.pi * k / n
            dx, dy = 38 * math.cos(a), 38 * math.sin(a)
            o.append(f'<line x1="{wx-dx:.1f}" y1="{660-dy:.1f}" x2="{wx+dx:.1f}" y2="{660+dy:.1f}" stroke="#111" stroke-width="5"/>')
        o.append(f'<circle cx="{wx}" cy="660" r="9" fill="#111"/>')
    # ground
    o.append(f'<rect x="-10" y="704" width="520" height="210" fill="#e9c46a" {S}/>')
    for x, y in ((40, 760), (220, 860), (460, 780), (150, 800)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="7" fill="#c9a24f" stroke="#111" stroke-width="3"/>')
    # aunty customer (right) in shawl with bag
    ax = 432
    o.append(f'<line x1="{ax-14}" y1="800" x2="{ax-18}" y2="860" {S}/><line x1="{ax+14}" y1="800" x2="{ax+18}" y2="860" {S}/>')
    o.append(f'<path d="M{ax-30} 700 L{ax+30} 700 L{ax+46} 810 L{ax-46} 810 Z" fill="#f28482" {S}/>')
    o.append(f'<path d="M{ax-34} 712 L{ax+36} 760" stroke="#ffd166" stroke-width="10"/>')
    o.append(f'<line x1="{ax-26}" y1="720" x2="{ax-62}" y2="770" {S}/>')
    bagc = "#ff5fa2" if "bag" in ch else "#ffd60a"
    o.append(f'<path d="M{ax-88} 770 L{ax-40} 770 L{ax-44} 825 L{ax-84} 825 Z" fill="{bagc}" {S}/>')
    o.append(f'<path d="M{ax-78} 770 Q{ax-64} 745 {ax-50} 770" fill="none" {T}/>')
    o.append(f'<circle cx="{ax}" cy="668" r="32" fill="#ffd7b0" {S}/>')
    o.append(f'<path d="M{ax-33} 664 Q{ax-30} 628 {ax} 630 Q{ax+30} 628 {ax+33} 664 Q{ax+20} 646 {ax} 646 Q{ax-20} 646 {ax-33} 664 Z" fill="#111"/>')
    o.append(f'<circle cx="{ax-10}" cy="670" r="3.5" fill="#111"/><circle cx="{ax+10}" cy="670" r="3.5" fill="#111"/>')
    o.append(f'<circle cx="{ax}" cy="658" r="3" fill="#e63946"/>')
    o.append(f'<path d="M{ax-8} 680 Q{ax} 688 {ax+8} 680" fill="none" stroke="#111" stroke-width="3" stroke-linecap="round"/>')
    o.append('</svg>')
    return "\n".join(o)

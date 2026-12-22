"""Spot-the-difference scene: Christmas-week cake shop (bakery counter). draw(changes) -> SVG 500x900.
Picture A = draw(set()), picture B = draw(set(DIFFS)). Each key in DIFFS is one deliberate change."""

SCENE = "Christmas wali bakery"
# key -> Hinglish answer line (top to bottom)
DIFFS = {
    "clock": "Deewar ki ghadi 4 baje se 8 baje ho gayi",
    "bauble": "Tree ka ek laal ball neela ho gaya",
    "cherry": "Bade cake ke upar ki cherry gayab",
    "price": "Plum cake ka price ₹250 se ₹350 ho gaya",
    "candy": "Bachchi ke paas wale gift box pe candy cane aa gayi",
}

S = 'stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
T = 'stroke="#111" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
FONT = 'font-family="Comic Sans MS,Segoe UI,Arial,sans-serif" font-weight="900" text-anchor="middle" fill="#111"'


def gift(x, y, w, h, col, rib):
    cx = x + w / 2
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}" {S}/>',
            f'<rect x="{cx-7}" y="{y}" width="14" height="{h}" fill="{rib}" {T}/>',
            f'<path d="M{cx} {y} q-30 -28 -28 -4 q2 8 28 4 q30 -28 28 -4 q-2 8 -28 4 Z" fill="{rib}" {T}/>']


def draw(ch=frozenset()):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 900" width="500" height="900">',
         '<rect width="500" height="900" fill="#ffe3c2"/>']
    for x in range(25, 500, 75):  # wallpaper stripes
        o.append(f'<rect x="{x}" y="0" width="26" height="620" fill="#ffd6a8"/>')
    o.append(f'<rect x="-10" y="620" width="520" height="290" fill="#c98f5e" {S}/>')
    for y in (700, 790, 870):
        o.append(f'<line x1="0" y1="{y}" x2="500" y2="{y}" stroke="#a87043" stroke-width="4"/>')
    # string lights
    o.append(f'<path d="M-10 30 Q120 90 250 34 Q380 90 510 30" fill="none" {T}/>')
    for x, y, c in [(40, 60, "#e63946"), (105, 73, "#ffd60a"), (170, 68, "#2a9d8f"), (235, 50, "#3a86ff"),
                    (300, 58, "#e63946"), (365, 73, "#ffd60a"), (430, 66, "#2a9d8f")]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="13" fill="{c}" {T}/>')
    # shop sign
    o.append(f'<rect x="110" y="104" width="225" height="66" rx="14" fill="#d6246e" {S}/>')
    o.append(f'<text x="222" y="150" font-size="36" {FONT} style="fill:#fff">CAKE SHOP</text>')
    # wall clock
    o.append(f'<circle cx="420" cy="150" r="46" fill="#fff" {S}/>')
    for dx, dy in ((0, -34), (34, 0), (0, 34), (-34, 0)):
        o.append(f'<circle cx="{420+dx}" cy="{150+dy}" r="3.5" fill="#111"/>')
    o.append(f'<line x1="420" y1="150" x2="420" y2="122" {T}/>')
    hx = 394 if "clock" in ch else 446
    o.append(f'<line x1="420" y1="150" x2="{hx}" y2="165" stroke="#e63946" stroke-width="9" stroke-linecap="round"/>')
    o.append('<circle cx="420" cy="150" r="5" fill="#111"/>')
    # decorated tree (left)
    o.append(f'<rect x="78" y="560" width="26" height="50" fill="#8b5a2b" {S}/>')
    o.append(f'<path d="M55 604 L127 604 L118 650 L64 650 Z" fill="#e76f51" {S}/>')
    o.append(f'<path d="M91 400 L172 566 L10 566 Z" fill="#2d8a4e" {S}/>')
    o.append(f'<path d="M91 320 L156 466 L26 466 Z" fill="#35a05b" {S}/>')
    o.append(f'<path d="M91 250 L138 366 L44 366 Z" fill="#3db268" {S}/>')
    o.append(f'<path d="M91 212 L100 234 L123 235 L105 250 L112 273 L91 260 L70 273 L77 250 L59 235 L82 234 Z" fill="#ffd60a" {T}/>')
    bb = "#3a86ff" if "bauble" in ch else "#e63946"
    for x, y, c in [(82, 330, "#ffd60a"), (108, 420, bb), (62, 440, "#ff8fab"), (50, 535, "#ffd60a"),
                    (95, 512, "#ff8fab"), (135, 540, "#e63946")]:
        o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}" {T}/>')
    # shopkeeper behind the counter
    kx = 335
    o.append(f'<path d="M{kx-46} 372 L{kx+46} 372 L{kx+54} 520 L{kx-54} 520 Z" fill="#3a86ff" {S}/>')
    o.append(f'<path d="M{kx-26} 390 L{kx+26} 390 L{kx+32} 520 L{kx-32} 520 Z" fill="#fff" {T}/>')
    o.append(f'<path d="M{kx+44} 384 L{kx+92} 350 L{kx+100} 296" fill="none" {S}/>')
    o.append(f'<circle cx="{kx}" cy="322" r="42" fill="#e8b48a" {S}/>')
    o.append(f'<path d="M{kx-38} 296 Q{kx-66} 246 {kx-26} 246 Q{kx} 216 {kx+26} 246 Q{kx+66} 246 {kx+38} 296 Z" fill="#fff" {S}/>')
    o.append(f'<circle cx="{kx-14}" cy="318" r="4.5" fill="#111"/><circle cx="{kx+14}" cy="318" r="4.5" fill="#111"/>')
    o.append(f'<path d="M{kx-24} 338 Q{kx-12} 326 {kx} 336 Q{kx+12} 326 {kx+24} 338 Q{kx+10} 346 {kx} 340 Q{kx-10} 346 {kx-24} 338 Z" fill="#111"/>')
    o.append(f'<path d="M{kx-10} 350 Q{kx} 358 {kx+10} 350" fill="none" {T}/>')
    # glass counter
    o.append(f'<rect x="190" y="505" width="300" height="205" fill="#d9f0ff" {S}/>')
    o.append(f'<rect x="178" y="490" width="324" height="24" rx="6" fill="#8b5a2b" {S}/>')
    o.append(f'<line x1="190" y1="612" x2="490" y2="612" {T}/>')
    # upper shelf: cupcakes
    for x, c in ((228, "#ff8fab"), (290, "#fff3b0"), (352, "#b8f2e6")):
        o.append(f'<path d="M{x-20} 580 L{x+20} 580 L{x+14} 609 L{x-14} 609 Z" fill="#e76f51" {T}/>')
        o.append(f'<path d="M{x-25} 580 Q{x-22} 556 {x} 546 Q{x+22} 556 {x+25} 580 Z" fill="{c}" {T}/>')
    o.append(f'<path d="M396 609 L396 580 Q434 552 472 580 L472 609 Z" fill="#d99a4e" {T}/>')  # bread loaf
    for x in (416, 434, 452):
        o.append(f'<line x1="{x-5}" y1="576" x2="{x+5}" y2="590" {T}/>')
    # lower shelf: plum cake + price tag
    o.append(f'<rect x="212" y="652" width="112" height="52" rx="8" fill="#6b3e1f" {T}/>')
    o.append(f'<path d="M208 660 Q208 636 268 636 Q328 636 328 660 Q318 676 304 662 Q290 680 274 662 Q258 680 242 662 Q222 678 208 660 Z" fill="#fff" {T}/>')
    o.append(f'<rect x="350" y="640" width="126" height="54" rx="8" fill="#ffe14d" {T}/>')
    o.append(f'<text x="413" y="680" font-size="36" {FONT}>₹{"350" if "price" in ch else "250"}</text>')
    # big cake on the counter
    o.append(f'<rect x="196" y="438" width="96" height="50" rx="6" fill="#ff8fab" {S}/>')
    o.append(f'<path d="M196 452 q12 20 24 0 q12 20 24 0 q12 20 24 0 q12 20 24 0" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<rect x="212" y="396" width="64" height="42" rx="6" fill="#fff3b0" {S}/>')
    if "cherry" not in ch:
        o.append(f'<circle cx="244" cy="380" r="14" fill="#e63946" {T}/>')
        o.append('<path d="M244 366 q4 -14 14 -18" fill="none" stroke="#2d8a4e" stroke-width="5" stroke-linecap="round"/>')
    # girl customer in front (left), pointing at the counter
    gx = 120
    o.append(f'<line x1="{gx-14}" y1="800" x2="{gx-16}" y2="862" {S}/><line x1="{gx+14}" y1="800" x2="{gx+16}" y2="862" {S}/>')
    o.append(f'<path d="M{gx-16} 862 l-20 0 M{gx+16} 862 l20 0" {S}/>')
    o.append(f'<path d="M{gx-28} 706 L{gx+28} 706 L{gx+54} 808 L{gx-54} 808 Z" fill="#7b2cbf" {S}/>')
    o.append(f'<path d="M{gx+26} 722 L{gx+84} 690" fill="none" {S}/><path d="M{gx-26} 722 L{gx-64} 770" fill="none" {S}/>')
    o.append(f'<circle cx="{gx-46}" cy="668" r="15" fill="#222" {T}/><circle cx="{gx+46}" cy="668" r="15" fill="#222" {T}/>')
    o.append(f'<circle cx="{gx}" cy="668" r="38" fill="#ffd7b0" {S}/>')
    o.append(f'<path d="M{gx-38} 664 Q{gx-36} 628 {gx} 628 Q{gx+36} 628 {gx+38} 664 Q{gx} 640 {gx-38} 664 Z" fill="#222" {T}/>')
    o.append(f'<circle cx="{gx-12}" cy="672" r="4.5" fill="#111"/><circle cx="{gx+12}" cy="672" r="4.5" fill="#111"/>')
    o.append(f'<path d="M{gx-12} 684 Q{gx} 698 {gx+12} 684 Z" fill="#111"/>')
    # gifts on the floor
    if "candy" in ch:  # candy cane leaning out of the green box
        d = 'M262 800 L262 744 Q262 724 280 724 Q298 724 298 744'
        o.append(f'<path d="{d}" fill="none" stroke="#111" stroke-width="20" stroke-linecap="round"/>')
        o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')
        o.append(f'<path d="{d}" fill="none" stroke="#e63946" stroke-width="12" stroke-dasharray="10 12"/>')
    o += gift(236, 786, 104, 80, "#52b788", "#ffd60a")
    o += gift(372, 760, 92, 106, "#e63946", "#fff")
    o.append('</svg>')
    return "\n".join(o)

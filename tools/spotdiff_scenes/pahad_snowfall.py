"""Spot-the-difference scene: snowfall masti at a hill station (winter carnival season). draw(changes) -> SVG 500x900.
Picture A = draw(set()), picture B = draw(set(DIFFS)). Each key in DIFFS is one deliberate change."""

SCENE = "Pahadon mein snowfall"
# key -> Hinglish answer line (top to bottom)
DIFFS = {
    "tree": "Daayin taraf ka pine tree bada (lamba) ho gaya",
    "window": "Ghar ki khidki chaukor se gol ho gayi",
    "bird": "Chhat pe ek chidiya aa gayi",
    "buttons": "Snowman ke 3 ki jagah 2 button",
    "scarf": "Bachche ka scarf laal se neela ho gaya",
}

S = 'stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
T = 'stroke="#111" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def pine(x, base, h, w):
    """Simple 3-layer pine tree with snow caps; base = y of trunk bottom."""
    o = [f'<rect x="{x-9}" y="{base-34}" width="18" height="34" fill="#8b5a2b" {T}/>']
    top = base - 34 - h
    for k in range(3):
        y0 = top + k * h * 0.28
        y1 = y0 + h * 0.46
        ww = w * (0.55 + 0.22 * k)
        o.append(f'<path d="M{x} {y0:.1f} L{x+ww/2:.1f} {y1:.1f} L{x-ww/2:.1f} {y1:.1f} Z" fill="#2d8a4e" {T}/>')
        o.append(f'<path d="M{x} {y0:.1f} L{x+ww*0.16:.1f} {y0+h*0.12:.1f} L{x-ww*0.16:.1f} {y0+h*0.12:.1f} Z" fill="#fff" {T}/>')
    return o


def draw(ch=frozenset()):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 900" width="500" height="900">',
         '<rect width="500" height="900" fill="#a8d8ff"/>']
    # sun + clouds
    o.append(f'<circle cx="400" cy="80" r="38" fill="#ffd60a" {S}/>')
    o.append(f'<path d="M60 110 q0 -30 30 -30 q10 -24 40 -14 q30 -6 34 24 q24 4 20 20 Z" fill="#fff" {T}/>')
    # snowy mountains
    o.append(f'<path d="M-20 360 L110 170 L210 300 L300 150 L520 360 Z" fill="#7a9cc6" {S}/>')
    o.append(f'<path d="M110 170 L140 214 L122 206 L108 222 L92 204 L80 214 Z" fill="#fff" {T}/>')
    o.append(f'<path d="M300 150 L340 205 L318 196 L300 214 L282 198 L262 205 Z" fill="#fff" {T}/>')
    # snow ground
    o.append(f'<path d="M-20 360 Q120 330 250 352 Q380 372 520 340 L520 920 L-20 920 Z" fill="#f4f9ff" {S}/>')
    # pine trees (left normal, right one changes size)
    o += pine(55, 450, 150, 90)
    rh = 200 if "tree" in ch else 150
    o += pine(450, 450, rh, 90)
    # little cottage
    o.append(f'<rect x="150" y="330" width="170" height="120" fill="#ef8354" {S}/>')
    o.append(f'<path d="M132 336 L235 262 L338 336 Z" fill="#9c2f2f" {S}/>')
    o.append(f'<path d="M140 330 Q235 250 330 330 L320 340 Q235 270 150 340 Z" fill="#fff" {T}/>')
    o.append(f'<rect x="270" y="270" width="26" height="44" fill="#6d6875" {T}/>')
    o.append('<path d="M283 262 q-12 -16 0 -30 q12 -14 0 -30" fill="none" stroke="#9aa" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<rect x="168" y="378" width="40" height="72" rx="4" fill="#6b3e1f" {T}/>')
    if "window" in ch:
        o.append(f'<circle cx="272" cy="380" r="27" fill="#ffe8a3" {T}/>')
        o.append('<line x1="272" y1="353" x2="272" y2="407" stroke="#111" stroke-width="4"/>')
        o.append('<line x1="245" y1="380" x2="299" y2="380" stroke="#111" stroke-width="4"/>')
    else:
        o.append(f'<rect x="246" y="355" width="52" height="50" fill="#ffe8a3" {T}/>')
        o.append('<line x1="272" y1="355" x2="272" y2="405" stroke="#111" stroke-width="4"/>')
        o.append('<line x1="246" y1="380" x2="298" y2="380" stroke="#111" stroke-width="4"/>')
    if "bird" in ch:  # small red bird sitting on the left roof slope
        o.append(f'<ellipse cx="180" cy="296" rx="16" ry="12" fill="#e63946" {T}/>')
        o.append(f'<circle cx="166" cy="286" r="8" fill="#e63946" {T}/>')
        o.append('<path d="M158 285 l-8 3 l8 2 Z" fill="#ffb703" stroke="#111" stroke-width="2"/>')
        o.append('<circle cx="165" cy="284" r="2" fill="#111"/>')
        o.append(f'<path d="M195 294 l12 -6 l-3 12 Z" fill="#e63946" {T}/>')
    # snowman (left)
    sx = 110
    o.append(f'<circle cx="{sx}" cy="690" r="68" fill="#fff" {S}/>')
    o.append(f'<circle cx="{sx}" cy="590" r="48" fill="#fff" {S}/>')
    o.append(f'<circle cx="{sx}" cy="515" r="36" fill="#fff" {S}/>')
    o.append(f'<rect x="{sx-30}" y="470" width="60" height="12" fill="#222" {T}/>')
    o.append(f'<rect x="{sx-20}" y="440" width="40" height="34" fill="#222" {T}/>')
    o.append(f'<circle cx="{sx-12}" cy="510" r="4.5" fill="#111"/><circle cx="{sx+12}" cy="510" r="4.5" fill="#111"/>')
    o.append(f'<path d="M{sx} 518 L{sx+30} 526 L{sx} 528 Z" fill="#fb8500" {T}/>')
    o.append(f'<path d="M{sx-14} 536 Q{sx} 544 {sx+14} 536" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<line x1="{sx-44}" y1="580" x2="{sx-96}" y2="548" stroke="#6b3e1f" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<line x1="{sx+44}" y1="580" x2="{sx+96}" y2="548" stroke="#6b3e1f" stroke-width="7" stroke-linecap="round"/>')
    btn = [565, 600, 635] if "buttons" not in ch else [565, 600]
    for y in btn:
        o.append(f'<circle cx="{sx}" cy="{y}" r="14" fill="#111"/>')
    # kid (right) with woolly cap and scarf, holding a snowball
    kx = 360
    o.append(f'<line x1="{kx-14}" y1="740" x2="{kx-18}" y2="840" {S}/><line x1="{kx+14}" y1="740" x2="{kx+18}" y2="840" {S}/>')
    o.append(f'<path d="M{kx-18} 840 l-22 0 M{kx+18} 840 l22 0" {S}/>')
    o.append(f'<path d="M{kx-40} 625 L{kx+40} 625 L{kx+48} 745 L{kx-48} 745 Z" fill="#7b2cbf" {S}/>')
    o.append(f'<line x1="{kx-36}" y1="640" x2="{kx-80}" y2="690" {S}/>')
    o.append(f'<line x1="{kx+36}" y1="640" x2="{kx+78}" y2="590" {S}/>')
    o.append(f'<circle cx="{kx+84}" cy="578" r="16" fill="#fff" {T}/>')
    sc = "#2f6fdb" if "scarf" in ch else "#e63946"
    o.append(f'<path d="M{kx-38} 612 Q{kx} 632 {kx+38} 612 L{kx+38} 632 Q{kx} 652 {kx-38} 632 Z" fill="{sc}" {S}/>')
    o.append(f'<path d="M{kx+14} 630 L{kx+20} 690 L{kx+38} 688 L{kx+32} 628 Z" fill="{sc}" {S}/>')
    o.append(f'<circle cx="{kx}" cy="575" r="38" fill="#ffd7b0" {S}/>')
    o.append(f'<path d="M{kx-40} 566 Q{kx-40} 518 {kx} 518 Q{kx+40} 518 {kx+40} 566 Z" fill="#ffb703" {S}/>')
    o.append(f'<rect x="{kx-42}" y="558" width="84" height="14" rx="6" fill="#fff" {T}/>')
    o.append(f'<circle cx="{kx}" cy="510" r="11" fill="#fff" {T}/>')
    o.append(f'<circle cx="{kx-12}" cy="584" r="4.5" fill="#111"/><circle cx="{kx+12}" cy="584" r="4.5" fill="#111"/>')
    o.append(f'<path d="M{kx-12} 596 Q{kx} 608 {kx+12} 596 Z" fill="#111"/>')
    # sled at the bottom centre
    o.append(f'<rect x="170" y="790" width="120" height="26" rx="8" fill="#e76f51" {S}/>')
    o.append(f'<path d="M160 832 L300 832 Q318 832 316 816" fill="none" {S}/>')
    o.append(f'<line x1="190" y1="816" x2="190" y2="832" {T}/><line x1="270" y1="816" x2="270" y2="832" {T}/>')
    # falling snowflakes (fixed positions, same in A and B)
    for x, y in [(40, 40), (180, 60), (250, 120), (330, 40), (470, 150), (30, 240), (200, 200), (420, 250),
                 (240, 500), (470, 520), (20, 820), (470, 880), (240, 690), (400, 450)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="#9bb" stroke-width="2"/>')
    o.append('</svg>')
    return "\n".join(o)

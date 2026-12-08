"""Spot-the-difference scene: winter vacation train safar (sleeper compartment). draw(changes) -> SVG 500x900.
Picture A = draw(set()), picture B = draw(set(DIFFS)). Each key in DIFFS is one deliberate change."""

SCENE = "Winter vacation train safar"
# key -> Hinglish answer line (top to bottom)
DIFFS = {
    "berth": "Berth number 32 se 23 ho gaya",
    "bars": "Khidki mein 5 ki jagah 4 salakhein (bars)",
    "cup": "Table pe chai ka ek cup gayab hai",
    "muffler": "Uncle ka muffler laal se hara ho gaya",
    "pompom": "Bachche ki topi pe pom-pom aa gaya",
}

S = 'stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
T = 'stroke="#111" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def draw(ch=frozenset()):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 900" width="500" height="900">',
         '<rect width="500" height="900" fill="#bfe3c8"/>']
    # ceiling strip + fan
    o.append(f'<rect x="-10" y="-10" width="520" height="40" fill="#8ecfa6" {S}/>')
    o.append(f'<line x1="250" y1="30" x2="250" y2="58" {S}/>')
    o.append(f'<ellipse cx="200" cy="66" rx="44" ry="9" fill="#9aa7b5" {T}/>')
    o.append(f'<ellipse cx="300" cy="66" rx="44" ry="9" fill="#9aa7b5" {T}/>')
    o.append(f'<circle cx="250" cy="66" r="15" fill="#d9dee4" {T}/>')
    # berth number plate (top right)
    o.append(f'<rect x="395" y="48" width="86" height="56" rx="8" fill="#ffd166" {S}/>')
    num = "23" if "berth" in ch else "32"
    o.append(f'<text x="438" y="91" font-family="Arial,sans-serif" font-size="40" font-weight="900" fill="#111" text-anchor="middle">{num}</text>')
    # window with winter landscape
    o.append('<clipPath id="win"><rect x="110" y="120" width="280" height="210" rx="14"/></clipPath>')
    o.append('<g clip-path="url(#win)">')
    o.append('<rect x="100" y="110" width="300" height="230" fill="#a8d8ff"/>')
    o.append('<circle cx="330" cy="170" r="26" fill="#ffe066" stroke="#111" stroke-width="4"/>')
    o.append('<path d="M90 300 L170 200 L230 270 L290 190 L400 300 Z" fill="#6c9a8b" stroke="#111" stroke-width="4"/>')
    o.append('<path d="M150 225 L170 200 L190 225 L178 220 L170 228 L160 220 Z" fill="#fff" stroke="#111" stroke-width="3"/>')
    o.append('<path d="M270 215 L290 190 L310 215 L298 210 L290 218 L280 210 Z" fill="#fff" stroke="#111" stroke-width="3"/>')
    o.append('<rect x="100" y="290" width="300" height="50" fill="#95d5b2" stroke="#111" stroke-width="4"/>')
    o.append('</g>')
    nb = 4 if "bars" in ch else 5
    for k in range(nb):
        x = 110 + 280 * (k + 1) / (nb + 1)
        o.append(f'<line x1="{x:.1f}" y1="120" x2="{x:.1f}" y2="330" stroke="#555" stroke-width="7"/>')
    o.append(f'<rect x="110" y="120" width="280" height="210" rx="14" fill="none" {S}/>')
    o.append(f'<rect x="96" y="330" width="308" height="16" rx="6" fill="#8b5a2b" {S}/>')
    # folding table with chai cups
    o.append(f'<rect x="170" y="410" width="160" height="18" rx="5" fill="#c97b3d" {S}/>')
    o.append(f'<line x1="250" y1="428" x2="250" y2="470" {S}/>')
    cups = [190, 233, 276]
    if "cup" in ch:
        cups.remove(233)
    for x in cups:
        o.append(f'<path d="M{x} 372 L{x+30} 372 L{x+26} 408 L{x+4} 408 Z" fill="#fff" {T}/>')
        o.append(f'<rect x="{x+3}" y="376" width="24" height="10" fill="#c68642"/>')
        o.append(f'<path d="M{x+8} 364 q-4 -8 0 -16 M{x+20} 364 q-4 -8 0 -16" fill="none" stroke="#888" stroke-width="3" stroke-linecap="round"/>')
    # seat (lower berth) with backrest
    o.append(f'<rect x="-10" y="470" width="300" height="100" rx="10" fill="#2f6fb5" {S}/>')
    o.append(f'<rect x="-10" y="560" width="320" height="50" rx="10" fill="#3d85d6" {S}/>')
    o.append(f'<rect x="20" y="610" width="20" height="150" fill="#777" {T}/><rect x="260" y="610" width="20" height="150" fill="#777" {T}/>')
    # floor
    o.append(f'<rect x="-10" y="760" width="520" height="150" fill="#9e9e9e" {S}/>')
    for x in (60, 180, 300, 420):
        o.append(f'<line x1="{x}" y1="770" x2="{x-30}" y2="900" stroke="#7d7d7d" stroke-width="4"/>')
    # uncle sitting on seat (left)
    ux = 110
    o.append(f'<path d="M{ux-48} 490 L{ux+48} 490 L{ux+58} 575 L{ux-58} 575 Z" fill="#8d6e63" {S}/>')
    o.append(f'<path d="M{ux-40} 575 L{ux+60} 575 L{ux+60} 600 L{ux-40} 600 Z" fill="#455a64" {S}/>')
    o.append(f'<line x1="{ux+40}" y1="598" x2="{ux+45}" y2="750" {S}/><line x1="{ux+10}" y1="598" x2="{ux+12}" y2="750" {S}/>')
    o.append(f'<path d="M{ux+45} 750 l24 0 M{ux+12} 750 l24 0" {S}/>')
    o.append(f'<path d="M{ux+44} 505 L{ux+80} 470 L{ux+92} 440" fill="none" {S}/>')
    o.append(f'<circle cx="{ux+94}" cy="434" r="10" fill="#ffd7b0" {T}/>')
    mc = "#2a9d55" if "muffler" in ch else "#e63946"
    o.append(f'<path d="M{ux-42} 478 Q{ux} 500 {ux+42} 478 L{ux+42} 496 Q{ux} 518 {ux-42} 496 Z" fill="{mc}" {S}/>')
    o.append(f'<path d="M{ux-26} 496 L{ux-30} 560 L{ux-10} 560 L{ux-8} 504 Z" fill="{mc}" {S}/>')
    o.append(f'<circle cx="{ux}" cy="434" r="42" fill="#ffd7b0" {S}/>')
    o.append(f'<path d="M{ux-42} 426 Q{ux-42} 386 {ux} 386 Q{ux+42} 386 {ux+42} 426 Q{ux+20} 410 {ux} 412 Q{ux-20} 410 {ux-42} 426 Z" fill="#555"/>')
    o.append(f'<circle cx="{ux-14}" cy="436" r="4.5" fill="#111"/><circle cx="{ux+14}" cy="436" r="4.5" fill="#111"/>')
    o.append(f'<path d="M{ux-18} 450 q9 -6 18 0 q9 -6 18 0" fill="none" stroke="#111" stroke-width="4"/>')
    o.append(f'<path d="M{ux-12} 460 Q{ux} 470 {ux+12} 460" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>')
    # suitcase on floor
    o.append(f'<rect x="230" y="770" width="100" height="80" rx="10" fill="#ff9f1c" {S}/>')
    o.append(f'<path d="M262 770 L262 752 L298 752 L298 770" fill="none" {S}/>')
    o.append(f'<line x1="245" y1="810" x2="315" y2="810" stroke="#111" stroke-width="4"/>')
    # kid standing (right) with woolly cap
    kx = 410
    o.append(f'<line x1="{kx-12}" y1="740" x2="{kx-16}" y2="850" {S}/><line x1="{kx+12}" y1="740" x2="{kx+16}" y2="850" {S}/>')
    o.append(f'<path d="M{kx-34} 650 L{kx+34} 650 L{kx+40} 745 L{kx-40} 745 Z" fill="#f4a261" {S}/>')
    o.append(f'<line x1="{kx-38}" y1="700" x2="{kx+38}" y2="700" stroke="#fff" stroke-width="8"/>')
    o.append(f'<line x1="{kx-30}" y1="662" x2="{kx-62}" y2="620" {S}/><line x1="{kx+30}" y1="662" x2="{kx+62}" y2="700" {S}/>')
    o.append(f'<circle cx="{kx}" cy="614" r="34" fill="#ffd7b0" {S}/>')
    o.append(f'<path d="M{kx-36} 606 Q{kx-36} 562 {kx} 562 Q{kx+36} 562 {kx+36} 606 Z" fill="#4361ee" {S}/>')
    o.append(f'<rect x="{kx-38}" y="598" width="76" height="14" rx="6" fill="#fff" {T}/>')
    if "pompom" in ch:
        o.append(f'<circle cx="{kx}" cy="552" r="13" fill="#ffd60a" {T}/>')
    o.append(f'<circle cx="{kx-11}" cy="624" r="4" fill="#111"/><circle cx="{kx+11}" cy="624" r="4" fill="#111"/>')
    o.append(f'<ellipse cx="{kx}" cy="638" rx="8" ry="6" fill="#111"/>')
    o.append('</svg>')
    return "\n".join(o)

"""Spot-the-difference scene: New Year's Eve party on the rooftop (chhat). draw(changes) -> SVG 500x900.
Picture A = draw(set()), picture B = draw(set(DIFFS)). Each key in DIFFS is one deliberate change."""
import math

SCENE = "New Year party chhat pe"
# key -> Hinglish answer line (top to bottom)
DIFFS = {
    "firework": "Left wala pataakha yellow se green ho gaya",
    "cat": "Chhat ki deewar pe ek billi aa gayi",
    "hat": "Uncle ki party cap pe stripes ki jagah dots",
    "balloon": "Bachche ka gol balloon dil (heart) ban gaya",
    "samosa": "Plate se ek samosa gayab",
}

S = 'stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
T = 'stroke="#111" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
FONT = 'font-family="Comic Sans MS,Segoe UI,Arial,sans-serif" font-weight="900" text-anchor="middle"'


def burst(cx, cy, r, col):
    o = []
    for i in range(12):
        a = math.pi * i / 6
        c, s = math.cos(a), math.sin(a)
        o.append(f'<line x1="{cx+c*r*.3:.1f}" y1="{cy+s*r*.3:.1f}" x2="{cx+c*r*.78:.1f}" y2="{cy+s*r*.78:.1f}" '
                 f'stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
        o.append(f'<circle cx="{cx+c*r:.1f}" cy="{cy+s*r:.1f}" r="5" fill="{col}"/>')
    return o


def face(x, y, r, skin):
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{skin}" {S}/>',
            f'<circle cx="{x-13}" cy="{y-2}" r="4.5" fill="#111"/><circle cx="{x+13}" cy="{y-2}" r="4.5" fill="#111"/>']


def draw(ch=frozenset()):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 900" width="500" height="900">',
         '<rect width="500" height="900" fill="#27348b"/>']
    for x, y in [(110, 40), (190, 200), (300, 190), (460, 90), (30, 170), (250, 300), (340, 330), (470, 300), (180, 330)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>')
    # fireworks
    o += burst(98, 262, 68, "#52e07c" if "firework" in ch else "#ffd60a")
    o += burst(392, 244, 72, "#ff6fa3")
    # skyline
    for x, y, w, c in [(-10, 385, 90, "#5b6bd6"), (80, 425, 80, "#7583e6"), (160, 370, 84, "#5b6bd6"), (244, 415, 76, "#7583e6"), (320, 390, 200, "#5b6bd6")]:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="150" fill="{c}" {T}/>')
        for i in range(int(w // 34)):
            o.append(f'<rect x="{x+15+i*30}" y="{y+16}" width="14" height="18" fill="#ffe89a"/>')
    # water tank on the right
    o.append(f'<path d="M398 350 L482 350 L486 492 L394 492 Z" fill="#333a48" {S}/>')
    o.append(f'<rect x="418" y="330" width="44" height="20" rx="5" fill="#333a48" {S}/>')
    for y in (385, 420, 455):
        o.append(f'<line x1="400" y1="{y}" x2="480" y2="{y}" stroke="#7a8499" stroke-width="5"/>')
    # rooftop wall and floor
    o.append(f'<rect x="-10" y="490" width="520" height="150" fill="#f4a261" {S}/>')
    o.append(f'<rect x="-10" y="478" width="520" height="26" fill="#ffd0a1" {S}/>')
    for x, y in [(20, 540), (190, 530), (310, 545), (450, 530), (190, 590), (330, 600)]:
        o.append(f'<path d="M{x} {y} h34" stroke="#c9743a" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<rect x="-10" y="634" width="520" height="280" fill="#e9d8c0" {S}/>')
    for y in (710, 800):
        o.append(f'<line x1="0" y1="{y}" x2="500" y2="{y}" stroke="#cdb795" stroke-width="4"/>')
    # banner
    o.append(f'<path d="M-10 70 L60 104 M510 70 L440 104" fill="none" {T}/>')
    o.append(f'<rect x="58" y="78" width="384" height="84" rx="12" fill="#e63946" {S}/>')
    o.append(f'<text x="250" y="114" font-size="31" fill="#fff" {FONT}>HAPPY NEW YEAR</text>')
    o.append(f'<text x="250" y="152" font-size="36" fill="#ffd60a" {FONT}>2027</text>')
    # cat on the wall
    if "cat" in ch:
        o.append('<path d="M356 470 q26 0 20 -30" fill="none" stroke="#111" stroke-width="15" stroke-linecap="round"/>')
        o.append('<path d="M356 470 q26 0 20 -30" fill="none" stroke="#ff9f1c" stroke-width="7" stroke-linecap="round"/>')
        o.append(f'<path d="M318 478 Q318 428 340 428 Q362 428 362 478 Z" fill="#ff9f1c" {T}/>')
        o.append(f'<path d="M318 418 L316 390 L330 400 L348 400 L362 390 L360 418 Q356 438 339 438 Q322 438 318 418 Z" fill="#ff9f1c" {T}/>')
        o.append('<circle cx="331" cy="415" r="3.5" fill="#111"/><circle cx="347" cy="415" r="3.5" fill="#111"/>')
        o.append('<path d="M334 425 q5 5 10 0" fill="none" stroke="#111" stroke-width="3" stroke-linecap="round"/>')
    # speaker
    o.append(f'<rect x="312" y="556" width="76" height="124" rx="8" fill="#444" {S}/>')
    o.append(f'<circle cx="350" cy="586" r="14" fill="#bbb" {T}/><circle cx="350" cy="638" r="26" fill="#bbb" {T}/><circle cx="350" cy="638" r="9" fill="#111"/>')
    # uncle, dancing
    x = 105
    o.append(f'<path d="M{x-15} 690 L{x-20} 765 l-18 0 M{x+15} 690 L{x+20} 765 l18 0" fill="none" {S}/>')
    o.append(f'<path d="M{x-34} 582 L{x-74} 540 L{x-72} 500 M{x+34} 582 L{x+66} 545 L{x+62} 508" fill="none" {S}/>')
    o.append(f'<path d="M{x-36} 572 L{x+36} 572 L{x+42} 696 L{x-42} 696 Z" fill="#2a9d8f" {S}/>')
    o.append(f'<path d="M{x} 574 L{x} 694" {T}/>')
    o += face(x, 528, 42, "#e8b48a")
    o.append(f'<path d="M{x-22} 544 Q{x-10} 532 {x} 541 Q{x+10} 532 {x+22} 544 Q{x+8} 550 {x} 545 Q{x-8} 550 {x-22} 544 Z" fill="#111"/>')
    o.append(f'<path d="M{x-9} 555 Q{x} 562 {x+9} 555" fill="none" {T}/>')
    o.append(f'<path d="M{x-32} 494 L{x} 404 L{x+32} 494 Q{x} 506 {x-32} 494 Z" fill="#fff" {S}/>')
    if "hat" in ch:
        for dx, y in ((0, 442), (-11, 464), (12, 468), (-17, 488), (3, 489), (21, 488)):
            o.append(f'<circle cx="{x+dx}" cy="{y}" r="6" fill="#d6246e"/>')
    else:
        for y, h in ((440, 11), (460, 18), (480, 24)):
            o.append(f'<line x1="{x-h+3}" y1="{y}" x2="{x+h-3}" y2="{y}" stroke="#d6246e" stroke-width="10"/>')
    o.append(f'<circle cx="{x}" cy="402" r="11" fill="#ffd60a" {T}/>')
    # aunty in a saree with a sparkler
    x = 235
    o.append(f'<path d="M{x+30} 590 L{x+62} 560 L{x+60} 528 M{x-30} 590 L{x-52} 640" fill="none" {S}/>')
    o.append(f'<path d="M{x+60} 526 L{x+62} 486" fill="none" {T}/>')
    for i in range(8):
        a = math.pi * i / 4
        o.append(f'<line x1="{x+62}" y1="474" x2="{x+62+19*math.cos(a):.1f}" y2="{474+19*math.sin(a):.1f}" stroke="#ffd60a" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<path d="M{x-30} 580 L{x+30} 580 L{x+52} 768 L{x-52} 768 Z" fill="#9b5de5" {S}/>')
    o.append(f'<path d="M{x+28} 582 L{x-38} 690 L{x-42} 730 L{x+36} 620 Z" fill="#ffd60a" {T}/>')
    o.append(f'<circle cx="{x-34}" cy="516" r="18" fill="#222" {T}/>')
    o += face(x, 538, 40, "#ffd7b0")
    o.append(f'<path d="M{x-40} 532 Q{x-36} 496 {x} 496 Q{x+36} 496 {x+40} 532 Q{x+10} 514 {x} 508 Q{x-10} 514 {x-40} 532 Z" fill="#222" {T}/>')
    o.append(f'<circle cx="{x}" cy="526" r="4" fill="#e63946"/><path d="M{x-13} 552 Q{x} 568 {x+13} 552 Z" fill="#111"/>')
    # kid with a balloon (front right)
    x = 385
    o.append(f'<path d="M438 632 Q446 690 {x+48} 742" fill="none" {T}/>')
    if "balloon" in ch:
        o.append(f'<path d="M438 632 C408 606 394 588 396 564 C399 540 430 538 438 560 C446 538 477 540 480 564 C482 588 468 606 438 632 Z" fill="#ff4d6d" {S}/>')
    else:
        o.append(f'<ellipse cx="438" cy="588" rx="38" ry="44" fill="#ff4d6d" {S}/>')
    o.append(f'<path d="M{x-12} 824 L{x-14} 872 l-16 0 M{x+12} 824 L{x+14} 872 l16 0" fill="none" {S}/>')
    o.append(f'<path d="M{x+26} 772 L{x+48} 742 M{x-26} 772 L{x-50} 800" fill="none" {S}/>')
    o.append(f'<path d="M{x-28} 758 L{x+28} 758 L{x+32} 830 L{x-32} 830 Z" fill="#3a86ff" {S}/>')
    o += face(x, 722, 36, "#e8b48a")
    o.append(f'<path d="M{x-36} 718 Q{x-34} 684 {x} 684 Q{x+34} 684 {x+36} 718 L{x+18} 702 L{x+4} 710 L{x-12} 700 Z" fill="#222" {T}/>')
    o.append(f'<path d="M{x-12} 734 Q{x} 750 {x+12} 734 Z" fill="#111"/>')
    # snack table (front left)
    o.append(f'<path d="M52 850 L46 910 M286 850 L292 910" {S}/>')
    o.append(f'<rect x="24" y="832" width="290" height="26" rx="8" fill="#8b5a2b" {S}/>')
    o.append(f'<ellipse cx="124" cy="826" rx="88" ry="12" fill="#fff" {T}/>')
    for i, sx in enumerate((74, 124, 174)):
        if i == 2 and "samosa" in ch:
            continue
        o.append(f'<path d="M{sx-25} 822 Q{sx-12} 796 {sx} 778 Q{sx+12} 796 {sx+25} 822 Q{sx} 830 {sx-25} 822 Z" fill="#e9a23b" {T}/>')
    for cx, c in ((240, "#ff7b00"), (284, "#7cc93f")):
        o.append(f'<path d="M{cx-15} 786 L{cx+15} 786 L{cx+11} 830 L{cx-11} 830 Z" fill="{c}" {T}/>')
        o.append(f'<path d="M{cx+2} 786 L{cx+10} 762" {T}/>')
    o.append('</svg>')
    return "\n".join(o)

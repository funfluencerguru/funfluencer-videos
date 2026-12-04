import json
D={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcfgd'}
W,H,G=104,220,20
def stick(x1,y1,x2,y2):
    # head at (x2,y2)
    return (f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#111' stroke-width='22' stroke-linecap='round'/>"
            f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#f2c27b' stroke-width='11' stroke-linecap='round'/>"
            f"<circle cx='{x2}' cy='{y2}' r='12' fill='#e5322d' stroke='#111' stroke-width='5'/>")
def seg(s,x,y):
    w,h=W,H; m=h/2
    P={'a':(x+G,y,x+w-G,y),'b':(x+w,y+G,x+w,y+m-G),'c':(x+w,y+m+G,x+w,y+h-G),'d':(x+G,y+h,x+w-G,y+h),
       'e':(x,y+m+G,x,y+h-G),'f':(x,y+G,x,y+m-G),'g':(x+G,y+m,x+w-G,y+m)}
    return stick(*P[s])
def build(eq):
    x=40; y=40; out=[]
    for c in eq:
        if c.isdigit():
            if c=='1': x-=W-50  # narrow cell for 1
            out+= [seg(s,x,y) for s in D[c]]; x+=W+46+(22 if c=='1' else 0)
        else:
            cx=x+50; cy=y+H/2
            if c in '+-': out.append(stick(cx-48,cy,cx+48,cy))
            if c=='+': out.append(stick(cx,cy+48,cx,cy-48))
            if c=='=': out+= [stick(cx-48,cy-26,cx+48,cy-26),stick(cx-48,cy+26,cx+48,cy+26)]
            x+=100+36
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {x} {H+80}'>"+''.join(out)+"</svg>", x
fig,w=build('6-7=12'); print(w)
m="<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><line x1='18' y1='82' x2='76' y2='24' stroke='#111' stroke-width='20' stroke-linecap='round'/><line x1='18' y1='82' x2='76' y2='24' stroke='#f2c27b' stroke-width='9' stroke-linecap='round'/><circle cx='76' cy='24' r='13' fill='#e5322d' stroke='#111' stroke-width='5'/><path d='M80 4 Q92 12 86 22' fill='none' stroke='#ff8a1f' stroke-width='5' stroke-linecap='round'/></svg>"
spec={"sub":"Sardi aa gayi! 🔥 Sirf 1 tili hilao","rows":[],"last":"{m} Sahi equation = ?","icons":{"m":m},"figure":fig,"figure_h":round(790*(H+80)/w),"cta_y":1095}
json.dump(spec,open('/home/user/funfluencer-videos/tools/puzzle-2026-12-04.json','w'),ensure_ascii=False,indent=1)

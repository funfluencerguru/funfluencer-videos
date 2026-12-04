import itertools,sys
# segments a b c d e f g
D={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcfgd'}
S2D={frozenset(v):k for k,v in D.items()}
OP={'+':'hv','-':'h'}; S2O={frozenset(v):k for k,v in OP.items()}
def parse(eq):
    return [frozenset(D[c]) if c.isdigit() else frozenset(OP[c]) if c in OP else c for c in eq]
def sym(s,i,orig):
    if orig[i] in D: return S2D.get(s)
    return S2O.get(s)
def valid(chars):
    s=''.join(chars); l,r=s.split('=')
    if any(len(t)>1 and t[0]=='0' for t in l.replace('-','+').split('+')+[r]): return False
    try: return eval(l)==eval(r)
    except: return False
def solve(eq):
    orig=list(eq); syms=parse(eq); out=set()
    idx=[i for i,c in enumerate(orig) if c!='=']
    for i in idx:
        for seg in syms[i]:
            rem=syms[i]-{seg}
            for j in idx:
                base=rem if j==i else syms[j]
                allsegs='abcdefg' if orig[j] in D else 'hv'
                for t in allsegs:
                    if t in base: continue
                    new=list(syms); new[i]=rem; new[j]=base|{t}
                    if new==syms: continue
                    chars=[]
                    ok=True
                    for k,c in enumerate(orig):
                        if c=='=': chars.append('='); continue
                        x=sym(new[k],k,orig)
                        if x is None: ok=False;break
                        chars.append(x)
                    if ok and valid(chars): out.add(''.join(chars))
    return out
if __name__=='__main__':
    for e in sys.argv[1:]: print(e, solve(e))

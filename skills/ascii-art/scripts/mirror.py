#!/usr/bin/env python3
M = {'/':'\\','\\':'/','(':')',')':'(','`':"'","'":'`','[':']',']':'[','<':'>','>':'<','{':'}','}':'{','d':'b','b':'d','p':'q','q':'p','J':'L','L':'J'}
def mirror(text):
    lines = text.split('\n'); W = max(len(l) for l in lines)
    out = []
    for l in lines:
        s = ''.join(M.get(c, c) for c in reversed(l.ljust(W)))
        s = s.replace(".'", ",'").replace("`,", "`.")
        out.append(s.rstrip())
    # strip common leading space
    pad = min(len(l)-len(l.lstrip()) for l in out if l.strip())
    return '\n'.join(l[pad:] for l in out)
if __name__ == '__main__':
    import sys; print(mirror(open(sys.argv[1]).read().rstrip('\n')))

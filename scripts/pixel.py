"""Small bitmap lettering and sprites rendered as portable SVG paths."""
from collections import defaultdict
from html import escape

FONT = {
    'A':[14,17,17,31,17,17,17], 'B':[30,17,17,30,17,17,30],
    'C':[15,16,16,16,16,16,15], 'D':[30,17,17,17,17,17,30],
    'E':[31,16,16,30,16,16,31], 'F':[31,16,16,30,16,16,16],
    'G':[15,16,16,23,17,17,15], 'H':[17,17,17,31,17,17,17],
    'I':[7,2,2,2,2,2,7], 'J':[7,1,1,1,1,17,14],
    'K':[17,18,20,24,20,18,17], 'L':[8,8,8,8,8,8,15],
    'M':[17,27,21,21,17,17,17], 'N':[17,25,25,21,19,19,17],
    'O':[14,17,17,17,17,17,14], 'P':[30,17,17,30,16,16,16],
    'Q':[14,17,17,17,21,18,13], 'R':[30,17,17,30,20,18,17],
    'S':[15,16,16,14,1,1,30], 'T':[31,4,4,4,4,4,4],
    'U':[17,17,17,17,17,17,14], 'V':[17,17,17,17,17,10,4],
    'W':[17,17,17,21,21,21,10], 'X':[17,17,10,4,10,17,17],
    'Y':[17,17,10,4,4,4,4], 'Z':[31,1,2,4,8,16,31],
    'a':[0,0,14,1,15,17,15], 'b':[16,16,30,17,17,17,30],
    'c':[0,0,7,8,8,8,7], 'd':[1,1,15,17,17,17,15],
    'e':[0,0,14,17,31,16,14], 'f':[3,4,4,15,4,4,4],
    'g':[0,0,15,17,17,17,15,1,14], 'h':[16,16,30,17,17,17,17],
    'i':[1,0,1,1,1,1,1], 'j':[1,0,1,1,1,1,1,5,2],
    'k':[8,8,9,10,12,10,9], 'l':[2,2,2,2,2,2,1],
    'm':[0,0,26,21,21,21,21], 'n':[0,0,30,17,17,17,17],
    'o':[0,0,14,17,17,17,14], 'p':[0,0,30,17,17,17,30,16,16],
    'q':[0,0,15,17,17,17,15,1,1], 'r':[0,0,11,12,8,8,8],
    's':[0,0,15,16,14,1,30], 't':[4,4,15,4,4,4,3],
    'u':[0,0,17,17,17,17,15], 'v':[0,0,17,17,17,10,4],
    'w':[0,0,17,17,21,21,10], 'x':[0,0,17,10,4,10,17],
    'y':[0,0,17,17,17,17,15,1,14], 'z':[0,0,31,2,4,8,31],
    '0':[14,17,19,21,25,17,14], '1':[2,6,2,2,2,2,7],
    '2':[14,17,1,2,4,8,31], '3':[30,1,1,14,1,1,30],
    '4':[2,6,10,18,31,2,2], '5':[31,16,16,30,1,1,30],
    '6':[14,16,16,30,17,17,14], '7':[31,1,2,4,8,8,8],
    '8':[14,17,17,14,17,17,14], '9':[14,17,17,15,1,1,14],
    '#':[10,10,31,10,31,10,10], '+':[0,0,4,4,31,4,4],
    '.':[0,0,0,0,0,0,1], '-':[0,0,0,7], '/':[1,1,2,4,8,16,16],
    '%':[25,25,2,4,8,19,19], '?':[14,17,1,2,4,0,4],
    '&':[12,18,20,8,21,18,13], ':':[0,0,1,0,0,1],
}


def measure(s):
    return sum(3 if c == ' ' else max(FONT.get(c,FONT['?'])).bit_length()+1 for c in s)-1


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.layers = []

    def rect(self,x,y,w,h,colour):
        if w > 0 and h > 0:
            self.layers.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#{colour}"/>')

    def frame(self,x,y,w,h,c,step=2):
        self.rect(x+step,y,w-2*step,h,c)
        self.rect(x,y+step,w,h-2*step,c)
        if step > 1:
            self.rect(x+1,y+1,w-2,h-2,c)

    def stamp(self,x,y,rows,colors):
        parts = defaultdict(list)
        for j,line in enumerate(rows):
            for i,code in enumerate(line):
                if code in colors:
                    parts[colors[code]].append(f'M{x+i} {y+j}h1v1h-1z')
        for c,p in parts.items():
            self.layers.append(f'<path fill="#{c}" d="{"".join(p)}"/>')

    def text(self,x,y,s,c):
        paths = []
        for char in s:
            if char == ' ':
                x += 3
                continue
            rows = FONT.get(char,FONT['?'])
            w = max(rows).bit_length()
            for j,bits in enumerate(rows):
                for i in range(w):
                    if bits & (1 << (w-i-1)):
                        paths.append(f'M{x+i} {y+j}h1v1h-1z')
            x += w+1
        self.layers.append(f'<path fill="#{c}" d="{"".join(paths)}"/>')

    def svg(self,title,scale=2):
        header = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w*scale}" height="{self.h*scale}" '
                  f'viewBox="0 0 {self.w} {self.h}" shape-rendering="crispEdges" role="img">')
        return '\n'.join([header, f'<title>{escape(title)}</title>', *self.layers, '</svg>', ''])

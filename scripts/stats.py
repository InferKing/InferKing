"""Render the two GitHub Stats Extended feeds with local pixel lettering."""
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import re
from pixel import Canvas, measure

ROOT = Path(__file__).resolve().parents[1]
API = "https://github-stats-extended.vercel.app/api"
FEEDS = (
    API+"?username=InferKing&include_all_commits=true&hide_rank=true&hide=contribs&number_format=long",
    API+"/top-langs?username=InferKing&layout=compact&langs_count=6",
)
FIELDS = ("stars","commits","prs","issues")
LABELS = ("Stars earned","Commits","Pull requests","Issues")
ICONS = [
    [".....a.....","....aaa....","....awa....","aaaaawaaaaa",".awaaaaaaa.","..aaaaaaa..","..aaaaaaa..","..aaa.aaa..",".aa.....aa."],
    ["...aaaaa...","..aa...aa..",".aa.....aa.",".a..aaa..a.","aaaaawaaaaa",".a..aaa..a.",".aa.....aa.","..aa...aa..","...aaaaa..."],
    [".aaa...a...",".awa..aaaa.",".aaa.a.a.a.","..a....a.a.","..a......a.","..a......a.",".aaa....aaa",".awa....awa",".aaa....aaa"],
    ["...aaaaa...","..a.....a..",".a...a...a.",".a...a...a.",".a...a...a.",".a.......a.",".a...a...a.","..a.....a..","...aaaaa..."],
]
HEART = [".aa.aa.","aaaaaaa","aaaaaaa",".aaaaa.","..aaa..","...a..."]
CROWN = [".....a.....","a...aaa...a","aa.aaaaa.aa","aaaaaaaaaaa",".aaaaaaaaa.",".aaaaaaaaa.","...........",".aaaaaaaaa."]
CHART = ["........aaa","........aaa","....aaa.aaa","....aaa.aaa","aaa.aaa.aaa","aaa.aaa.aaa","aaa.aaa.aaa","aaa.aaa.aaa"]


def fetch(url):
    with urlopen(url,timeout=35) as response:
        return ET.fromstring(response.read(500000))


def read_data(stats,langs):
    totals = []
    for key in FIELDS:
        node = stats.find(f".//*[@data-testid='{key}']")
        value = ''.join(node.itertext()).strip() if node is not None else ''
        if not re.fullmatch(r'[0-9][0-9,]{0,9}',value):
            raise ValueError('No numeric value for '+key)
        totals.append(str(int(value.replace(',',''))))
    rows = []
    for item in langs.findall(".//*[@data-testid='lang-name']"):
        line = ''.join(item.itertext()).strip()
        match = re.fullmatch(r'(.{1,64})\s+(\d{1,3}(?:\.\d+)?)%',line)
        if not match:
            raise ValueError('Invalid language row')
        rows.append((match[1].strip(),float(match[2])))
    if not 1 <= len(rows) <= 6 or abs(sum(p for _,p in rows)-100) > 0.15:
        raise ValueError('Missing or incomplete language data')
    return totals,rows


def card(kind,theme,values):
    dark = theme == 'dark'
    bg,edge,stroke,ink,title,track = (
        ("211a3e","9464c3","51336f","fff1fc","ff99cb","49355e") if dark else
        ("fff7fc","b36b9d","e9b9d0","38203d","922957","ebdaed"))
    colors = (["ffcb59","64dafe","fd83c0","af93ff","72e4bb","ff967a"] if dark else
              ["df8a12","168fc0","cd3e82","8053cd","239971","dd593d"])
    c = Canvas(186,108)
    c.frame(0,1,186,107,stroke,3)
    c.frame(0,0,186,106,edge,3)
    c.frame(1,1,184,104,bg,3)
    c.rect(8,22,170,1,stroke)
    activity = kind == 'activity'
    heading = 'GitHub activity' if activity else 'Code by language'
    c.stamp(10,7,CROWN if activity else CHART,{'a':colors[0 if activity else 1]})
    c.text(26,9,heading,stroke)
    c.text(26,8,heading,title)
    for i in range(3):
        c.stamp(150+10*i,9,HEART,{'a':colors[2]})
    if activity:
        for i,(label,count) in enumerate(zip(LABELS,values)):
            y = 32+18*i
            c.stamp(10,y-1,ICONS[i],{'a':colors[i],'w':ink})
            c.text(27,y,label,ink)
            c.text(175-measure(count),y,count,colors[i] if dark else title)
        desc = ', '.join(k+' '+v for k,v in zip(LABELS,values))
    else:
        for i,(label,percent) in enumerate(values):
            y = 30+12*i
            if measure(label)>59:
                while measure(label+'..')>59:
                    label = label[:-1]
                label += '..'
            c.text(10,y,label,ink)
            c.rect(72,y+1,62,5,track)
            length = max(int(percent>0),round(62*percent/100))
            c.rect(72,y+1,length,5,colors[(i+3)%6])
            for x in range(77,134,6):
                c.rect(x,y+1,1,5,bg)
            pct = f'{percent:.2f}%'
            c.text(176-measure(pct),y,pct,ink)
        desc = ', '.join(f'{k} {v:.2f}%' for k,v in values)
    return c.svg(heading+' — '+desc)


def main():
    totals, rows = read_data(*(fetch(url) for url in FEEDS))
    print(dict(zip(LABELS,totals)),rows)
    output = {}
    for name,values in (('activity',totals),('languages',rows)):
        for theme in ('light','dark'):
            svg = card(name,theme,values)
            ET.fromstring(svg)
            output[ROOT/'assets'/f'{name}-{theme}.svg'] = svg
    for path,body in output.items():
        path.write_text(body,encoding='utf-8',newline='\n')


if __name__ == '__main__':
    main()

from pathlib import Path
from pixel import Canvas,measure

ROOT=Path(__file__).resolve().parents[1]/'assets'
sprites={
'Unity':('f0edff','a6abdb','525881',[
'......w.w......','....www.www....','..ww.ww.ww.ww..','..www..w..www..','w..wwwwwwwww..w','www..wwwww..www','wwwww..w..wwwww','ww.wwww.wwww.ww','ww..www.www..ww','ww..www.www..ww','www.www.www.www','..wwwww.wwwww..','....www.www....','......w.w......']),
'C#':('f3ebff','b280ff','7845c7',[
'......aaa......','....aaaaaaa....','..aaaaaaaaaaa..','.aaaawwwaaaaaa.','.aaawaaawaaaaa.','.aawaaaaaawawa.','.aawaaaaawwwww.','.aawaaaaaawawa.','.aawaaaaawwwww.','.aaawaaawawawa.','.aaaawwwaaaaaa.','..bbbbbbbbbbb..','....bbbbbbb....','......bbb......']),
'DOTS':('d4fcff','43ddff','3271e1',[
'...............','.www..aaa..aaa.','.www..aaa..aaa.','.www..aaa..aaa.','...............','...............','.aaa..www..aaa.','.aaa..www..aaa.','.aaa..www..aaa.','...............','...............','.bbb..bbb..www.','.bbb..bbb..www.','.bbb..bbb..www.']),
'ECS':('b6fff3','35e0b3','2181ab',[
'.......w.......','.....wwwww.....','...wwwwwwwww...','.wwwwwwwwwwwww.','...aawwwwwaa...','.aa..aawaa..aa.','...aa..a..aa...','.a...aaaaa...a.','...aa..a..aa...','.bb..aaaaa..bb.','...bb..a..bb...','.....bbbbb.....','.......b.......']),
'GOAP':('fff7db','ffaf4b','f05871',[
'.........aaaaa.','.........awwwa.','.........awwwa.','.........awwwa.','.........aaaaa.','...........b...','...bbbbbbbbb...','...b...........','...b.....ww....','..aaa.....ww...','.aawaa.bbbwww..','.aawaa....ww...','..aaa....ww....']),
'Zenject':('fff5d8','ff9bca','e4528c',[
'..aaaaaaaaaaa..','..awwwwwwwwwa..','..aaaaaaaaaa...','.........aa....','........aa.....','.......aa......','......aa.......','.....aa........','....aa.........','...aa..........','..aaaaaaaaaaa..','.awwwwwwwwwwa..','.bbbbbbbbbbbb..']),
'UniTask':('fff9b2','ffd352','fb922d',[
'.......aaaaaa..','......aaaaaa...','.....awaaaa....','....awaaaa.....','...awaaaa......','..aawaaaaaaaaa.','.aaaaaaaaaaaa..','......aaaaa....','.....aaaaa.....','....aaaa.......','...aab.........','..ab...........','.b.............']),
'Addressables':('fff4ce','f1a95e','ca6038',[
'......www......','....wwwwwww....','..wwwwwwwwwww..','a.wwww..wwwww.b','aaa...ww....bbb','aaaaa..w..bbbbb','aaaaaawwwbbbbbb','aaaaaawwwbbbbbb','aaaaaaawb.bbbbb','aaaaaaaabbbbbbb','..aaaaaabbbbb..','....aaaabbb....','......aab......']),
'Python':('fff7ba','59b9ff','ffcf4f',[
'....aaaaaa.....','...aawaaaaa....','...aaaaaaaa....','.......aaaa....','.aaaaaaaaaa.bb.','aaaaaaa.....bbb','aaaaaa.bbbbbbbb','aaaaa.bbbbbbbbb','aaaaa.bbbbbbbbb','.aaa.bbbbbbbbb.','....bbbb.......','....bbbbbbbb...','....bbbbb.wb...','.....bbbbbb....']),
'Dash':('e4f8ff','48c6fc','9974ff',[
'.wwwwwww.......','.wwwwwww.......','.......a..aaa..','....bb.a..aaa..','....bb.a..aaa..','....bb.a..aaa..','.ww.bb.a..aaa..','.ww.bb.a..aaa..','.ww.bb.a..aaa..','.ww.bb.a..aaa..','.ww.bb.a..aaa..','...............','.bbbbbbbbbbbb..'])
}
groups=[
 ('game','Game development',['Unity','C#','DOTS','ECS','GOAP'],[30,25,29,25,30]),
 ('tools','Unity tools',['Zenject','UniTask','Addressables'],[43,43,72]),
 ('data','Data',['Python','Dash'],[41,32])
]
def draw_group(path,caption,names,widths,dark):
    c=Canvas(sum(widths),57)
    ink = 'f5e6ff' if dark else '3e254c'
    pink = 'ff9dce' if dark else '93285a'
    c.text(1,1,caption,pink)
    x=0
    for name,width in zip(names,widths):
        mid=x+width//2
        w,a,b,rows=sprites[name]
        c.frame(mid-12,16,24,24,'533765' if dark else 'a898bc',3)
        c.frame(mid-12,14,24,24,'8563a8' if dark else '775481',3)
        c.frame(mid-11,15,22,22,'251f41',2)
        c.rect(mid-9,15,18,1,'493462')
        c.stamp(mid-7,19,rows,dict(w=w,a=a,b=b))
        c.text(mid-measure(name)//2,43,name,ink)
        x+=width
    save(path,c,caption+' — '+', '.join(names),dark,2)

def save(name,c,desc,dark,scale):
    path=ROOT/(name+('-dark' if dark else '-light')+'.svg')
    path.write_text(c.svg(desc,scale),encoding='utf-8',newline='\n')

for dark in [True,False]:
    for row in groups:
        draw_group(*row,dark)
    c=Canvas(12+measure('Skills'),11)
    c.stamp(0,1,['...aaa...','..awwaa..','.awaaaaa.','waaaaaaaa','.aababaa.','..abbba..','...aba...','....b....'],dict(a='4ad2ff',w='addfff',b='6764df'))
    c.text(12,2,'Skills','663366' if dark else 'f6afcc')
    c.text(12,1,'Skills','ffd9e8' if dark else '7a2054')
    save('skills',c,'Skills',dark,3)

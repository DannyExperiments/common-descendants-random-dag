"""Render a nine-vertex two-arrow DAG and illustrate the coupled amplitude formula."""
from pathlib import Path
from math import sin,cos,tau
from argparse import ArgumentParser
import json
HERE=Path(__file__).resolve().parent
# x,z,depth-stage coordinates; larger labels always point to smaller labels.
POS=[(0,0,0),(-1,1,.4),(-1.7,2,-.4),(1.4,2,.5),(-2.5,3,.4),(2.5,3,-.4),(0,3,.35),(-1.7,4,.15),(1.7,4,-.15)]
HEADS=[[],[1,1],[1,2],[1,2],[2,3],[2,4],[3,4],[5,7],[6,7]]
def descendants(start):
    seen={start};todo=[start]
    while todo:
        for v in HEADS[todo.pop()-1]:
            if v not in seen: seen.add(v);todo.append(v)
    return seen

def scene(step,theta,font):
    from PIL import Image,ImageDraw,ImageFont
    canvas=Image.new('RGB',(974,474),'#fbfaf6');draw=ImageDraw.Draw(canvas)
    def text(x,y,t,s,col='#233e48'):draw.text((x,y),t,fill=col,font=ImageFont.truetype(font,s))
    text(26,17,'Common descendants of consecutive vertices',33)
    titles=['Start at vertex 8','Start at vertex 9','Follow both starts in the same graph','Count the overlap once']
    text(28,70,titles[step],24,'#087778')
    draw.rounded_rectangle((25,120,561,438),14,fill='#edf2ef')
    aa,bb=descendants(8),descendants(9)
    assert (len(aa),len(bb),len(aa|bb),len(aa&bb))==(7,7,9,5)
    xy=lambda v:(292+72*(POS[v-1][0]*cos(theta)-POS[v-1][2]*sin(theta)),400-58*POS[v-1][1]+8*(POS[v-1][0]*sin(theta)+POS[v-1][2]*cos(theta)))
    def color(i):
        if step==0:return '#0b8888' if i in aa else '#b9c7c2'
        if step==1:return '#b85329' if i in bb else '#b9c7c2'
        if i in aa&bb:return '#5e4888'
        if step==3:return '#a7b6b3'
        return '#0b8888' if i in aa else '#b85329'
    for v,nbs in enumerate(HEADS,1):
        for w in set(nbs):draw.line([xy(v),xy(w)],fill=color(v),width=2)
    for v in range(1,10):
        x,y=xy(v);draw.ellipse((x-13,y-13,x+13,y+13),fill=color(v),outline='#ffffff',width=2)
        draw.text((x,y),str(v),anchor='mm',fill='white',font=ImageFont.truetype(font,17))
    text(587,141,['Teal descendants','Orange descendants','The union','The intersection'][step],24)
    contents=[('7 vertices','1, 2, 3, 4, 5, 7, 8'),('7 vertices','1, 2, 3, 4, 6, 7, 9'),('9 vertices','Shared vertices appear once.'),('7 + 7 − 9 = 5','1, 2, 3, 4, 7')]
    text(587,196,contents[step][0],32,'#5e4888');text(587,258,contents[step][1],19)
    text(587,323,'Every edge points to a smaller label.',17)
    text(587,358,'One line represents the two copies',16);text(587,381,'of the arrow from 2 to 1.',16)
    return canvas
if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--font',required=True);args=parser.parse_args()
    frames=[scene(k//16,.08+.34*sin(tau*k/64),args.font) for k in range(64)]
    frames[0].save(HERE/'guide.gif',save_all=True,append_images=frames[1:],loop=0,duration=100,optimize=True)
    src=(HERE/'viewer-template.html').read_text().replace('__POSITIONS__',json.dumps(POS)).replace('__HEADS__',json.dumps(HEADS))
    (HERE/'explore.html').write_text(src)

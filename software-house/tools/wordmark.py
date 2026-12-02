import sys, base64, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import DecomposingRecordingPen as RecordingPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
f=TTFont('SpaceGrotesk-Bold.ttf'); gs=f.getGlyphSet(); hm=f['hmtx']
# bounds do pingo do i = contorno acima da haste
rp=RecordingPen(gs); gs['i'].draw(rp)
conts=[]; cur=[]
for op,args in rp.value:
    if op=='moveTo': cur=[args[0]]
    elif op in('lineTo','qCurveTo','curveTo'): cur+=list(args)
    elif op in('closePath','endPath'): conts.append(cur)
dot=max(conts,key=lambda c:min(p[1] for p in c))
dx0,dx1=min(p[0] for p in dot),max(p[0] for p in dot); dy0,dy1=min(p[1] for p in dot),max(p[1] for p in dot)
glyphs=['e','l','i','g','dotlessi']
x=0; paths=[]; last_x=0
for g in glyphs:
    sp=SVGPathPen(gs); gs[g].draw(sp)
    paths.append(f'<path transform="translate({x},0)" d="{sp.getCommands()}"/>')
    if g=='dotlessi': last_x=x
    x+=hm[g][0]
W=x
# globo: 1.5x a altura do pingo, centrado na haste, mesma folga do pingo do 1o i
dot_h=dy1-dy0; D=dot_h*1.5
cx=last_x+(70+196)/2; gap=dy0-496
cy=496+gap+D/2
globe=Image.open(sys.argv[1]).convert('RGBA'); gb=io.BytesIO(); globe.save(gb,'PNG')
g64=base64.b64encode(gb.getvalue()).decode()
top=max(714, cy+D/2); bot=-200
pad=0
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-top} {W} {top-bot}" width="{W}" height="{top-bot}">
<g transform="scale(1,-1)" fill="{sys.argv[2]}">{''.join(paths)}</g>
<image href="data:image/png;base64,{g64}" x="{cx-D/2}" y="{-(cy+D/2)}" width="{D}" height="{D}"/></svg>'''
open(sys.argv[3],'w').write(svg); print('W',W,'D',D,'cx',cx,'cy',cy,'dot',dx0,dx1,dy0,dy1)

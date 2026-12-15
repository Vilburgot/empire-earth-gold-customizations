"""Original low-poly ambulance meshes, native CEM 2.0/SST assets and rendered previews."""
from pathlib import Path
import struct,math,json,hashlib
from PIL import Image,ImageDraw
W=Path(__file__).resolve().parents[1];D=W/'assets/ambulance';D.mkdir(exist_ok=True)
COLORS=[(225,229,218),(66,81,64),(31,115,161),(24,26,28),(45,76,91),(170,180,181),(37,42,42),(234,150,47),(245,239,193),(24,68,111),(118,143,154),(231,236,235),(35,127,95),(220,66,54),(89,108,119),(149,164,164)]
def ustr(s):
    raw=s.encode('ascii')+b'\0';return struct.pack('<I',len(raw))+raw
def sst(image):
    image=image.convert('RGBA');width,height=image.size
    header=struct.pack('<BBIII',0,1,1,width,height)
    tga=struct.pack('<BBBHHBHHHHBB',0,0,2,0,0,0,0,0,width,height,32,0x28)
    return header+b'\0'+tga+image.tobytes('raw','BGRA')
def mesh(style,phase,damaged=False):
    triangles=[]
    def tri(a,b,c,color):triangles.append((tuple(a),tuple(b),tuple(c),color))
    def box(x,y,z,sx,sy,sz,color,angle=0):
        pts=[]
        for xx,yy,zz in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
            vx,vy=xx*sx/2,yy*sy/2
            pts.append((x+vx*math.cos(angle)-vy*math.sin(angle),y+vx*math.sin(angle)+vy*math.cos(angle),z+zz*sz/2))
        for a,b,c,d in [(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]:
            tri(pts[a],pts[b],pts[c],color);tri(pts[a],pts[c],pts[d],color)
    def wheel(x,y):
        radius=.137;z=.145;segments=12
        for i in range(segments):
            a=2*math.pi*i/segments;b=2*math.pi*(i+1)/segments
            p=[(x+side*.045,y+math.cos(t)*radius,z+math.sin(t)*radius) for side,t in [(-1,a),(-1,b),(1,b),(1,a)]]
            tri(p[0],p[1],p[2],3);tri(p[0],p[2],p[3],3)
            for side in [-1,1]:
                center=(x+side*.045,y,z);pa=(x+side*.045,y+math.cos(a)*radius,z+math.sin(a)*radius);pb=(x+side*.045,y+math.cos(b)*radius,z+math.sin(b)*radius)
                tri(center,pa,pb,3) if side>0 else tri(center,pb,pa,3)
        # Raised hubs and moving spoke tips make the roll visible in the native vertex animation.
        for side in [-1,1]:
            outer=x+side*.048
            for i in range(4):
                a=phase+math.pi*i/2
                box(outer,y+math.cos(a)*.067,z+math.sin(a)*.067,.007,.032,.032,5)
            box(outer,y,z,.011,.055,.055,5)
    main=0 if style==0 else 11;stripe=1 if style==0 else 2
    box(0,-.04,.18,.58,1.41,.16,6)
    if style==0:
        box(0,-.29,.415,.59,.83,.43,main)
        box(0,-.29,.645,.63,.88,.045,1)
        box(0,.30,.365,.55,.37,.36,main)
        box(0,.59,.255,.51,.30,.20,1)
        box(0,.49,.425,.46,.012,.16,4)
        for x in [-.283,.283]:box(x,.30,.43,.012,.26,.16,4)
        box(0,.755,.24,.38,.018,.12,6)
    else:
        box(0,-.27,.405,.64,.94,.47,main)
        box(0,-.27,.66,.60,.90,.045,10)
        box(0,.37,.375,.61,.40,.40,main)
        box(0,.60,.26,.59,.12,.21,main)
        box(0,.578,.46,.54,.016,.18,4)
        for x in [-.312,.312]:box(x,.37,.46,.012,.26,.17,4)
        box(0,.672,.23,.30,.012,.08,6)
    for x in [-.304,.304] if style==0 else [-.329,.329]:
        box(x,-.27,.35,.009,.82,.045,stripe)
        box(x,-.28,.49,.012,.25,.22,12 if style==0 else 9)
        box(x*1.004,-.28,.49,.016,.14,.045,11)
        box(x*1.004,-.28,.49,.016,.045,.15,11)
        box(x,-.04,.46,.016,.065,.016,5)
        box(x,.47,.48,.045,.05,.035,6)
    # Rear medical compartment and double doors.
    box(0,-.718,.43,.025,.012,.36,5)
    for x in [-.20,.20]:
        box(x,-.724,.22,.075,.015,.055,13)
        box(x,.735 if style==0 else .671,.29,.09,.022,.06,8)
    box(0,-.75,.16,.64,.052,.044,5)
    box(0,.76 if style==0 else .70,.15,.64,.05,.04,5)
    roof=.69
    box(0,.18,roof,.34,.095,.035,6)
    for i,x in enumerate([-.115,.115]):box(x,.18,roof+.025,.11,.085,.045,13 if (i+int(phase*3))%2==0 else 2)
    for x in [-.32,.32]:
        for y in [-.48,.44]:wheel(x,y)
    if damaged:
        triangles=[(tuple((p[0],p[1],p[2]*.65) for p in (a,b,c)),color) for a,b,c,color in triangles]
        triangles=[(*pts,color) for pts,color in triangles]
    return triangles
def write_cem(path,style):
    frames=[mesh(style,0),mesh(style,.25)]
    frames += [mesh(style,2*math.pi*i/12) for i in range(12)]
    frames += [mesh(style,0,True) for _ in range(4)]
    triangles=frames[0];vc=len(triangles)*3;pc=len(triangles)
    out=bytearray(b'SSMF'+struct.pack('<HH7I',2,0,pc,vc,0,1,len(frames),0,1))
    out+=ustr('Scene Root')+struct.pack('<3f',0,0,.3)
    out+=struct.pack('<I',pc)+struct.pack('<%dI'%vc,*range(vc))
    out+=ustr('ambulance')+struct.pack('<5I',0,0,pc,0,vc)+ustr('textures\\nh_ambulance_palette')
    for frame in frames:
        vertices=[]
        for a,b,c,color in frame:
            ab=[b[i]-a[i] for i in range(3)];ac=[c[i]-a[i] for i in range(3)]
            normal=[ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0]]
            length=math.sqrt(sum(x*x for x in normal)) or 1;normal=[x/length for x in normal]
            uv=((color%4+.5)/4,(color//4+.5)/4)
            for point in [a,b,c]:vertices.extend((*point,*normal,*uv))
        coords=[point for a,b,c,_ in frame for point in [a,b,c]]
        bbox=[min(p[i] for p in coords) for i in range(3)]+[max(p[i] for p in coords) for i in range(3)]
        out+=struct.pack('<f',1.1)+struct.pack('<%df'%len(vertices),*vertices)
        out+=struct.pack('<16f',1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1)+struct.pack('<6f',*bbox)
    path.write_bytes(out);return triangles,dict(file=path.name,frames=18,vertices=vc,triangles=pc,bytes=len(out),sha256=hashlib.sha256(out).hexdigest())
def render(triangles,size):
    im=Image.new('RGB',size,(47,65,79));draw=ImageDraw.Draw(im)
    scale=min(size)*.50;cx=size[0]*.5;cy=size[1]*.74
    def project(p):return (cx+(p[0]-.7*p[1])*scale,cy+(.33*p[0]+.48*p[1]-p[2])*scale)
    for a,b,c,color in sorted(triangles,key=lambda q:sum(.7*p[0]+p[1]+.6*p[2] for p in q[:3])):
        normal=(b[0]-a[0],b[1]-a[1],b[2]-a[2]);lighting=.78 if abs(normal[2])>.01 else 1.0
        shade=tuple(int(v*lighting) for v in COLORS[color]);draw.polygon([project(p) for p in [a,b,c]],fill=shade)
    return im
palette=Image.new('RGBA',(64,64));draw=ImageDraw.Draw(palette)
for i,color in enumerate(COLORS):draw.rectangle(((i%4)*16,(i//4)*16,(i%4+1)*16-1,(i//4+1)*16-1),fill=(*color,255))
(D/'nh_ambulance_palette.sst').write_bytes(sst(palette));palette.save(D/'nh_ambulance_palette.png')
report=[]
for style,name in enumerate(['classic','future']):
    triangles,row=write_cem(D/f'nh_ambulance_{name}.cem',style)
    render(triangles,(512,384)).save(D/f'ambulance-{name}-preview.png')
    icon=render(triangles,(256,256)).resize((64,64),Image.Resampling.LANCZOS)
    icon.save(D/f'ambulance-{name}-icon.png');(D/f'but_nh_ambulance_{name}.sst').write_bytes(sst(icon));report.append(row)
(D/'models.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))

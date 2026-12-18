#!/usr/bin/env python3
"""Editable evidence-video template: Python + Pillow + FFmpeg."""
import argparse, json, math, os, subprocess, sys, wave, array, tempfile
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parent
W,H=1920,1080
BG='#0c131a'; GRID='#14212a'; INK='#e8eef1'; MUTED='#a8b8c2'; ACC='#6cfbd1'; TEAL='#244e48'; PAPER='#f1ead9'
FONT=Path(os.environ.get('FONT_DIR','/usr/share/fonts/truetype/dejavu'))
@lru_cache
def font(n, style='normal'):
    return ImageFont.truetype(str(FONT/({'normal':'DejaVuSans.ttf','bold':'DejaVuSans-Bold.ttf','serif':'DejaVuSerif.ttf','mono':'DejaVuSansMono.ttf'}[style])),n)
def txt(d,x,y,s,n=30,fill=INK,style='normal',anchor='lt'):
    d.text((x,y),s,font=font(n,style),fill=fill,anchor=anchor)
def wrap(d,x,y,s,size,maxw,fill=MUTED):
    out=[]; line=''
    for word in s.split():
        t=(line+' '+word).strip()
        if line and d.textlength(t,font(size))>maxw: out.append(line);line=word
        else: line=t
    if line: out.append(line)
    for i,l in enumerate(out): txt(d,x,y+i*int(size*1.21),l,size,fill)
def clamp(t):return max(0,min(1,t))
def ease(t):t=clamp(t);return t*t*(3-2*t)
def mix(a,b,t):return a+(b-a)*t
def rr(d,box,r,fill,outline=None,width=1):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def coords(lat,lon):
    p=math.radians(lat); l=math.radians(lon);return (math.cos(p)*math.cos(l), math.cos(p)*math.sin(l),math.sin(p))
def ring(points):return [coords(y,x) for x,y,*_ in points]
def world():
    doc=json.loads((ROOT/'assets/land.geojson').read_text()); ret=[]
    for f in doc['features']:
        g=f['geometry']
        polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        for p in polys:ret.append(ring(p[0]))
    return ret
LAND=world()
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def projected(d,vectors,basis,cx,cy,r,fill,is_line=False):
    a,b,z=basis; pts=[]
    for v in vectors:
        pts.append((dot(v,a),dot(v,b),dot(v,z)))
    res=[]
    if not is_line:
        prev=pts[-1]
        for p in pts:
            if (prev[2]>=0)!=(p[2]>=0):
                nn=prev[2]/(prev[2]-p[2]);res.append((cx+r*mix(prev[0],p[0],nn),cy-r*mix(prev[1],p[1],nn)))
            if p[2]>=0:res.append((cx+r*p[0],cy-r*p[1]))
            prev=p
        if len(res)>2:d.polygon(res,fill)
    else:
        for p in pts:
            if p[2]>=0: res.append((cx+r*p[0],cy-r*p[1]))
            else:
                if len(res)>1:d.line(res,fill=fill,width=1)
                res=[]
        if len(res)>1:d.line(res,fill=fill,width=1)
LAT=[ring([(x,y) for x in range(-180,181,4)]) for y in range(-60,80,20)]
LON=[ring([(x,y) for y in range(-90,91,4)]) for x in range(-180,181,20)]
def globe(d,p,t,length):
    f=ease(t/(length-0.6));cx=mix(1310,1450,f);cy=mix(547,590,f);r=mix(362,796,f)
    lat=p['latitude'];lon=p['longitude'];la=mix(14,lat,f);lo=mix(-56,lon,f)
    pl,pp=math.radians(lo),math.radians(la)
    a=(-math.sin(pl),math.cos(pl),0);b=(-math.sin(pp)*math.cos(pl),-math.sin(pp)*math.sin(pl),math.cos(pp));z=coords(la,lo)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='#122b35',outline='#4b7278',width=3)
    for v in LAND:projected(d,v,(a,b,z),cx,cy,r,'#2e5450')
    for v in LAT+LON:projected(d,v,(a,b,z),cx,cy,r,'#466466',True)
    v=coords(lat,lon);x=cx+r*dot(v,a);y=cy-r*dot(v,b)
    pulse=16+(t*25)%36
    d.ellipse((x-pulse,y-pulse,x+pulse,y+pulse),outline='#65bea9',width=2)
    d.ellipse((x-9,y-9,x+9,y+9),fill=ACC)
    d.line((x,y,x+40,y-48,x+182,y-48),fill=ACC,width=2)
    txt(d,x+46,y-81,p.get('map_pin_label','MEXICO CITY'),21,ACC,'mono')
def chrome(d,p,n):
    d.line((110,88,1810,88), fill='#32434d',width=2)
    txt(d,110,42,p['series'],22,ACC,'mono')
    txt(d,1808,42,f'FIELD NOTE  /  {n:02d}',22,MUTED,'mono','rt')
def footer(d,p,t,line):
    txt(d,110,980,line,20,MUTED,'mono')
    d.line((110,1027,1810,1027),fill='#273742',width=4)
    d.line((110,1027,110+1700*clamp(t/sum(p['seconds'])),1027),fill=ACC,width=4)
@lru_cache
def crop_img(path):
    return Image.open(ROOT/path).convert('RGB')
def doc(d,im,p,i,t):
    c=p['source_cards'][i]
    txt(d,110,128,c['tag'],25,ACC,'mono')
    txt(d,110,180,c['title'],62,INK,'serif')
    txt(d,111,268,c['source'],27,MUTED)
    # All document panes share the same alignment so the highlighted ID match-cuts cleanly.
    rr(d,(110,345,1810,785),24,'#162530','#3d535e',2)
    for j in range(3):d.ellipse((145+j*26,378,154+j*26,387),fill=('#6cfbd1' if j==0 else '#506570'))
    txt(d,245,369,'ARCHIVE VIEW  /  ' + c.get('visual_label','EXCERPT RECONSTRUCTION' if i==0 else 'ORIGINAL DOCUMENT CROP'),19,MUTED,'mono')
    txt(d,1770,369,c['date'],19,ACC,'mono','rt')
    d.line((110,415,1810,415),fill='#3d535e',width=1)
    if 'image' not in c:
        rr(d,(150,453,1770,745),12,PAPER)
        txt(d,196,492,c['excerpt'],32,'#314340','serif')
        progress=ease((t-.45)/.62)
        d.rectangle((197,579,197+int(progress*515),662),fill='#a7e7cf')
        txt(d,209,590,p['case_id'],55,'#102825','mono')
    else:
        pic=crop_img(c['image'])
        sx=min(1590/pic.width,280/pic.height)
        pw,ph=round(pic.width*sx),round(pic.height*sx)
        x=192;y=600-ph//2
        rr(d,(150,453,1770,745),12,PAPER)
        im.paste(pic.resize((pw,ph),Image.Resampling.LANCZOS),(x,y))
        if c.get('highlight'):
            a,b,e,f=c['highlight'];h=ease((t-.26)/.65)
            d.rectangle((x+a*pw,y+b*ph,x+mix(a,e,h)*pw,y+f*ph),outline='#19775d',width=4)
    wrap(d,110,826,c['caption'],35,1600,INK)
    return c['source']
def frame(p,i,t,total):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    for x in range(0,W,80): d.line((x,0,x,H),fill=GRID)
    for y in range(0,H,80): d.line((0,y,W,y),fill=GRID)
    if i==0:
        globe(d,p,t,p['seconds'][0])
        d.rectangle((0,126,836,910),fill=BG)
        txt(d,110,280,'01  /  LOCATION',25,ACC,'mono')
        txt(d,110,354,p['title'],84,INK,'serif')
        txt(d,114,508,p['place'],27,MUTED,'mono')
        d.line((112,624,702,624),fill='#3d535e',width=2)
        txt(d,112,670,p.get('opening_line_1','Follow one case number'),37,INK)
        txt(d,112,722,p.get('opening_line_2','across two kinds of records.'),37,INK)
        foot=p['map_credit']
    elif i<=3:foot=doc(d,im,p,i-1,t)
    else:
        txt(d,110,208,'04   /   THE LIMIT OF THE EVIDENCE',26,ACC,'mono')
        txt(d,110,275,p['end_title'],88,INK,'serif')
        for ix,l in enumerate(p['end_lines']):
            y=510+122*ix
            d.rectangle((110,y,118,y+60),fill=ACC if ix==0 else '#607481')
            txt(d,153,y+8,l,38,INK if ix==0 else MUTED)
        foot='Source links and edit history included with the project'
    chrome(d,p,i+1)
    footer(d,p,total,foot)
    return im
def score(p,path):
    sr=48000;N=sum(p['seconds'])*sr
    changes=[0]+[sum(p['seconds'][:i]) for i in range(1,5)]
    out=array.array('h')
    for j in range(N):
        t=j/sr
        edge=min(1,t/1.2,(N/sr-t)/1.6)
        drone=sum(math.sin(math.tau*f*t)*m*(.8+.2*math.sin(math.tau*.19*t+i)) for i,(f,m) in enumerate([(55,205),(82.407,105),(110,70),(164.814,39)]))
        a=0
        for x in changes:
            q=t-x
            if 0<=q<1.2:a+=(1-math.exp(-60*q))*math.exp(-5*q)*(math.sin(math.tau*220*q)+.4*math.sin(math.tau*330*q))*630
        out.append(int(edge*(drone+a)))
    with wave.open(str(path),'wb') as w:
        w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(out.tobytes())
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--project',type=Path,default=ROOT/'project.json')
    ap.add_argument('--out',type=Path,default=Path('san-lazaro-sample.mp4'))
    ap.add_argument('--stills',type=Path)
    args=ap.parse_args();p=json.loads(args.project.read_text());fps=p['fps']
    if args.stills:
        args.stills.mkdir(parents=True,exist_ok=True)
        for i in range(5):frame(p,i,2.7,sum(p['seconds'][:i])+2.7).save(args.stills/f'shot-{i+1}.png')
        return
    with tempfile.TemporaryDirectory() as td:
        au=Path(td)/'score.wav';score(p,au)
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','pipe:0','-i',str(au),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','112k','-movflags','+faststart',str(args.out)]
        run=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        for i,sec in enumerate(p['seconds']):
            start=sum(p['seconds'][:i]);print(f'Rendering shot {i+1}',flush=True)
            for k in range(sec*fps):run.stdin.write(frame(p,i,k/fps,start+k/fps).tobytes())
        run.stdin.close()
        if run.wait():raise RuntimeError('FFmpeg export failed')
if __name__=='__main__':main()

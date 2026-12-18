#!/usr/bin/env python3
"""Render named transparent pose layers on a PNG plate using integer placement."""
import argparse, hashlib, json, subprocess
from pathlib import Path
from PIL import Image

def cfg_int(v, lo, hi, label):
    if type(v) is not int or not lo <= v <= hi:
        raise ValueError(f"{label} must be an integer in [{lo}, {hi}]")
    return v

def prepare(project):
    j=json.loads(project.read_text())
    root=project.resolve().parent
    def image(s):
        p=(root/s).resolve()
        if not p.is_relative_to(root) or p.suffix.lower()!=".png":
            raise ValueError("Image paths must be PNG files inside the project directory")
        with Image.open(p) as im:
            if im.width>4096 or im.height>4096 or im.width*im.height>8_500_000:
                raise ValueError("PNG dimensions exceed the render budget")
            return im.convert("RGBA")
    fps=cfg_int(j["fps"],1,60,"fps")
    frames=cfg_int(j["frames"],1,1800,"frames")
    plate=image(j["plate"])
    if frames*plate.width*plate.height>4_200_000_000:
        raise ValueError("Frame count and canvas exceed the render budget")
    layers=[]; ids=set()
    if not isinstance(j["layers"],list) or len(j["layers"])>40:
        raise ValueError("Expected a list of at most 40 layers")
    for layer in j["layers"]:
        name=layer["id"]
        if not isinstance(name,str) or not name or name in ids:
            raise ValueError("Layer IDs must be unique nonempty strings")
        ids.add(name)
        ax,ay=layer.get("anchor",[0,0])
        cfg_int(ax,-10000,10000,"anchor x");cfg_int(ay,-10000,10000,"anchor y")
        z=cfg_int(layer["z"],-10000,10000,"z")
        if not isinstance(layer["poses"],dict) or not 1<=len(layer["poses"])<=32:
            raise ValueError(f"{name}: expected 1–32 poses")
        poses={k:image(p) for k,p in layer["poses"].items()}
        keys=[]
        for raw in layer["keys"]:
            t=cfg_int(raw["frame"],0,frames-1,"key frame")
            if keys and t<=keys[-1][0]:
                raise ValueError(f"{name}: keyframes must be strictly increasing")
            if raw["pose"] not in poses:
                raise ValueError(f"{name}: unknown pose")
            keys.append((t,cfg_int(raw["x"],-10000,10000,"x"),
                         cfg_int(raw["y"],-10000,10000,"y"),raw["pose"],
                         cfg_int(raw.get("opacity",255),0,255,"opacity")))
        if not keys or keys[0][0]!=0:
            raise ValueError(f"{name}: the first key must be frame 0")
        layers.append((z,ax,ay,poses,keys))
    return plate,fps,frames,sorted(layers,key=lambda l:l[0])

def at(keys,t):
    a=keys[0]
    for b in keys[1:]:
        if b[0]>t:
            f=(t-a[0])/(b[0]-a[0])
            lerp=lambda i:round(a[i]+f*(b[i]-a[i]))
            return lerp(1),lerp(2),a[3],lerp(4)
        a=b
    return a[1:]

def render(scene,t):
    plate,_,_,layers=scene
    out=plate.copy()
    for _,ax,ay,poses,keys in layers:
        x,y,p,alpha=at(keys,t)
        if not alpha:
            continue
        im=poses[p]
        if alpha!=255:
            mask=im.getchannel("A").point(lambda v:(v*alpha+127)//255)
            im=im.copy()
            im.putalpha(mask)
        out.alpha_composite(im,(x-ax,y-ay))
    return out

def digest(im):
    return hashlib.sha256(im.tobytes()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--mp4",action="store_true")
    a=p.parse_args()
    scene=prepare(a.project)
    plate,fps,n,_=scene
    a.out.mkdir(parents=True,exist_ok=False)
    hashes=[]
    for f in range(n):
        im=render(scene,f)
        im.save(a.out/f"frame-{f:05d}.png")
        hashes.append(digest(im))
    if a.mp4:
        subprocess.run(["ffmpeg","-v","error","-n","-framerate",str(fps),"-i",
          str(a.out/"frame-%05d.png"),"-vf","pad=ceil(iw/2)*2:ceil(ih/2)*2",
          "-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart",str(a.out/"preview.mp4")],check=True)
    print(json.dumps({"frames":n,"fps":fps,"width":plate.width,"height":plate.height,
          "plate_rgba_sha256":digest(plate),"frame_rgba_sha256":hashes},indent=2))
if __name__=="__main__":
    main()

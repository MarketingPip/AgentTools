#!/usr/bin/env python3
"""Standalone synthetic fixture: test movement, effects ordering and rejection."""
import json,tempfile
from pathlib import Path
from PIL import Image
from compose import prepare,render,digest
with tempfile.TemporaryDirectory() as td:
    p=Path(td)
    for name,size,c in [
      ("plate",(32,24),(10,20,30,255)),("idle",(6,4),(200,0,0,255)),
      ("stride",(6,4),(210,100,0,255)),("foreground",(2,7),(0,230,10,255))
    ]:
        Image.new("RGBA",size,c).save(p/f"{name}.png")
    actor={"id":"actor","z":10,"anchor":[1,1],"poses":{"idle":"idle.png","stride":"stride.png"},"keys":[
      {"frame":0,"x":3,"y":5,"pose":"idle","opacity":0},
      {"frame":2,"x":7,"y":5,"pose":"idle","opacity":255},
      {"frame":4,"x":11,"y":5,"pose":"stride","opacity":255},
      {"frame":6,"x":15,"y":5,"pose":"stride","opacity":0}]}
    fx={"id":"fx","z":20,"poses":{"on":"foreground.png"},"keys":[
      {"frame":0,"x":11,"y":3,"pose":"on","opacity":0},
      {"frame":4,"x":11,"y":3,"pose":"on","opacity":255},
      {"frame":6,"x":11,"y":3,"pose":"on","opacity":0}]}
    path=p/"scene.json"
    doc={"fps":12,"frames":7,"plate":"plate.png","layers":[fx,actor]}
    path.write_text(json.dumps(doc))
    s=prepare(path)
    assert digest(render(s,0))==digest(s[0])==digest(render(s,6))
    assert render(s,2).getpixel((6,4))==(200,0,0,255)
    assert render(s,4).getpixel((10,4))==(210,100,0,255)
    assert render(s,4).getpixel((11,4))==(0,230,10,255)
    actor["keys"][1]["frame"]=0
    path.write_text(json.dumps(doc))
    try:
        prepare(path)
    except ValueError as e:
        assert "strictly increasing" in str(e)
    else:
        raise AssertionError("duplicate key accepted")
print("5 checks passed: exact endpoints, registered movement, pose swap, foreground occlusion, duplicate-key rejection")

#!/usr/bin/env python3
"""Create synthetic assets for the bundled motion manifest without external images."""
from pathlib import Path
import shutil, sys
from PIL import Image, ImageDraw

target=Path(sys.argv[1])
target.mkdir(parents=True,exist_ok=False)
shutil.copyfile(Path(__file__).resolve().parent.parent/"assets/motion-template.json",target/"project.json")
plate=Image.new("RGBA",(320,224),(22,31,47,255))
d=ImageDraw.Draw(plate)
d.ellipse((237,22,278,63),fill=(240,206,143))
d.polygon([(0,126),(67,73),(120,122),(168,86),(240,131),(320,117),(320,224),(0,224)],fill=(49,61,76))
d.rectangle((0,151,320,224),fill=(56,80,78))
d.polygon([(0,189),(107,168),(320,174),(320,200),(110,189),(0,213)],fill=(92,99,88))
plate.save(target/"clean-plate.png")
for pose,bend in (("idle",0),("stride",7)):
    im=Image.new("RGBA",(64,52))
    d=ImageDraw.Draw(im)
    d.ellipse((18,38,48,48),fill=(14,29,38,105))
    d.polygon([(24,24),(16,40),(23,43),(32,28),(31,34),(42+bend,41),(47+bend,36),(38,24)],fill=(100,172,154))
    d.polygon([(19,24),(14-bend,14),(23,16),(29,7),(34,15),(40,8),(42,20),(50,25),(42,29),(23,30)],fill=(124,206,171))
    d.ellipse((36,18,39,21),fill=(18,35,46))
    im.save(target/f"actor-{pose}.png")
fg=Image.new("RGBA",(35,119))
d=ImageDraw.Draw(fg)
d.polygon([(8,114),(13,46),(17,43),(6,18),(10,11),(22,40),(28,13),(32,17),(25,51),(30,114)],fill=(25,47,49))
d.ellipse((0,0,34,40),fill=(27,58,56))
fg.save(target/"foreground.png")

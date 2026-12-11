"""Assemble index.html from src.html + inlined fonts + Dino wedge engine.  Run: python3 src/page/build.py"""
import os, json
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(H,'..','..'))
s=open(os.path.join(H,'src.html')).read()
cols=json.load(open(os.path.join(H,'colours.json')))
sw=''.join('<label class="sw" title="%s"><input type="radio" name="colour" value="%s" aria-label="%s"%s><span class="ring step sm"></span><span class="dot step sm" style="--c:%s"></span></label>'%(c['name'],c['slug'],c['name'],' checked' if i==0 else '',c['hex']) for i,c in enumerate(cols))
s=s.replace('<!--SWATCHES-->',sw).replace('/*COLOURS*/[]',json.dumps(cols))
s=s.replace('/*FONTS*/',open(os.path.join(H,'fonts.css')).read()).replace('/*WEDGE*/',open(os.path.join(H,'wedge.js')).read())
open(os.path.join(ROOT,'public','index.html'),'w').write(s); print('wrote public/index.html',len(s))

from layout import *
import numpy as np
import sys

case=Path(sys.argv[1])
files=sorted((case/'build/steps').glob('*.npz'))
assert len(files)>5
labels=[]
for i,path in enumerate(files):
    data=np.load(path)
    v=data['verts']-np.array([.08,2.52,.01])
    f=data['faces']
    a,b,c=v[f].transpose(1,0,2)
    cross=np.cross(b-a,c-a)
    if np.sum(a*cross)<0:cross=-cross
    n=np.zeros_like(v)
    for j in range(3):np.add.at(n,f[:,j],cross)
    n/=np.maximum(1e-10,np.linalg.norm(n,axis=1,keepdims=True))
    with (out/f'step-{i}.bin').open('wb') as stream:
        np.array(len(v),'<u4').tofile(stream)
        np.column_stack((v,n)).astype('<f4').tofile(stream)
        f.astype('<u4').tofile(stream)
    labels.append(str(data['label']))
# Orthographic poster from the same final mesh as the browser view.
canvas=Image.new('RGB',(1500,1160),'#364348')
draw=ImageDraw.Draw(canvas)
xy=np.column_stack([750+v[:,0]*810,525-810*(v[:,2]+.14*v[:,1])])
light=np.clip(n@[-.42,-.55,.72],0,1)
colors=np.array([122,69,52])+light[:,None]*[132,126,110]
for tri in f[np.argsort(-v[f,1].mean(1))]:
    draw.polygon([tuple(p) for p in xy[tri]],fill=tuple(colors[tri].mean(0).astype(int)))
pic=poster('creature',canvas)
shutil.copy(case/'out/sculpt.stl',out/'sculpt.stl')
count=len(labels)-1
detail('creature','The clay creature','Offline demo',
       'Drag to rotate the sculpt or step through its recorded build. This example uses synthetic views of a known shape. No uploads or paid calls are involved.',
       pic,f'''<div class="stage" style="background:#364348"><img id="poster" src="{pic}" alt="Final four-legged sculpt"><canvas hidden id="mesh" width="1200" height="940" style="touch-action:pan-y" aria-label="Sculpt preview"></canvas></div>
       <div class="actions"><label>Build step <input type="range" id="step" min="0" max="{count}" value="{count}"></label>
       <label>Rotation <input type="range" id="angle" min="0" max="360" value="0"></label><button id="turn">Rotate</button></div>
       <p id="stepname" role="status"></p><h2>Reproduce this build</h2><p>Clone the repository, install its Python requirements and run the command from the repository root. Blender is optional for the geometry and required for the film.</p>
       <code>python3 skills/image-to-sculpt/scripts/i2s.py demo ../creature --quick --subject creature</code>
       <script type="application/json" id="labels">{json.dumps(labels).replace('<',chr(92)+'u003c')}</script>''',
       link('Download STL','sculpt.stl',True,'download')+link('Install guide ↗',gh+'#install'),'<script defer src="mesh.js"></script>')
detail('photo','Start with a photo','Agent workflow',
       'Choose a clear silhouette, preserve the camera view and review the inferred surfaces before exporting.',
       pic,'''<h2>Prepare the reference</h2><p>Use a cut-out PNG or a well-lit photo. Identify the subject if the background is busy. Supply extra views when available. Hidden surfaces from a single image are estimates.</p>
       <h2>Install the skill</h2>'''+install()+'''<p>Install the Python dependencies in the setup guide. Hosted map and view generation can incur charges. Set a budget and review what will be uploaded first.</p>
       <h2>Request a sculpt</h2><p>Ask your agent to fit the outline, surface normals and depth, check the held-out view, and export the finished mesh. Inspect the recorded steps before delivery.</p>''',
       copy('Copy prompt','Use image-to-sculpt on my reference. Ask before any paid call or upload. Register views, fit the geometry, report the held-out check and export the sculpt as STL. Identify inferred surfaces.')+link('Setup ↗',gh+'#install'))
home('Build a 3D sculpt from a reference image. Inspect each recorded step and export a mesh for Blender or 3D printing.','Get started','creature',
     link('Rotate the sculpt ↗','creature.html',True)+link('Use a photo','photo.html'),install(),compact=True)

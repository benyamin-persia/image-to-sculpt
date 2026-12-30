from layout import *
from PIL import ImageFilter
source=Image.open('gallery/inputs.jpg')
def plate(key,x):
    image=source.crop((x,14,x+380,525))
    background=ImageOps.fit(image,(1000,800)).filter(ImageFilter.GaussianBlur(110))
    # Extend the neutral studio backdrop without cropping the reference.
    foreground=image.resize((540,726))
    mask=Image.new('L',foreground.size)
    ImageDraw.Draw(mask).rectangle((26,26,514,700),fill=255)
    background.paste(foreground,(230,14),mask.filter(ImageFilter.GaussianBlur(14)))
    return poster(key,background)
bust=plate('bust',816)
dog=plate('figurine',416)
character=plate('character',15)
root=blob+'skills/image-to-sculpt/references/'
cli='python3 skills/image-to-sculpt/scripts/i2s.py '
def cmd(s):
    return '<div class="command"><code>'+E(s)+'</code>'+copy('Copy',s)+'</div>'
def guide(key,title,stage,desc,pic,body,prompt,ref):
    detail(key,title,stage,desc,pic,body,link('Full instructions ↗',root+ref+'.md',True)+copy('Copy agent prompt',prompt))
guide('setup','Install and check the tools','01 · Setup','Install the agent skill and check the Python, Blender and video tools on your machine.',character,
 '<h2>Install the skill</h2>'+install()+'<p><a href="'+gh+'#install">Installation options for individual agents ↗</a></p><h2>Check a local checkout</h2><p>Use Python 3.10 or newer in a virtual environment. Run these commands from the repository root.</p>'+cmd('python3 -m pip install -r requirements.txt')+cmd(cli+'doctor')+
 '<p>Replay and film export require Blender 5.2+ and ffmpeg. Hosted masks, depth, normals and generated views use a fal key in your environment. Review uploads and set an estimated case budget before using hosted services.</p>',
 'Check the image-to-sculpt prerequisites with doctor. Report missing tools without printing credentials, uploading images or starting paid calls.','conventions')
guide('reference','Prepare a reference image','02 · Input','Choose a clear silhouette. The bronze bust, glazed figurine and character shown here are input references.',bust,
 '<h2>Keep the whole subject in frame</h2><p>A PNG with transparency supplies the mask. For a busy photo, name the object to isolate. Include other angles if available, especially when the back or underside matters.</p><figure><img src="inputs.jpg" alt="Character render, glazed dog figurine photo and bronze bust render"><figcaption>Input references from the project gallery.</figcaption></figure>'+
 '<h2>Create a local case</h2><p>Replace the file and subject below. The initial budget is zero. Set an approved budget before using paid services.</p>'+cmd(cli+'new ../bust --input bust.png --subject "bronze bust" --budget 0')+
 '<p>The case preserves the original file, records its checksum and pads the working frame around the subject.</p>',
 'Use image-to-sculpt on my reference. Identify the subject and visible surfaces. Create a local case with a zero budget. Ask before uploads or paid calls.','inputs')
shutil.copy('gallery/inputs.jpg',out)
guide('views','Register the views','03 · Cameras','Anchor the front view to the image and screen other angles before carving the volume.',dog,
 '<h2>Establish the camera</h2><p>The front mask, depth and normals anchor the visible surface. Glossy reflections can distort the estimated normals. Inspect the maps around highlights and thin features.</p><h2>Supply real views</h2><p>Once front maps are prepared, import additional angles from a folder. Review the view instructions for naming and hosted processing costs.</p>'+cmd(cli+'views ../bust --import ../views')+
 '<p>Register each camera and inspect rejected views. Keep one camera fixed outside the fitting process. Hidden surfaces from a single image remain estimates.</p>',
 'Register my supplied views, flag inconsistent silhouettes and reserve a held-out view. Ask before any upload or paid map generation.','views')
guide('fit','Fit and inspect the surface','04 · Geometry','Carve the hull, fit the main forms and inspect thin gaps before polishing.',character,
 '<h2>Work in recorded passes</h2><p>Start with the visual hull. Fit the broad forms, surface and detail in order. Check the silhouette, outline distance, depth and normal angle on each view. Inspect the held-out view independently.</p>'+cmd(cli+'check ../bust')+
 '<p>Use a focused region for a difficult feature. Review cuts and smoothing around negative space. <a href="'+root+'checking.md">Read the map checks ↗</a></p>',
 'Fit forms, surface and detail in recorded passes. Inspect each map sheet and the held-out view. Identify uncertainty and any failed acceptance checks.','fitting')
guide('delivery','Export the sculpt','05 · Delivery','Save the finished mesh and replay the recorded build in Blender.',bust,
 '<h2>Finish the geometry</h2>'+cmd(cli+'finish ../bust')+'<p>The finish stage writes the final surface, OBJ and STL. Inspect the scale and thin features before printing.</p><h2>Replay and export</h2>'+cmd(cli+'blender ../bust')+cmd(cli+'film ../bust')+cmd(cli+'report ../bust')+'<p>Blender creates the scene and GLB. The film tools assemble a timelapse and turntable. Keep the report with the exported mesh.</p>',
 'Export the approved sculpt, Blender scene and replay. Document scale, inferred surfaces and any outstanding geometry issues.','blender-and-delivery')
home('Fit a 3D surface to a reference image, inspect the geometry and replay the build in Blender. The bronze bust shown here is an input render.','Reconstruction guide','reference',
     link('Set up the skill','setup.html',True)+link('Read the guide ↓','#browse'),install(),compact=True)

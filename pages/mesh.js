const canvas=el('mesh'),gl=canvas.getContext('webgl2'),step=el('step'),angle=el('angle'),turn=el('turn')
const labels=JSON.parse(el('labels').textContent)
function init(){
 if(!gl)throw Error('WebGL2 unavailable. Download the STL to explore the finished mesh.')
 const program=gl.createProgram()
 for(const [type,source] of [[gl.VERTEX_SHADER,`#version 300 es
 layout(location=0)in vec3 v;layout(location=1)in vec3 n;
 uniform float a;out vec3 normal;
 vec3 turn(vec3 q){return vec3(mat2(cos(a),sin(a),-sin(a),cos(a))*q.xy,q.z);}
 void main(){vec3 p=turn(v);normal=turn(n);gl_Position=vec4(p.x*1.17,(p.z+p.y*.14)*1.49,p.y-p.z*.14,1.);}`],
 [gl.FRAGMENT_SHADER,`#version 300 es
 precision highp float;in vec3 normal;out vec4 color;
 void main(){vec3 n=normalize(normal);
 float key=max(dot(n,vec3(-.42,-.55,.72)),0.);
 float rim=pow(max(dot(n,vec3(.65,.63,.42)),0.),3.);
 color=vec4(vec3(.478,.27,.20)+key*vec3(.52,.49,.43)+rim*.26,1.);}`]]){
  const shader=gl.createShader(type);gl.shaderSource(shader,source);gl.compileShader(shader);gl.attachShader(program,shader)
 }
 gl.linkProgram(program)
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error('Unable to render the mesh on this device.')
 gl.useProgram(program);gl.enable(gl.DEPTH_TEST);gl.clearColor(54/255,67/255,72/255,1)
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer())
 gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer())
 for(let i=0;i<2;i++){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,24,i*12)}
 const rotation=gl.getUniformLocation(program,'a')
 let count=0,pending,frame,delay
 function draw(){
  gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)
  gl.uniform1f(rotation,angle.value*Math.PI/180)
  if(count)gl.drawElements(gl.TRIANGLES,count,gl.UNSIGNED_INT,0)
 }
 async function load(){
  pending?.abort();pending=new AbortController()
  const i=step.value
  el('stepname').textContent='Loading step…'
  try{
   const r=await fetch('step-'+i+'.bin',{signal:pending.signal})
   if(!r.ok)throw Error('Could not load step '+i)
   const buf=await r.arrayBuffer(),n=new Uint32Array(buf,0,1)[0],faces=new Uint32Array(buf,4+n*24)
   gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(buf,4,n*6),gl.STATIC_DRAW)
   gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,faces,gl.STATIC_DRAW)
   count=faces.length;el('poster').hidden=true;canvas.hidden=false;draw()
   el('stepname').textContent=(+i+1)+' / '+labels.length+' · '+labels[i]
  }catch(e){if(e.name!=='AbortError')el('stepname').textContent=e.message}
 }
 step.oninput=()=>{clearTimeout(delay);delay=setTimeout(load,90)}
 function stop(){cancelAnimationFrame(frame);frame=0;turn.textContent='Rotate'}
 angle.oninput=()=>{stop();draw()}
 turn.onclick=()=>{
  if(frame)return stop()
  const start=performance.now(),initial=Number(angle.value)
  function tick(now){angle.value=(initial+(now-start)*.045)%360;draw();frame=requestAnimationFrame(tick)}
  turn.textContent='Pause';frame=requestAnimationFrame(tick)
 }
 let x,start
 canvas.onpointerdown=e=>{stop();canvas.setPointerCapture(e.pointerId);x=e.clientX;start=+angle.value}
 canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId)){angle.value=(3600+start+(e.clientX-x)*.7)%360;draw()}}
 const q=new URLSearchParams(location.search)
 for(const input of [step,angle])if(q.has(input.id))input.value=q.get(input.id)
 window.shareURL=()=>location.origin+location.pathname+'?step='+step.value+'&angle='+angle.value
 load()
}
try{init()}catch(e){el('stepname').textContent=e.message;step.disabled=angle.disabled=turn.disabled=true}

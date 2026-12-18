const host=document.getElementById('surface')
let viewer,wire=false,request=0
export function reset(){viewer?.reset()}
export function toggleWire(){wire=!wire;viewer?.draw();return wire}
const size=()=>[host.clientWidth,host.clientHeight]
new ResizeObserver(()=>viewer?.resize()).observe(host)

// Keep the local renderer available while the optional WebGL modules load.
let bytes
export async function showPart(url){
 const id=++request
 try{
  const data=await (await fetch(url)).arrayBuffer()
  if(id!==request)return
  bytes=data
  viewer??=software()
  viewer.load(data)
 }catch{
  if(id===request)host.textContent=document.documentElement.lang==='en'?'Preview unavailable':'Vista no disponible'
 }
}
async function enhance(){
 const canvas=document.createElement('canvas')
 const context=canvas.getContext('webgl2')
 if(!context)return
 const [T,{STLLoader},{OrbitControls}]=await Promise.all([
  import('three'),import('three/addons/loaders/STLLoader.js'),import('three/addons/controls/OrbitControls.js')
 ])
 const renderer=new T.WebGLRenderer({canvas,context,alpha:true,antialias:true})
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(36,1,.01,100)
 const controls=new OrbitControls(camera,canvas)
 controls.enablePan=false
 controls.minDistance=1.2
 controls.maxDistance=12
 const material=new T.MeshStandardMaterial({color:0x78efca,side:T.DoubleSide,roughness:.65})
 const light=new T.DirectionalLight(0xffffff,2.4)
 light.position.set(-2,4,3)
 scene.add(light,new T.HemisphereLight(0xf1ffff,0x4789a7,1.65))
 let mesh
 function draw(){material.wireframe=wire;renderer.render(scene,camera)}
 controls.addEventListener('change',draw)
 function home(){
  camera.position.set(1.65,1.55,2.25).multiplyScalar(Math.max(1,1/camera.aspect))
  controls.target.set(0,0,0);controls.update();draw()
 }
 function resize(){
  const [w,h]=size()
  renderer.setPixelRatio(Math.min(devicePixelRatio,2))
  renderer.setSize(w,h,false)
  camera.aspect=w/h;camera.updateProjectionMatrix();draw()
 }
 function load(data){
  const geo=new STLLoader().parse(data)
  geo.center().rotateX(-Math.PI/2);geo.computeBoundingSphere()
  if(mesh){scene.remove(mesh);mesh.geometry.dispose()}
  mesh=new T.Mesh(geo,material)
  mesh.scale.setScalar(.82/geo.boundingSphere.radius)
  scene.add(mesh);home()
 }
 resize()
 if(bytes)load(bytes)
 viewer={load,reset:home,resize,draw}
 host.replaceChildren(canvas)
 canvas.addEventListener('webglcontextlost',e=>{
  e.preventDefault();controls.dispose();viewer=software();if(bytes)viewer.load(bytes)
 })
}
enhance().catch(()=>{/* The local canvas needs no external scripts. */})

// All thirteen source meshes are binary STL. Project their actual triangles.
function software(){
 const c=document.createElement('canvas'),ctx=c.getContext('2d')
 host.replaceChildren(c)
 let triangles=[],yaw,pitch,scale,frame
 function home(){yaw=.55;pitch=.57;scale=1;draw()}
 function load(buffer){
  const data=new DataView(buffer),count=data.getUint32(80,true)
  const lo=[Infinity,Infinity,Infinity],hi=lo.map(x=>-x)
  triangles=Array.from({length:count},(_,i)=>Array.from({length:9},(_,j)=>{
   const v=data.getFloat32(96+i*50+j*4,true),k=j%3
   lo[k]=Math.min(lo[k],v);hi[k]=Math.max(hi[k],v)
   return v
  }))
  const diagonal=Math.hypot(...hi.map((v,i)=>v-lo[i]))
  for(const tri of triangles)for(let j=0;j<9;j++)tri[j]=(tri[j]-(hi[j%3]+lo[j%3])/2)/diagonal
  home()
 }
 function resize(){
  const d=Math.min(devicePixelRatio,2),[w,h]=size()
  c.width=w*d;c.height=h*d;draw()
 }
 function draw(){cancelAnimationFrame(frame);frame=requestAnimationFrame(paint)}
 function paint(){
  const {width:w,height:h}=c,r=Math.min(w*.91,h*.79)*scale
  ctx.clearRect(0,0,w,h)
  const a=Math.cos(yaw),b=Math.sin(yaw),u=Math.cos(pitch),v=Math.sin(pitch)
  const faces=[]
  for(const tri of triangles){
   const p=[]
   for(let j=0;j<9;j+=3){
    const x=tri[j],y=tri[j+1],z=tri[j+2],d=x*b+y*a
    p.push(x*a-y*b,-d*v-z*u,-d*u+z*v)
   }
   const [x,y,z,X,Y,Z,l,m,n]=p
   const nx=(Y-y)*(n-z)-(Z-z)*(m-y),ny=(Z-z)*(l-x)-(X-x)*(n-z),nz=(X-x)*(m-y)-(Y-y)*(l-x)
   if(!wire&&nz>=0)continue
   faces.push([p,z+Z+n,Math.max(0,(nx+ny-nz)*.58/Math.hypot(nx,ny,nz))])
  }
  ctx.save();ctx.translate(w/2,h*.52);ctx.scale(r,r)
  ctx.lineWidth=.85/r
  if(!wire)faces.sort((a,b)=>a[1]-b[1])
  for(const [[x,y,,X,Y,,l,m],,light] of faces){
   ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.lineTo(l,m);ctx.closePath()
   ctx.strokeStyle=wire?'#79efca80':'hsl(164 53% '+(27+light*44)+'%)'
   if(!wire){ctx.fillStyle=ctx.strokeStyle;ctx.fill()}
   ctx.stroke()
  }
  ctx.restore()
 }
 const points=new Map()
 const distance=()=>{const [a,b]=points.values();return Math.hypot(a.x-b.x,a.y-b.y)}
 function zoom(f){scale=Math.min(5,Math.max(.35,scale*f));draw()}
 c.onpointerdown=e=>{c.setPointerCapture(e.pointerId);points.set(e.pointerId,e)}
 c.onlostpointercapture=e=>points.delete(e.pointerId)
 c.onpointermove=e=>{
  const last=points.get(e.pointerId)
  if(!last)return
  const prev=points.size===2?distance():0
  points.set(e.pointerId,e)
  if(prev)zoom(distance()/prev)
  else{yaw+=(e.x-last.x)*.01;pitch+=(e.y-last.y)*.01;draw()}
 }
 c.onwheel=e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.001))}
 resize()
 return {load,resize,draw,reset:home}
}

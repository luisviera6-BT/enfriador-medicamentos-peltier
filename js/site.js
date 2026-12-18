import {showPart,reset,toggleWire} from './viewer.js'
const $=id=>document.getElementById(id)
const icons={
 menu:'M3 5h18M3 12h18M3 19h18',
 download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
 shield:'M12 2 3 6v5q0 7 9 11 9-4 9-11V6zM8 12l3 3 5-6',
 cube:'M12 2 2 7v10l10 5 10-5V7zM2 7l10 5 10-5M12 12v10M7 4.5l10 5',
 mesh:'M12 2 2 7v10l10 5 10-5V7zM2 7l10 5 10-5M12 12v10M2 17l10-5 10 5M12 2v10',
 reset:'M4 10a8 8 0 1 1 2 8M4 4v6h6',
 temp:'M9 13V5a3 3 0 0 1 6 0v8a5 5 0 1 1-6 0M12 10v7m6-12h3m-3 5h2',
 cost:'M5 2h14v20H5zM8 6h8v3H8zm0 7h1m3 0h1m3 0h.1M8 17h1m3 0h1m3 0h.1',
 plans:'M3 5l6-3 6 3 6-3v17l-6 3-6-3-6 3zM9 2v17m6-14v17',
 phone:'M6 2h12v20H6zM11 18h2'
}
document.querySelectorAll('[data-i]').forEach(el=>el.insertAdjacentHTML('afterbegin',
 '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="'+icons[el.dataset.i]+'"/></svg>'))
function menu(open){
 $('menu').setAttribute('aria-expanded',open)
 $('links').classList.toggle('open',open)
}
$('menu').onclick=()=>menu(!$('links').classList.contains('open'))
$('links').onclick=()=>menu(false)
document.addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)})
const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
const labels=[]
while(walker.nextNode()){
 const n=walker.currentNode
 if(n.data.includes('|'))labels.push([n,n.data])
}
let lang=0,model='B',preset=0,group=0
const t=s=>s.split('|')[lang]??s
const pressed=(el,on)=>el.setAttribute('aria-pressed',on)
function choices(id,names,current,change){
 $(id).replaceChildren(...names.map((name,i)=>{
  const b=document.createElement('button')
  b.textContent=t(name)
  pressed(b,current===i)
  b.onclick=()=>{change(i);$(id).children[i].focus({preventScroll:true})}
  return b
 }))
}
const folder='hardware/3d_print/stl/'
async function csv(url){
 const r=await fetch(url)
 if(!r.ok)throw Error(url)
 // These three source tables contain no quoted fields.
 return (await r.text()).trim().split(/\r?\n/).slice(1).map(row=>row.split(','))
}
const bom={B:'costs/bom_pequena.csv',A:'costs/bom_grande.csv'}
const [parts,B,A]=await Promise.all([csv(folder+'piezas.csv'),csv(bom.B),csv(bom.A)])
const names=['Rejilla de entrada|Intake grille','Rejilla de escape|Exhaust grille','Nicho de 12 V|12 V socket recess','Bandeja de viales|Vial tray','Puño del asa|Handle grip','Junta del bloque frío|Cold block gasket','Esquinero|Corner guard','Pata|Foot','Bandeja pasiva|Passive tray','Gradilla 13 × 75|Tube rack 13 × 75','Gradilla 13 × 100|Tube rack 13 × 100','Guía del tabique|Divider guide','Separador de gel|Gel spacer']
function part(){
 const i=+$('part').value
 const [file,count,material,x,y,z,g,h]=parts[i]
 $('counter').textContent=String(i+1).padStart(2,'0')+' / 13'
 $('spec').innerHTML=['Dimensiones|Dimensions','Material','Cantidad|Quantity','Peso del lote|Batch weight','Tiempo del lote|Batch time'].map((label,j)=>
 '<div><dt>'+t(label)+'</dt><dd>'+[x+' × '+y+' × '+z+' mm',material,count,g+' g',h+' h'][j]+'</dd></div>').join('')
 const url=folder+file+'.stl'
 if($('stl').getAttribute('href')!==url){
  $('stl').href=url
  showPart(url)
 }
}
$('part').onchange=part
$('reset').onclick=reset
$('wire').onclick=()=>pressed($('wire'),toggleWire())
const presets=[
 ['Insulina|Insulin','Sin abrir, solo si lo indica la etiqueta. No congelar.|Unopened, only if labeled for refrigeration. Do not freeze.'],
 ['Vacunas 2–8 °C|Vaccines 2–8 °C','Solo vacunas de conservación refrigerada.|Only vaccines labeled for refrigeration.'],
 ['Sangre total 2–6 °C|Whole blood 2–6 °C','Rango de ensayo más estrecho que el del equipo. No hay modo compatible.|Test range narrower than the controller band. No compatible mode.'],
 ['Plasma / Suero refrigerado|Chilled plasma / serum','El análisis determina el tiempo y la temperatura. No simula congelación.|Time and temperature depend on the assay. This does not simulate freezing.'],
 ['Epinefrina / Adrenalina|Epinephrine / Adrenaline','Ejemplo de autoinyector a temperatura ambiente. Apagar el enfriamiento. El equipo no regula este rango.|Room-temperature auto-injector example. Switch cooling off. This range is not regulated.'],
 ['Hormona de crecimiento|Growth hormone','Comprobar la presentación y el plazo tras la apertura.|Check formulation and shelf life after opening.'],
 ['Biológicos / Interferón|Biologics / Interferon','Verificar cada fórmula y su sensibilidad a la luz.|Check each formulation and its light sensitivity.'],
 ['Colirios termolábiles|Heat-sensitive eye drops','Las condiciones pueden cambiar al abrir el frasco.|Conditions may change once the bottle is opened.'],
 ['Antibióticos reconstituidos|Reconstituted antibiotics','Solo para fórmulas que requieren frío tras la mezcla.|Only for formulations requiring refrigeration after mixing.'],
 ['Reactivos de diagnóstico|Diagnostic reagents','Verificar las instrucciones específicas del lote.|Check the lot-specific instructions.']
]
function temperatures(){
 choices('presets',presets.map(p=>p[0]),preset,i=>{preset=i;temperatures()})
 $('med').textContent=t(presets[preset][0])
 $('range').textContent=(preset===4?'20–25':preset===2?'2–6':'2–8')+' °C'
 $('advice').textContent=([2,4].includes(preset)?'':t('Modo de ensayo 2–8 °C. |Test mode 2–8 °C. '))+t(presets[preset][1])
 $('packs').textContent=t(preset===4?'Sin gel ni PCM.|No gel or phase-change packs.':'Ensayo pasivo con agua y acumuladores de cambio de fase (PCM) a +5 °C separados del recipiente. Evita el contacto con gel congelado.|For passive tests use water and +5 °C phase-change packs (PCM) separated from the container. Avoid direct contact with frozen gel.')
}
const groups={Frio:'Refrigeración|Cooling',Control:'Control',Energia:'Energía|Power',Caja:'Caja y accesorios|Enclosure and accessories',USB_C_opcional:'USB-C PD'}
const english=['TEC1-12706 kit, heatsinks, fan, paste and mounts','4010 cold fan, 12 V','XL4015 CC CV','60 °C NC thermostat, verify type','ESP32 DevKit V1','DS18B20 load sensor','NTC 10k B3435','D4184 MOSFET module','LM2596 5 V','5 × 7 cm board','Active buzzer','Assorted resistors','Two-color LED, wire and solder','12 V 5 A supply, verify enclosure','Vehicle DC adapter, verify rating','2.1 mm panel jack, verify rating','Inline fuse holder','FEUR-5 fuse, verify DC rating','16 AWG twin cable (m)','TVS, polarity and low voltage protection, terminals','9 mm plywood (sheet fraction)','40 mm XPS (m²)','0.2 mm PE (m²)','Sealing tape (m)','Varnish (L)','Glue, 250 cc','2-inch stainless hinges (pair)','Front latch','6 × 1 screws, box of 100','M4 × 40, pack of 4','Locknuts and wide washers','Sewn sling and two straps','Seal, PU adhesive and spacers','PETG (kg)','TPU 95A (kg)','savENRG PCM (2 of 50)','M4 × 50 bridge bolts','Adafruit 5807 HUSB238 PD trigger','Second XL4015 for PD','Pololu 5398 dual ideal diode','3 A DC axial fuse 0251003.MXL']
const translations=new Map(A.filter(r=>r[2]).map((r,i)=>[r[1],english[i]]))
function costs(){
 const usb=$('usb').checked
 for(const id of ['A','B'])pressed($(id),model===id)
 $('dimensions').textContent=model==='B'?'298 × 198 × 208 mm':'338 × 292 × 228 mm · '+t('30 tubos|30 tubes')
 $('csv').href=bom[model]
 let total=0
 const expanded=[...$('items').children].map(d=>d.open)
 $('items').replaceChildren()
 for(const [key,title] of Object.entries(groups)){
  if(!usb&&key==='USB_C_opcional')continue
  const rows=(model==='B'?B:A).filter(r=>r[0]===key&&r[2])
  const sum=rows.reduce((s,r)=>s+Number(r[4]),0)
  total+=sum
  const d=document.createElement('details')
  d.open=expanded[$('items').childElementCount]??(key==='Frio'||key==='USB_C_opcional')
  d.innerHTML='<summary>'+t(title)+'<b>USD '+sum.toFixed(2)+'</b></summary>'+rows.map(([,name,n,,price])=>'<div class="row"><span>'+n+' × '+(lang?translations.get(name):name)+'</span><span>'+Number(price).toFixed(2)+'</span></div>').join('')
  $('items').append(d)
 }
 $('total').textContent='USD '+total.toFixed(2)
 $('budget').textContent=t(total<=120?'Dentro del presupuesto comunitario de USD 120|Within the USD 120 community budget':'Supera el presupuesto comunitario de USD 120|Above the USD 120 community budget')
 const r=$('region').value
 $('wood').textContent=t({latam:'Triplex de 9 mm · cortes métricos|9 mm plywood · metric cuts','us-ca':'Contrachapado de 11/32″ o 3/8″ · cortes en pulgadas y mm|11/32″ or 3/8″ plywood · inch and metric cuts',eu:'Contrachapado de 2500 × 1250 × 9 mm|2500 × 1250 × 9 mm plywood'}[r])
 $('guide').href='https://github.com/luisviera6-BT/enfriador-medicamentos-peltier/blob/main/regional/'+r+'/README.md'
}
for(const id of ['A','B'])$(id).onclick=()=>{model=id;costs()}
$('region').onchange=$('usb').onchange=costs
const dialog=document.querySelector('dialog'),photo=dialog.querySelector('img')
$('close').onclick=()=>dialog.close()
function zoom(on){
 photo.classList.toggle('big',on)
 $('zoom').textContent=t(on?'Reducir|Zoom out':'Ampliar|Zoom in')
}
$('zoom').onclick=()=>zoom(!photo.classList.contains('big'))
function gallery(){
 choices('groups',['B · Compacta|B · Compact','A · Grande|A · Large','Electricidad|Wiring','Von Mises'],group,i=>{group=i;gallery()})
 const images=group===3?['flexion','impacto','flexion_grande','impacto_grande'].map((name,i)=>['docs/img/esfuerzos/'+name+'.png',t(i%2?'Impacto|Impact':'Flexión|Bending')+(i<2?' B':' A')]):
 group===2?[['hardware/electrico.svg',t('Diagrama eléctrico|Wiring diagram')]]:
 Array.from({length:7},(_,i)=>['hardware/planos/planos_'+(group?'grande':'enfriador_3d')+'_lam'+(i+1)+'.svg',t('Lámina |Sheet ')+(i+1)])
 $('gallery').replaceChildren(...images.map(([src,title])=>{
  const b=document.createElement('button')
  b.innerHTML='<img alt="" src="'+src+'">'+title
  b.onclick=()=>{photo.src=src;photo.alt=title;zoom(false);dialog.showModal();photo.parentElement.scrollTo(0,0)}
  return b
 }))
}
function language(n){
 lang=n
 $('menu').setAttribute('aria-label',t('Menú|Menu'))
 document.documentElement.lang=lang?'en':'es'
 document.title=t('Enfriador de medicamentos Peltier|Peltier medicine cooler')+' · Luis Viera'
 for(const [node,value] of labels)node.data=t(value)
 pressed($('es'),!lang);pressed($('en'),!!lang)
 const selected=$('part').value||'9'
 $('part').replaceChildren(...names.map((name,i)=>new Option(t(name),i)))
 $('part').value=selected
 part();temperatures();costs();gallery()
}
$('en').onclick=()=>language(1)
$('es').onclick=()=>language(0)
language(0)

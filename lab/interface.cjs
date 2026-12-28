const fs=require("fs"),z=require("zlib"),assert=require("assert")
const orig="outputs/VentanIa-1.0.0/VentanIa Launcher.exe"
let b=fs.readFileSync(orig),i=0xe9869b,j=0xf12b40;
let v=z.brotliDecompressSync(b.subarray(i,i+b.readUInt32LE(j))).toString()
function edit(a,t){assert.equal(v.split(a).length,2,a);v=v.replace(a,()=>t)}
edit('fi.map(({id:e,label:t})','[...fi,{id:"adapters",label:"Adapters"}].map(({id:e,label:t})')
edit('L.append(O)}if(!L.childElementCount)','L.append(O)}if(!v&&n.settingsTab==="adapters")L.append(vxPanel());if(!L.childElementCount)')
edit('s.hidden=a;const i=rn[n.settingsTab]','s.hidden=a||n.settingsTab==="adapters";const vxTab=m("category-adapters");if(vxTab){const active=n.settingsTab==="adapters"&&!a;vxTab.tabIndex=active?0:-1;vxTab.setAttribute("aria-selected",String(active))}const i=rn[n.settingsTab]')
edit('i=cs.map(c=>','i=[Vt("arcade"),...cs].map(c=>')
const arcade={id:"arcade",backendPreset:"paper",name:"Arcade",tagline:"Warm paper & violet",scheme:"light",tokens:{bg:"#f4f1e9","bg-elevated":"#ffffff",surface:"#eee9ff","surface-hover":"#e0d7ff",border:"#c6bfb8","border-strong":"#39353d",fg:"#151417","fg-muted":"#595462","fg-subtle":"#706b77",accent:"#7251cf","accent-fg":"#ffffff",ok:"#137745",warn:"#975800",danger:"#b12536"}}
edit('{id:"ink",backendPreset:',JSON.stringify(arcade)+',{id:"ink",backendPreset:')
edit('function Re(e){if(e.preset','function Re(e){if(e.preset==="paper"&&Yp(e.colors,Vt("arcade")))return"arcade";if(e.preset')
edit('return e==="ink"?{preset','return e==="ink"||e==="arcade"?{preset')
edit('return Re(e)==="ink"?!1','return ["ink","arcade"].includes(Re(e))?!1')
v+='\n'+fs.readFileSync("work/adapters.js","utf8")
const css=fs.readFileSync("work/atelier.css","utf8")
v=';{const style=document.createElement("style");style.textContent='+JSON.stringify(css)+';document.head.append(style)}\n'+v
edit('b("start_process",{config:n.config,kind:e,changes:{}})','b("start_process",{config:labConfig(n.config,e),kind:e,changes:{}})')
edit('VentanIa 1.0.1 · Créditos a skuza e colaboradores','VentanIa Lab · 30 FPS on map')
v=v.replaceAll('document.title="VentanIa"','document.title="VentanIa Lab"')
v+='\n'+fs.readFileSync('work/ui.js','utf8')
assert(!v.includes('lab-folder')&&!v.includes('SandyPascal.exe'))
fs.writeFileSync('work/lab.mjs',v)
function emit(v,d){
const c=z.brotliCompressSync(Buffer.from(v));console.log(c.length);assert(c.length<122601)
b.fill(0,i,i+122601);c.copy(b,i);b.writeUInt32LE(c.length,j)
assert(z.brotliDecompressSync(b.subarray(i,i+c.length)).toString()===v)
fs.writeFileSync(d,b)
}
emit(v,'work/VentanIa Launcher.exe')

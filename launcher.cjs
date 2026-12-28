const fs=require("fs"),z=require("zlib")
const input=fs.readFileSync(process.argv[2])
let v=z.brotliDecompressSync(input.subarray(0xe9869b,0xe9869b+122601)).toString()
const logo=fs.readFileSync("logo.svg","utf8").trim().replaceAll('="96"','="34"')
const start=v.indexOf('<div class="rail-links">'),end=v.indexOf('</header>',start)
if(start<0||end<start)throw Error('Cabeçalho incompatível')
v=v.slice(0,start)+'<small style="color:#98bccb">Continuação independente do Vodka</small>'+v.slice(end)
v=v.replace('${t}<b data-tauri-drag-region>VODKA</b>',logo+'<b style="text-transform:none" data-tauri-drag-region>VentanIa</b>')
 .replaceAll('n.boot=await b("bootstrap"),','n.boot=await b("bootstrap"),n.boot.appVersion="0.9.4",document.title="VentanIa",')
 .replace('popovertarget="update-menu"','aria-disabled="true"')
 .replace('#update-menu, #rail-update-btn, #update-banner','#update-menu, #update-banner')
 .replace('v${g(s)}</bdi><span class="rail-update-label">${g(p)}','v${g(s)}</bdi><span class="rail-update-label">VentanIa')
 .replace('VODKA v${s} · ${p}','VentanIa v${s}')
if(!v.includes('>VentanIa</b>'))throw Error('Marca não encontrada')

v=v.replace('frame_rate:[{value:"default",label:"Auto"},{value:"20",label:"20"}','frame_rate:[{value:"default",label:"Auto"},{value:"10",label:"10"},{value:"12",label:"12"},{value:"15",label:"15"},{value:"20",label:"20"}')
if(!v.includes('{value:"15",label:"15"}'))throw Error()
const orig='return Rt(e,t,r??t,a,s,i||l)}'
const code=`if(t==="frame_rate"){
 const on=a.startsWith("intro"),rate=on?a.slice(5):a;
 const opts=on?s.map(x=>x.value==="default"?x:{...x,value:"intro"+x.value}):s;
 return '<div style="display:grid;gap:8px;justify-items:end">'+Rt(e,t,r??t,a,opts,i||l)+'<label style="display:flex;align-items:center;gap:8px;cursor:pointer" title="Escolha um limite numérico para ativar"><input type="checkbox" role="switch" data-intro-vodka style="appearance:auto;accent-color:#09cecd;width:17px;height:17px" '+(on?'checked ':'')+(i||l||rate==="default"?'disabled':'')+'>Intro a 30 FPS por 15 s</label></div>'
}return Rt(e,t,r??t,a,s,i||l)}
document.addEventListener("change",ev=>{if(!ev.target.matches("[data-intro-vodka]"))return;
 const rate=R("frame_rate").replace(/^intro/,"");
 if(["10","12","15","20","30","40","60","120"].includes(rate)){$t("frame_rate",(ev.target.checked?"intro":"")+rate);S.drawSettingsTabContent()}
});`
if(v.split(orig).length!==2)throw Error()
v=v.replace(orig,()=>code)
fs.writeFileSync("dist/ui.mjs",v)
fs.writeFileSync("dist/ui.br",z.brotliCompressSync(Buffer.from(v)))


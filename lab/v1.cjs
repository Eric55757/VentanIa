const fs=require('fs'), z=require('zlib'),assert=require('assert')
const b=fs.readFileSync('base/VentanIa Launcher.exe')
let v=z.brotliDecompressSync(b.subarray(0xe9869b,0xe9869b+b.readUInt32LE(0xf12b40))).toString()
console.log(v.match(/.{24}V[oO][dD][kK][aA].{28}/g).filter(x=>/contin|skuza|[Vv]odka|[Vv]odk[aA]/.test(x)).slice(-12))
v=v.replaceAll('0.9.4','1.0.1').replaceAll('vodka.exe','ventania.exe').replaceAll('vodka\\.exe','ventania\\.exe').replaceAll('VODKA','VentanIa').replaceAll('Vodka','VentanIa').replaceAll('||"vodka",','||"ventania",').replaceAll('?"vodka-":','?"ventania-":')
v=v.replace('Continuação independente do VentanIa','VentanIa 1.0.1 · Créditos a skuza e colaboradores').replaceAll('vodka-win64','ventania-win64')
v+=String.raw`
;(()=>{
const brand=s=>s.replace(/(?<![\w.\\/])vodka\.exe\b/gi,"ventania.exe").replace(/(?<![\w.\\/])vodka(?![\w.\\/:-])/gi,"VentanIa");
function clean(n){
 if(n.nodeType===3){const s=brand(n.data);if(s!==n.data)n.data=s;return}
 if(n.nodeType!==1||n.matches('script,style,textarea,input,pre,code,[contenteditable]'))return;
 for(const key of ['title','aria-label','placeholder'])if(n.hasAttribute(key)){const t=n.getAttribute(key),s=brand(t);if(t!==s)n.setAttribute(key,s)}
 for(const c of n.childNodes)clean(c)
}
function init(){clean(document.body);new MutationObserver(ms=>{for(const m of ms){if(m.type==='childList'){for(const n of m.addedNodes)clean(n)}else clean(m.target)}}).observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['title','aria-label','placeholder']})}
if(document.body)init();else document.addEventListener('DOMContentLoaded',init)
})();`
assert(v.includes('data-intro-vodka')&&v.includes('ventania.exe'))
fs.writeFileSync('work/v1.mjs',v)
fs.writeFileSync('work/v1.br',z.brotliCompressSync(Buffer.from(v)))

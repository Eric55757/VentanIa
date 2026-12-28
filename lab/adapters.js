function vxPanel(){
const docs={
mesh:["Mesh shaders","GPU","Build geometry in groups of vertices and triangles on the GPU.","Native uses the GPU directly. Auto checks hardware support. Emulated uses a compute shader path for compatible older GPUs. Emulation adds GPU work and can increase memory use."],
avx:["AVX2","CPU","Processes several numbers in one CPU instruction. This engine targets x86-64-v3, which includes AVX2.","The native engine requires AVX2. Auto checks CPU support. Emulated translates instructions for older processors. AVX and SSE4.2 are still required. Translation can increase CPU time."],
asyncCompute:["Async compute","GPU","Allows compute work to overlap with graphics rendering.","Leave on for throughput. Try off if the graphics driver crashes or frame pacing gets worse."],
dlssInt8:["DLSS INT8","GPU","Selects reduced precision for supported NVIDIA DLSS workloads.","On compatible RTX 20 and 30 cards this can reduce GPU work. Off returns to stock FP16. It cannot enable DLSS on an unsupported GPU."],
lazyPipelines:["Compile shaders on demand","CPU / GPU","Delays pipeline creation until the game needs each pipeline.","Can shorten startup. Expect more stutter when visiting new areas. Leave off for smoother traversal."],
allowTearing:["Allow tearing","DISPLAY","Allows frames to be displayed without waiting for a refresh when presentation settings permit it.","May reduce input latency with VSync off. Disable if you see horizontal breaks in the image."],
steadierSound:["Steadier sound","AUDIO / CPU","Decodes audio ahead of playback to tolerate brief CPU stalls.","Can reduce audio dropouts. Buffering can add audio delay and does not increase the rendering frame rate."],
gpuCrashDiagnostics:["GPU crash diagnostics","GPU","Collects extra information when the graphics driver fails.","Enable for troubleshooting. Logging can lower frame rate slightly. This does not repair missing GPU features."]
};
let root=document.createElement("section");root.className="vx-area";
const desc=k=>{const [name,unit,info,impact]=docs[k];return '<span class="vx-tag"><span class="vx-symbol">&#xE946;</span>'+unit+'</span><div class="vx-head">'+name+'</div><p>'+info+'</p><hr><span class="vx-tag">Performance & compatibility</span><p>'+impact+'</p>'};
let selected=docs[vxPanel.last]?vxPanel.last:"mesh";
root.innerHTML='<div class="vx-title"><div class="vx-head"><span class="vx-symbol">&#xE950;</span>Adapters</div><p>Choose a feature to see how it affects your PC. Changes apply on the next launch.</p></div><div><div class="vx-card"></div><div class="vx-card"><div class="vx-tag">Device settings</div>'+Object.keys(docs).slice(2).map(k=>{let item=Ot.find(x=>x.key===k);return item?'<div data-vx="'+k+'">'+go({...item,label:docs[k][0]})+'</div>':""}).join("")+'</div></div><aside class="vx-detail" aria-live="polite"></aside>';
function show(k){vxPanel.last=k;root.querySelector(".vx-detail").innerHTML=desc(k);for(const btn of root.querySelectorAll(".vx-help"))btn.setAttribute("aria-pressed",String(btn.dataset.vx===k))}
labPanel(root,show);show(selected);
for(const ev of ["pointerover","focusin","click"])root.addEventListener(ev,e=>{let k=e.target.closest("[data-vx]")?.dataset.vx;if(k&&vxPanel.last!==k)show(k)});
return root
}

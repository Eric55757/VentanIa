function labModes(){
 let m={avx:"native",mesh:"native"};
 try{let saved=JSON.parse(localStorage.getItem("ventania.lab.adapters.v1"));for(let k of ["avx","mesh"])if(["native","auto","emulated"].includes(saved?.[k]))m[k]=saved[k]}catch{}
 return m
}
function labConfig(cfg,kind){
 const modes=labModes(),file=cfg.paths.larpExe;
 const base=file.slice(0,Math.max(file.lastIndexOf("/"),file.lastIndexOf("\\"))+1);
 if(!base||file.slice(base.length).toLowerCase()!=="ventania.exe")throw Error("Select ventania.exe from the VentanIa Lab folder in Launcher settings.");
 const code=modes.avx[0]+modes.mesh[0];
 if(code==="nn"||kind!=="play")return {...cfg,paths:{...cfg.paths,larpExe:base+"ventania.exe"}};
 return {...cfg,launch:{...cfg.launch,console:"series-s"},paths:{...cfg.paths,larpExe:base+"Adapters\\lab-"+code+".exe"}};
}
function labPanel(root,show){
 const modes=labModes();
 const box=root.querySelector(".vx-card");
 box.innerHTML='<div class="vx-tag">CPU & GPU modes</div>'+["mesh","avx"].map(k=>'<label data-vx="'+k+'" class="vx-help" style="gap:10px;flex-wrap:wrap"><span>'+(k==="avx"?"AVX2":"Mesh Shaders")+'</span><select style="font:600 15px Segoe UI;color:var(--fg);background:var(--surface);padding:8px 12px;border:2px solid var(--border-strong);width:160px" id="lab-'+k+'">'+["auto","native","emulated"].map(v=>'<option value="'+v+'" '+(modes[k]===v?'selected':'')+'>'+v[0].toUpperCase()+v.slice(1)+'</option>').join("")+'</select></label>').join("")+'<div style="border-top:1px solid var(--border-strong);padding:14px 0 4px" aria-live="polite"><strong id="lab-engine"></strong><p id="lab-info"></p></div>';
 function status(){
 const native=modes.avx==="native"&&modes.mesh==="native";
 box.querySelector("#lab-engine").textContent=native?"Play · VentanIa Lab":"Play · Compatibility / Series S 1.0.2.1";
 box.querySelector("#lab-info").textContent=native?"Native CPU and GPU. Keeps custom FPS limits and 30 FPS during the intro and on the map.":"Direct launch with separate saves and cache. Auto detects support. Custom caps, the optional 15-second intro and the map boost also work here. Select Native for both to return to the original Lab engine.";
 }
 for(const k of ["mesh","avx"]){
 let select=box.querySelector("#lab-"+k);
 select.onchange=ev=>{ev.stopPropagation();let next={...modes,[k]:select.value};
 try{localStorage.setItem("ventania.lab.adapters.v1",JSON.stringify(next));modes[k]=select.value;status();show(k)}catch{select.value=modes[k];box.querySelector("#lab-info").textContent="Could not save your change."}};
 }
 status()
}

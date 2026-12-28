using System;
using System.IO;
using System.Diagnostics;
using System.Text.RegularExpressions;
using System.Text;
using System.Runtime.InteropServices;
using System.ComponentModel;

class LabAdapter {
 [DllImport("kernel32.dll",SetLastError=true)] static extern IntPtr CreateJobObject(IntPtr attrs,string name);
 [DllImport("kernel32.dll",SetLastError=true)] static extern bool SetInformationJobObject(IntPtr job,int kind,IntPtr info,uint size);
 [DllImport("kernel32.dll",SetLastError=true)] static extern bool AssignProcessToJobObject(IntPtr job,IntPtr process);
 [DllImport("kernel32.dll")] static extern IntPtr GetCurrentProcess();
 // Hold the only job handle for the bridge lifetime. Its children inherit
 // membership, not the handle. Terminating the bridge closes the job.
 static void BindLifetime(){
  if(IntPtr.Size!=8)throw new PlatformNotSupportedException("Windows x64 required");
  IntPtr job=CreateJobObject(IntPtr.Zero,null);
  if(job==IntPtr.Zero)throw new Win32Exception();
  const int size=144; // JOBOBJECT_EXTENDED_LIMIT_INFORMATION, x64
  var info=Marshal.AllocHGlobal(size);
  try{
   Marshal.Copy(new byte[size],0,info,size);
   Marshal.WriteInt32(info,16,0x2000); // JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
   if(!SetInformationJobObject(job,9,info,size)||!AssignProcessToJobObject(job,GetCurrentProcess()))
    throw new Win32Exception();
  }finally{Marshal.FreeHGlobal(info);}
 }

 static string Mode(char c){return c=='a'?"auto":c=='n'?"native":"emulated";}
 static int Main(string[] args){
 try{
 string here=Path.GetFullPath(Path.Combine(AppDomain.CurrentDomain.BaseDirectory,@"..\Compatibility\runtime"));
 string stem=Path.GetFileNameWithoutExtension(System.Reflection.Assembly.GetExecutingAssembly().Location).ToLowerInvariant();
 if(!Regex.IsMatch(stem,@"^lab-[ane][ane]$"))throw new Exception("Invalid adapter selection");
 string cpu=Mode(stem[4]),mesh=Mode(stem[5]);
 string dir=Environment.GetEnvironmentVariable("LARP_GAME_DIR");
 foreach(string arg in args)if(Path.GetFileName(arg).Equals("game_scarlett_master.exe",StringComparison.OrdinalIgnoreCase)&&Path.IsPathRooted(arg))dir=Path.GetDirectoryName(arg);
 if(String.IsNullOrEmpty(dir)||!Path.IsPathRooted(dir))throw new Exception("Game folder missing");
 string game=Path.Combine(dir,"game_scarlett_master.exe");
 if(!File.Exists(game))throw new Exception("Game image missing: "+game);
 string engine=Path.Combine(here,"vodka.exe");
 if(!File.Exists(engine)||!Directory.Exists(Path.Combine(here,"shader-replace")))throw new Exception("Missing compatibility runtime or shaders.");
 string profile=Path.GetFullPath(Path.Combine(here,"..","LabData"));
 var p=new ProcessStartInfo(engine,"run \""+game+"\" --execute --console series-s");
 p.WorkingDirectory=here;p.UseShellExecute=false;p.CreateNoWindow=true;
 var env=p.EnvironmentVariables;
 env["SP_CPU"]=cpu;env["SP_MESH"]=mesh;
 env["LARP_MESHEMU"]=mesh=="native"?"0":mesh=="emulated"?"1":"auto";
 if(mesh!="native")env["LARP_MESH_CORNER"]="1";
 else env.Remove("LARP_MESH_CORNER");
 env.Remove("SP_LUID");
 env["LARP_SHADER_REPLACE"]=Path.Combine(here,"shader-replace");
 env["LARP_FSR_PATH"]=Path.Combine(here,"fsr");
 env["LARP_MNK_BINDINGS"]=Path.Combine(here,"bindings.ini");
 env["LARP_GAME_DIR"]=dir;
 env["LARP_CACHE_DIR"]=Directory.CreateDirectory(Path.Combine(profile,"cache",stem)).FullName;
 string src=env["LARP_DATA_DIR"];
 string data=Directory.CreateDirectory(Path.Combine(profile,"data")).FullName;
 env["LARP_DATA_DIR"]=data;
 env["VODKA_LOG_DIR"]=Directory.CreateDirectory(Path.Combine(profile,"logs")).FullName;
 env.Remove("LARP_FRAME_RATE");
 env.Remove("VENTANIA_FPS");
 env.Remove("VENTANIA_INTRO");
 BindLifetime();
 if(!String.IsNullOrEmpty(src)){
  string ini=Path.Combine(src,"7952987A","settings.ini");
  if(File.Exists(ini)){
   string settings=Regex.Replace(File.ReadAllText(ini),@"(?im)^\s*frame_rate\s*=\s*(intro)?(\w+)[^\r\n]*",m=>{
    string val=m.Groups[2].Value;
    if(Regex.IsMatch(val,"^(10|12|15|20|24|25|28|30|40|60|120)$")){
     env["VENTANIA_FPS"]=val;
     env["VENTANIA_INTRO"]=m.Groups[1].Success?"1":"0";
     return "frame_rate = "+val;
    }
    return "frame_rate = default";
   });
   string title=Directory.CreateDirectory(Path.Combine(data,"7952987A")).FullName;
   File.WriteAllText(Path.Combine(title,"settings.ini"),settings,new UTF8Encoding(false));
  }
 }
 string line="VentanIa Lab | SP_CPU="+cpu+" SP_MESH="+mesh+" LARP_MESHEMU="+env["LARP_MESHEMU"]+" | Series S | FPS="+(env["VENTANIA_FPS"]??"auto")+" intro="+(env["VENTANIA_INTRO"]??"0");
 Console.Error.WriteLine(line);
 File.AppendAllText(Path.Combine(profile,"adapters.log"),DateTime.Now.ToString("s")+" "+line+Environment.NewLine);
 p.RedirectStandardError=true;
 using(var child=Process.Start(p)){
  string msg;
  while((msg=child.StandardError.ReadLine())!=null){
   if(msg.StartsWith("VentanIa Lab |")){
    Console.Error.WriteLine(msg);
    File.AppendAllText(Path.Combine(profile,"adapters.log"),DateTime.Now.ToString("s")+" "+msg+Environment.NewLine);
   }else if(msg.Contains("ERROR")||msg.Contains("panicked")||msg.Contains("fps=")||msg.Contains("Error:"))Console.Error.WriteLine(msg);
  }
  child.WaitForExit();return child.ExitCode;
 }
 }catch(Exception e){Console.Error.WriteLine("VentanIa Lab: "+e.Message);return 1;}
 }}

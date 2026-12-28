using System;
using System.IO;
using System.Diagnostics;
using System.Text.RegularExpressions;
using System.Text;

class LabAdapter {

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
 if(!String.IsNullOrEmpty(src)){
  string ini=Path.Combine(src,"7952987A","settings.ini");
  if(File.Exists(ini)){
   string settings=Regex.Replace(File.ReadAllText(ini),@"(?im)^\s*frame_rate\s*=\s*(?:intro)?(\w+)[^\r\n]*",m=>{
    string val=m.Groups[1].Value;
    return "frame_rate = "+(Regex.IsMatch(val,"^(20|24|25|28|30|40|60)$")?val:"default");
   });
   string title=Directory.CreateDirectory(Path.Combine(data,"7952987A")).FullName;
   File.WriteAllText(Path.Combine(title,"settings.ini"),settings,new UTF8Encoding(false));
  }
 }
 string line="VentanIa Lab | SP_CPU="+cpu+" SP_MESH="+mesh+" LARP_MESHEMU="+env["LARP_MESHEMU"]+" | Series S";
 Console.Error.WriteLine(line);
 File.AppendAllText(Path.Combine(profile,"adapters.log"),DateTime.Now.ToString("s")+" "+line+Environment.NewLine);
 using(var child=Process.Start(p)){child.WaitForExit();return child.ExitCode;}
 }catch(Exception e){Console.Error.WriteLine("VentanIa Lab: "+e.Message);return 1;}
 }}

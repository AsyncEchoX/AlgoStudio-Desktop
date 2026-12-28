using System;
using System.IO;
using System.Linq;
using System.Diagnostics;
using System.Reflection;
using System.Threading;
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Windows.Forms;
using Microsoft.Win32;
using System.Collections.Generic;
using System.Text;

[assembly: AssemblyProduct("AlgoStudio")]
[assembly: AssemblyCompany("AlgoStudio")]
[assembly: AssemblyVersion(Package.Version + ".0")]
[assembly: AssemblyFileVersion(Package.Version + ".0")]
[assembly: AssemblyInformationalVersion(Package.Version)]
[assembly: ComVisible(false)]

internal static class Product {
    internal const string Name = "AlgoStudio 算法实验室";
    internal const string Website = "https://github.com/AsyncEchoX/AlgoStudio-Desktop";
    internal const string Bin = "AlgoStudio.exe";
    internal const string Remove = "Uninstall.exe";
    internal const string MutexName = Scope.MutexName;
    internal const string RegBase = Scope.RegBase;
    internal const string RegName = Scope.RegName;
    internal static readonly string Self = Assembly.GetExecutingAssembly().Location;
    internal static readonly string Base = Path.GetFullPath(Scope.Programs);
    internal static readonly string Dest = Path.Combine(Base,"AlgoStudio");
    internal static readonly string App = Path.Combine(Dest,Bin);
    internal static readonly string Uninstaller = Path.Combine(Dest,Remove);

    internal static void Require(bool ok,string message) {
        if(!ok) throw new InvalidOperationException(message);
    }
    internal static void Lock(Mutex mutex) {
        try { Require(mutex.WaitOne(0),"另一个安装或卸载正在进行，请稍后重试。"); }
        catch(AbandonedMutexException) { /* The previous process ended. We now own the lock. */ }
    }
    internal static bool Same(string a,string b) {
        return !String.IsNullOrWhiteSpace(a) && !String.IsNullOrWhiteSpace(b)
            && String.Equals(Path.GetFullPath(a),Path.GetFullPath(b),StringComparison.OrdinalIgnoreCase);
    }
    internal static string Under(string dir,string relative) {
        string s=relative.Replace('/','\\');
        Require(s.Length>0 && !Path.IsPathRooted(s) && !s.Contains(":") &&
            s.Split('\\').All(p => p.Length>0 && p!="." && p!=".." && !p.EndsWith(" ") &&
                !p.EndsWith(".") && p.IndexOfAny(Path.GetInvalidFileNameChars())<0),"安装文件包含无效路径。");
        string result=Path.GetFullPath(Path.Combine(dir,s));
        Require(result.StartsWith(Path.GetFullPath(dir).TrimEnd('\\')+"\\",StringComparison.OrdinalIgnoreCase),
                "目标不在选定的安装目录内。");
        return result;
    }
    internal static void NoLink(string path) {
        if(Directory.Exists(path)||File.Exists(path))
            Require((File.GetAttributes(path)&FileAttributes.ReparsePoint)==0,"请勿将程序安装到链接或目录联接中。");
    }
    internal static void CheckTree(string root) {
        NoLink(root);
        foreach(var item in new DirectoryInfo(root).EnumerateFileSystemInfos()) {
            Require((item.Attributes&FileAttributes.ReparsePoint)==0,"程序目录中存在文件链接，操作已停止。");
            if((item.Attributes&FileAttributes.Directory)!=0) CheckTree(item.FullName);
        }
    }
    internal static void CheckInstall(string folder) {
        Require(Same(folder,Dest),"安装位置无效。");
        NoLink(Base);
        NoLink(folder);
        var cfg=Under(folder,"app/AlgoStudio.cfg");
        NoLink(Path.GetDirectoryName(cfg));
        NoLink(cfg);
        NoLink(Under(folder,Bin));
        Require(File.Exists(Under(folder,Bin))&&File.Exists(cfg)&&
            File.ReadAllText(cfg).Contains("app.mainclass=cn.algostudio.desktop.Launcher"),
            "安装位置已被其他内容占用，未覆盖任何文件。");
    }
    internal static void MoveProgram(string source,string target) {
        Require(Same(Path.GetDirectoryName(source),Base)&&Same(Path.GetDirectoryName(target),Base)&&
            (Same(source,Dest)||Same(target,Dest)),"无效的程序目录。");
        NoLink(Base);
        NoLink(source);
        Require(!Directory.Exists(target)&&!File.Exists(target),"目标目录已存在。");
        Directory.Move(source,target);
    }
    internal static Stream Resource(string name) {
        var stream=Assembly.GetExecutingAssembly().GetManifestResourceStream(name);
        Require(stream!=null,"安装资源不完整，请重新下载安装程序。");
        return stream;
    }
    internal static string Digest(Stream stream) {
        using(var sha=SHA256.Create())
            return BitConverter.ToString(sha.ComputeHash(stream)).Replace("-","").ToLowerInvariant();
    }
    internal static string Digest(string path) {
        using(var stream=File.OpenRead(path))return Digest(stream);
    }
    internal static Dictionary<string,string> Manifest() {
        var result=new Dictionary<string,string>(StringComparer.OrdinalIgnoreCase);
        using(var reader=new StreamReader(Resource("files.tsv"),Encoding.UTF8)){
            string line;
            while((line=reader.ReadLine())!=null){
                int n=line.IndexOf('\t');
                Require(n==64,"文件清单格式错误。");
                string rel=line.Substring(n+1);
                Under(Dest,rel);
                result.Add(rel,line.Substring(0,n));
            }
        }
        Require(result.ContainsKey(Bin)&&result.ContainsKey("runtime/bin/java.exe")&&
            result.ContainsKey("app/AlgoStudio.cfg")&&result.ContainsKey("app/algo-desktop-"+Package.Version+".jar")&&
            result.ContainsKey("cpp/bin/g++.exe")&&result.ContainsKey("cpp/bin/gdb.exe")&&
            result.ContainsKey("cpp/bin/python.exe")&&result.ContainsKey("cpp/algostudio-lessons.exe"),"程序文件清单不完整。");
        return result;
    }
    internal static void CheckIdle(bool ask,bool allowClose) {
        var running=new List<Process>();
        try {
            foreach(Process p in Process.GetProcessesByName("AlgoStudio")) {
                bool match=false;
                try { match=Same(p.MainModule.FileName,App); } catch { }
                if(match)running.Add(p);else p.Dispose();
            }
            if(running.Count==0)return;
            if(ask&&!allowClose) allowClose=MessageBox.Show(
                "即将正常关闭当前安装的 AlgoStudio，程序会保存学习记录。正在运行的调试或练习会结束。继续吗？",
                Name,MessageBoxButtons.YesNo,MessageBoxIcon.Question,MessageBoxDefaultButton.Button2)==DialogResult.Yes;
            Require(allowClose,"请保存工作并退出 AlgoStudio 后重试。");
            foreach(var p in running)if(!p.HasExited&&p.MainWindowHandle!=IntPtr.Zero)p.CloseMainWindow();
            foreach(var p in running)
                Require(p.HasExited||p.WaitForExit(20000),"程序仍在运行。请正常关闭窗口后重试。");
        } finally {
            foreach(var p in running)p.Dispose();
        }
    }
    internal static string[] Links() {
        return Scope.LinkDirectories()
            .Where(p=>!String.IsNullOrWhiteSpace(p)&&Path.IsPathRooted(p))
            .Select(p=>Path.Combine(p,Name+".lnk")).ToArray();
    }
    // Never modify a shortcut with a different target, including similarly named apps.
    internal static void Shortcut(string path,bool create) {
        Require(Links().Any(p=>Same(p,path)),"快捷方式路径无效。");
        if(!create&&!File.Exists(path))return;
        NoLink(path);
        dynamic shell=Activator.CreateInstance(Type.GetTypeFromProgID("WScript.Shell",true));
        dynamic link=null;
        try {
            link=shell.CreateShortcut(path);
            if(File.Exists(path)&&!Same((string)link.TargetPath,App))return;
            if(create){
                link.TargetPath=App;
                link.Arguments="";
                link.WorkingDirectory=Dest;
                link.Description="Java 21、C++20 和 Python 3.14 算法动画和调试";
                link.IconLocation=App+",0";
                link.WindowStyle=1;
                link.Save();
            }else File.Delete(path);
        }finally{
            if(link!=null)Marshal.FinalReleaseComObject(link);
            Marshal.FinalReleaseComObject(shell);
        }
    }
    internal static void CheckRegistry() {
        using(var k=Registry.CurrentUser.OpenSubKey(RegBase+"\\"+RegName)){
            if(k!=null)Require(Same(k.GetValue("InstallLocation","") as string,Dest),
                "检测到另一个同名安装项，现有配置未修改。");
        }
    }
    internal static void Unregister(){
        CheckRegistry();
        using(var parent=Registry.CurrentUser.OpenSubKey(RegBase,true))
            if(parent!=null)parent.DeleteSubKey(RegName,false);
    }
    internal static void Register() {
        CheckRegistry();
        using(var k=Registry.CurrentUser.CreateSubKey(RegBase+"\\"+RegName)){
            k.SetValue("InstallLocation",Dest);
            k.SetValue("DisplayName",Name);
            k.SetValue("DisplayVersion",Package.Version);
            k.SetValue("Publisher","AlgoStudio");
            k.SetValue("DisplayIcon",App+",0");
            k.SetValue("URLInfoAbout",Website);
            k.SetValue("UninstallString","\""+Uninstaller+"\"");
            k.SetValue("QuietUninstallString","\""+Uninstaller+"\" --quiet");
            k.SetValue("EstimatedSize",(int)(Package.Size/1024),RegistryValueKind.DWord);
            k.SetValue("InstallDate",DateTime.Now.ToString("yyyyMMdd",System.Globalization.CultureInfo.InvariantCulture));
            k.SetValue("NoModify",1,RegistryValueKind.DWord);
            k.SetValue("NoRepair",1,RegistryValueKind.DWord);
        }
    }
}

using System;
using System.IO;
using System.Reflection;
using System.Windows.Forms;
using System.Linq;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

[assembly: AssemblyTitle("卸载 AlgoStudio")]
[assembly: AssemblyDescription("卸载当前用户安装的 AlgoStudio，保留学习数据")]

internal static class Uninstall {
    [STAThread]
    static int Main(string[] args) {
        bool quiet=args.Contains("--quiet");
        try {
            Application.EnableVisualStyles();
            bool worker=args.Length>=2 && args[0]=="--finish";
            if(!worker) {
                Product.Require(args.Length==0 || (args.Length==1 && quiet),"无效的卸载参数。");
                Product.Require(Product.Same(Product.Self,Product.Uninstaller),"请从 Windows 设置或安装目录卸载。");
                Product.CheckInstall(Product.Dest);
                Product.CheckRegistry();
                if(!quiet && MessageBox.Show("要卸载当前用户安装的 AlgoStudio "+
                    Package.Version+" 吗？\n\n将保留学习记录、笔记、草稿、旧版副本及修改过的文件。",
                    Product.Name,MessageBoxButtons.YesNo,MessageBoxIcon.Question,
                    MessageBoxDefaultButton.Button2)!=DialogResult.Yes)return 2;
                // A running PE image cannot delete itself. Run a verified copy in the user temp folder.
                string copy=Product.Under(Path.GetTempPath(),"AlgoStudio-remove-"+Guid.NewGuid().ToString("N")+".exe");
                File.Copy(Product.Self,copy,false);
                Product.Require(Product.Digest(copy)==Product.Digest(Product.Self),"临时卸载文件校验失败。");
                using(var current=Process.GetCurrentProcess())
                using(Process.Start(new ProcessStartInfo(copy,"--finish "+current.Id+(quiet?" --quiet":"")){
                    WorkingDirectory=Path.GetTempPath(),UseShellExecute=false
                })){}
                return 0;
            }
            Product.Require(Product.Same(Path.GetDirectoryName(Product.Self),Path.GetTempPath().TrimEnd('\\'))&&
                Path.GetFileName(Product.Self).StartsWith("AlgoStudio-remove-",StringComparison.Ordinal),"无效的卸载路径。");
            int pid;
            Product.Require(int.TryParse(args[1],out pid)&&pid>0,"无效的进程编号。");
            try {
                using(var parent=Process.GetProcessById(pid))
                    Product.Require(parent.WaitForExit(10000),"请稍后重试。");
            } catch(ArgumentException){ /* The launcher already exited. */ }
            using(var mutex=new Mutex(false,Product.MutexName)) {
                Product.Lock(mutex);
                try {
                    Product.CheckInstall(Product.Dest);
                    Product.CheckTree(Product.Dest);
                    Product.CheckRegistry();
                    Product.Require(Product.Digest(Product.Uninstaller)==Product.Digest(Product.Self),"卸载版本已变化，请重试。");
                    Product.CheckIdle(!quiet,false);
                    RemoveVerified();
                } finally {mutex.ReleaseMutex();}
            }
            if(!quiet)MessageBox.Show("已卸载 AlgoStudio。学习记录仍保存在本机。"+
                (Directory.Exists(Product.Dest)?"\n保留了新增或修改过的文件。":""),
                Product.Name,MessageBoxButtons.OK,MessageBoxIcon.Information);
            return 0;
        }catch(Exception ex){
            if(quiet)Console.Error.WriteLine(ex.Message);
            else MessageBox.Show(ex.Message,Product.Name,MessageBoxButtons.OK,MessageBoxIcon.Warning);
            return 1;
        }
    }

    static void RemoveVerified(){
        var manifest=Product.Manifest();
        var folders=new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        var list=new List<string>();
        foreach(var f in manifest){
            string file=Product.Under(Product.Dest,f.Key);
            if(File.Exists(file)&&Product.Digest(file)==f.Value)list.Add(file);
            for(string parent=Path.GetDirectoryName(file);!Product.Same(parent,Product.Dest);parent=Path.GetDirectoryName(parent))
                folders.Add(parent);
        }
        // Keep the identifying launcher and configuration until other files are gone.
        foreach(var file in list.OrderBy(p=>Product.Same(p,Product.App)||Product.Same(p,Product.Under(Product.Dest,"app/AlgoStudio.cfg"))))
            File.Delete(file);
        foreach(var link in Product.Links())Product.Shortcut(link,false);
        Product.Unregister();
        File.Delete(Product.Uninstaller);
        folders.Add(Product.Dest);
        foreach(string path in folders.OrderByDescending(p=>p.Length)){
            if(Directory.Exists(path)&&!Directory.EnumerateFileSystemEntries(path).Any())Directory.Delete(path,false);
        }
    }
}
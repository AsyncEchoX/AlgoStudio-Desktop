using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Compression;
using System.Diagnostics;
using System.Drawing;
using System.Linq;
using System.Reflection;
using System.Threading;
using System.Windows.Forms;

[assembly: AssemblyTitle("AlgoStudio 安装程序")]
[assembly: AssemblyDescription("AlgoStudio 算法实验室 · Windows x64 用户安装程序")]

internal static class Setup {
    [STAThread]
    static int Main(string[] args) {
        bool quiet=args.Contains("--quiet") || args.Contains("--verify");
        try {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            if(args.Length==1 && args[0]=="--verify") {
                Inspect(null,delegate { });
                return 0;
            }
            if(args.Length>0 && (!args.Contains("--quiet") || args.Any(a => a!="--quiet" && a!="--close-running")))
                throw new ArgumentException("用法：--verify 或 --quiet [--close-running]");
            using(var mutex=new Mutex(false,Product.MutexName)) {
                Product.Lock(mutex);
                try {
                    if(quiet) Install(false,args.Contains("--close-running"),delegate { });
                    else using(var form=new SetupForm()) {
                        Application.Run(form);
                        return form.Result;
                    }
                } finally { mutex.ReleaseMutex(); }
            }
            return 0;
        } catch(Exception ex) {
            if(quiet) Console.Error.WriteLine(ex.Message);
            else MessageBox.Show(ex.Message,Product.Name,MessageBoxButtons.OK,MessageBoxIcon.Error);
            return 1;
        }
    }

    // A null target performs a read-only integrity check of every payload entry.
    static void Inspect(string target,Action<int,string> report) {
        report(1,"正在核对安装包的 SHA-256 校验值");
        var files=Product.Manifest();
        using(var stream=Product.Resource("payload.zip")) {
            Product.Require(Product.Digest(stream)==Package.Hash,"安装包校验失败，请重新下载。");
            stream.Position=0;
            using(var zip=new ZipArchive(stream,ZipArchiveMode.Read)) {
                const string prefix="AlgoStudio/";
                int count=files.Count,last=0;
                foreach(var e in zip.Entries) {
                    Product.Require(e.FullName.StartsWith(prefix,StringComparison.Ordinal),"无效的压缩包路径。");
                    string rel=e.FullName.Substring(prefix.Length);
                    if(rel.Length==0)continue;
                    if(rel.EndsWith("/",StringComparison.Ordinal)){
                        Product.Under(target??Product.Dest,rel.TrimEnd('/'));
                        continue;
                    }
                    string path=Product.Under(target??Product.Dest,rel);
                    Product.Require(files.ContainsKey(rel),"安装清单中不存在该文件。");
                    string expected=files[rel];
                    Product.Require(files.Remove(rel),"重复的文件名。");
                    using(var input=e.Open()) {
                        if(target==null) Product.Require(Product.Digest(input)==expected,"安装资源校验失败。");
                        else {
                            Directory.CreateDirectory(Path.GetDirectoryName(path));
                            using(var output=new FileStream(path,FileMode.CreateNew,FileAccess.ReadWrite,FileShare.None)){
                                input.CopyTo(output);
                                output.Position=0;
                                Product.Require(output.Length==e.Length && Product.Digest(output)==expected,
                                    "写入后校验失败，请检查磁盘空间。");
                            }
                        }
                    }
                    int pct=5+((count-files.Count)*88/count);
                    if(last!=pct){last=pct;report(pct,"正在解压并校验文件   "+(count-files.Count)+" / "+count);}
                }
                Product.Require(files.Count==0,"安装包缺少程序文件。");
            }
        }
        using(var input=Product.Resource("uninstaller.exe")) {
            Product.Require(Product.Digest(input)==Package.UninstallHash,"卸载组件校验失败。");
            if(target!=null) {
                input.Position=0;
                using(var output=new FileStream(Product.Under(target,Product.Remove),FileMode.CreateNew,FileAccess.Write))
                    input.CopyTo(output);
                Product.Require(Product.Digest(Product.Under(target,Product.Remove))==Package.UninstallHash,"卸载组件写入失败。");
            }
        }
    }
    internal static string Install(bool ask,bool close,Action<int,string> report) {
        Product.NoLink(Product.Base);
        Directory.CreateDirectory(Product.Base);
        if(Directory.Exists(Product.Dest)) Product.CheckInstall(Product.Dest);
        Product.Require(!File.Exists(Product.Dest),"目标位置已存在同名文件。");
        Product.CheckRegistry();
        Product.Require(new DriveInfo(Path.GetPathRoot(Product.Base)).AvailableFreeSpace>Package.Size+67108864L,
            "可用空间不足。请至少保留 2 GB 后再试。");
        string token=Guid.NewGuid().ToString("N");
        string stage=Product.Under(Product.Base,".AlgoStudio-stage-"+token);
        string previous=Product.Under(Product.Base,"AlgoStudio.previous-"+DateTime.Now.ToString("yyyyMMdd-HHmmss")+"-"+token.Substring(0,6));
        bool saved=false,installed=false;
        var createdLinks=new List<string>();
        Product.Require(!Directory.Exists(stage),"安装临时目录已存在。");
        Directory.CreateDirectory(stage);
        Product.NoLink(stage);
        try {
            Inspect(stage,report);
            report(94,"正在检查已有安装");
            if(Directory.Exists(Product.Dest)){
                Product.CheckInstall(Product.Dest);
                Product.CheckTree(Product.Dest);
                Product.CheckIdle(ask,close);
                Product.MoveProgram(Product.Dest,previous);
                saved=true;
            }
            try {
                Product.MoveProgram(stage,Product.Dest);
                installed=true;
                Product.CheckInstall(Product.Dest);
                report(97,"正在设置桌面和开始菜单快捷方式");
                foreach(var link in Product.Links()){
                    if(!File.Exists(link)) createdLinks.Add(link);
                    Product.Shortcut(link,true);
                }
                Product.Register();
            } catch {
                try {
                    foreach(var link in createdLinks)Product.Shortcut(link,false);
                } finally {
                    if(installed)Product.MoveProgram(Product.Dest,stage);
                    if(saved)Product.MoveProgram(previous,Product.Dest);
                }
                throw;
            }
            report(100,"安装完成");
            return saved?previous:null;
        } finally {
            // Only the random directory created by this invocation is disposable.
            if(Directory.Exists(stage) && Product.Same(Path.GetDirectoryName(stage),Product.Base) &&
               Path.GetFileName(stage)==".AlgoStudio-stage-"+token){
                Product.NoLink(Product.Base);
                Product.CheckTree(stage);
                Directory.Delete(stage,true);
            }
        }
    }
}

internal sealed class SetupForm : Form {
    readonly Label title,caption,info;
    readonly Button action,cancel;
    readonly ProgressBar bar;
    bool busy,done;
    readonly Color ink=Color.FromArgb(28,44,66);
    readonly Color green=Color.FromArgb(0,112,94);
    internal int Result=2;
    internal SetupForm(){
        bool upgrade=Directory.Exists(Product.Dest);
        Text="AlgoStudio  ·  "+(upgrade?"更新":"安装");
        AutoScaleDimensions=new SizeF(96,96);
        AutoScaleMode=AutoScaleMode.Dpi;
        StartPosition=FormStartPosition.CenterScreen;
        FormBorderStyle=FormBorderStyle.FixedSingle;
        MaximizeBox=false;
        ClientSize=new Size(560,352);
        BackColor=Color.White;
        ForeColor=ink;
        Font=new Font("Microsoft YaHei UI",10);
        Icon=Icon.ExtractAssociatedIcon(Product.Self);
        var line=new Panel {Bounds=new Rectangle(0,0,560,5),BackColor=green};
        Controls.Add(line);
        var logo=new PictureBox {Image=Icon.ToBitmap(),SizeMode=PictureBoxSizeMode.Zoom,Bounds=new Rectangle(30,31,36,36)};
        Controls.Add(logo);
        title=Field(Product.Name,80,27,450,44,18,true);
        Field("版本 "+Package.Version+"    ·    Windows x64    ·    仅当前用户",32,86,490,25,10,false).ForeColor=green;
        caption=Field(upgrade?"将保留旧版程序、个人设置与学习记录。":"内置 Java 21、C++20 和 Python 3.14，可离线使用。",32,139,500,26,11,true);
        info=Field(Product.Dest,32,174,494,52,10,false);
        info.ForeColor=Color.FromArgb(70,88,109);
        bar=new ProgressBar {Bounds=new Rectangle(32,238,496,9),Visible=false};
        Controls.Add(bar);
        Field("建议预留 2 GB 空间",32,284,195,30,9,false).ForeColor=info.ForeColor;
        cancel=ControlButton("取消",302,94,false);
        action=ControlButton(upgrade?"更新":"安装",410,118,true);
        AcceptButton=action;
        CancelButton=cancel;
        cancel.Click+=(s,e)=>Close();
        action.Click+=(s,e)=>Start();
        FormClosing+=(s,e)=>{if(busy)e.Cancel=true;};
    }
    Label Field(string content,int x,int y,int width,int height,float size,bool bold){
        var label=new Label {Text=content,Bounds=new Rectangle(x,y,width,height),UseMnemonic=false,
            Font=new Font(Font.FontFamily,size,bold?FontStyle.Bold:FontStyle.Regular),AutoEllipsis=true};
        Controls.Add(label);
        return label;
    }
    Button ControlButton(string value,int x,int width,bool primary){
        var b=new Button {Text=value,Bounds=new Rectangle(x,274,width,42),FlatStyle=FlatStyle.Flat,
            BackColor=primary?green:Color.White,ForeColor=primary?Color.White:ink,Cursor=Cursors.Hand};
        b.FlatAppearance.BorderColor=primary?green:Color.FromArgb(206,217,222);
        Controls.Add(b);
        return b;
    }
    void Progress(int pct,string text){
        BeginInvoke((Action)(()=>{bar.Value=pct;caption.Text=text;}));
    }
    void Start(){
        if(done){
            try {Process.Start(new ProcessStartInfo(Product.App){WorkingDirectory=Product.Dest,UseShellExecute=true});Close();}
            catch(Exception ex){MessageBox.Show(this,ex.Message,Product.Name);}
            return;
        }
        if(busy)return;
        busy=true;
        bar.Visible=true;
        action.Enabled=cancel.Enabled=false;
        var worker=new Thread(()=>{
            try {
                var previous=Setup.Install(true,false,Progress);
                BeginInvoke((Action)(()=>{
                    busy=false;done=true;Result=0;
                    title.Text="AlgoStudio 已安装";
                    caption.Text="现在可以开始学习了";
                    info.Text=previous==null?Product.Dest:"旧版程序保存在 "+previous;
                    cancel.Text="关闭";
                    action.Text="启动";
                    action.Enabled=cancel.Enabled=true;
                    action.Focus();
                }));
            }catch(Exception ex){
                BeginInvoke((Action)(()=>{
                    busy=false;Result=1;bar.Visible=false;
                    caption.Text="安装未完成";
                    action.Text="重试";
                    action.Enabled=cancel.Enabled=true;
                    MessageBox.Show(this,ex.Message,Product.Name,MessageBoxButtons.OK,MessageBoxIcon.Warning);
                }));
            }
        });
        worker.SetApartmentState(ApartmentState.STA);
        worker.Start();
    }
}

class Solution:  # @4 封装本题解法。
    def simulate(self,cmd):  # @5
        fs=self.FileSystem()  # @6
        out=[]  # @7
        for row in cmd:  # @8
            op=row[0]  # @9
            path=row[1]  # @10
            if op=="mkdir":  # @11
                fs.mkdir(path)  # @12
            elif op=="add":  # @13
                fs.addContentToFile(path,row[2])  # @14
            elif op=="ls":  # @15
                out.append(fs.ls(path))  # @16
            else:  # @17
                out.append([fs.readContentFromFile(path)])  # @18
        return out  # @21
    class FileSystem:  # @23
        def __init__(self):  # @- 为每个实例独立建立路径表。
            self.files={}  # @24
            self.paths=[]  # @25
            self.seen=set()  # @26
        def remember(self,item):  # @27
            if item not in self.seen:  # @28
                self.seen.add(item)  # @29
                self.paths.append(item)  # @30
        def mkdir(self,path):  # @33
            n=len(path)  # @34
            for i in range(1,n+1):  # @35
                if i==n or path[i]=='/':  # @36
                    dir=path[:i]  # @37
                    self.remember(dir)  # @38
        def addContentToFile(self,path,content):  # @42
            self.remember(path)  # @43
            self.files[path]=self.files.get(path,"")+content  # @44
        def readContentFromFile(self,path):  # @46
            return self.files[path]  # @47
        def ls(self,path):  # @49
            if path in self.files:  # @50
                return [path.rsplit('/',1)[1]]  # @51
            names=[]  # @53
            for item in self.paths:  # @54
                cut=item.rfind('/')  # @55
                parent=item[:cut] or "/"  # @56
                if parent==path:  # @57
                    names.append(item[cut+1:])  # @58
            names.sort()  # @61
            return names  # @62
# %%
def solve(data,s):
    raw=data.words()
    data.check(len(raw)<=24,"至多二十四条操作。")
    dirs={"/"}
    files=set()
    cmd=[]
    for token in raw:
        parts=token.split(":")
        op=parts[0]
        add=op=="add"
        data.check(op in ("add","mkdir","ls","read") and len(parts)==(3 if add else 2),"操作格式错误。")
        path=parts[1]
        data.check(len(path)<=48 and ((path.startswith("/") and all(k.isascii() and k.isalpha() and k.islower() for k in path[1:].split("/"))) or (op=="ls" and path=="/")),"请使用合法的小写绝对路径。")
        text=parts[2] if add else ""
        if add:
            data.check(1<=len(text)<=24 and text.isascii() and text.isalpha() and text.islower(),"追加内容为 1 至 24 个小写字母。")
        if op=="mkdir":
            for k in range(1,len(path)+1):
                if k==len(path) or path[k]=="/":
                    data.check(path[:k] not in files,"文件不能作为目录。")
                    dirs.add(path[:k])
        elif add:
            data.check((path[:path.rfind("/")] or "/") in dirs and path not in dirs,"文件父目录必须存在且不能覆盖目录。")
            files.add(path)
        else:
            data.check(path in files or (op=="ls" and path in dirs),"找不到相应文件或目录。")
        cmd.append([op,path,text])
    return s.simulate(cmd)

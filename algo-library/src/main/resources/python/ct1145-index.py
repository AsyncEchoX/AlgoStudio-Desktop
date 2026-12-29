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
            self.children={}  # @25
        def linkName(self,path):  # @26
            cut=path.rfind('/')  # @27
            parent=path[:cut] or "/"  # @28
            name=path[cut+1:]  # @29
            self.children.setdefault(parent,set()).add(name)  # @30
        def mkdir(self,path):  # @32
            n=len(path)  # @33
            for i in range(1,n+1):  # @34
                if i==n or path[i]=='/':  # @35
                    dir=path[:i]  # @36
                    self.linkName(dir)  # @37
        def addContentToFile(self,path,content):  # @41
            self.linkName(path)  # @42
            self.files[path]=self.files.get(path,"")+content  # @43
        def readContentFromFile(self,path):  # @45
            return self.files[path]  # @46
        def ls(self,path):  # @48
            if path in self.files:  # @49
                return [path.rsplit('/',1)[1]]  # @50
            names=list(self.children.get(path,()))  # @52
            names.sort()  # @53
            return names  # @54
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

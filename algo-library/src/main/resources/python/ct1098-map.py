class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        fs=self.FileSystem()  # @6
        out=[]  # @7
        for op in ops:  # @8
            eq=op.find('=')  # @9
            if eq<0:  # @10
                out.append(fs.get(op))  # @11
            else:  # @12
                path=op[:eq]  # @13
                value=int(op[eq+1:])  # @14
                out.append(int(fs.createPath(path,value)))  # @15
        return out  # @18
    class FileSystem:  # @20
        def __init__(self):  # @- 初始化本实例。
            self.values={}  # @21
        def createPath(self,path,value):  # @22
            cut=path.rfind('/')  # @23
            parent=path[:cut]  # @24
            if path in self.values or (cut>0 and parent not in self.values):  # @25
                return False  # @26
            self.values[path]=value  # @28
            return True  # @29
        def get(self,path):  # @31
            return self.values.get(path,-1)  # @32
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=24,"至多 24 项操作。")
    for op in ops:
        path,eq,value=op.partition("=")
        data.check(len(op)<=60 and path.startswith("/") and all(k.isascii() and k.isalpha() and k.islower() for k in path[1:].split("/")),"请使用小写路径。")
        data.check(not eq or 1<=len(value)<=8 and value.isascii() and value.isdigit() and value[0]!="0","请使用正整数。")
    return s.simulate(ops)

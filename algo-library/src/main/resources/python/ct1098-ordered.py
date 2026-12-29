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
            self.keys=[]  # @21
            self.vals=[]  # @22
        def lower(self,path):  # @23
            lo=0  # @24
            hi=len(self.keys)  # @25
            while lo<hi:  # @26
                mid=(lo+hi)//2  # @27
                if self.keys[mid]<path:  # @28
                    lo=mid+1  # @29
                else:  # @30
                    hi=mid  # @31
            return lo  # @34
        def createPath(self,path,value):  # @36
            parent=path[:path.rfind('/')]  # @37
            if parent and self.get(parent)<0:  # @38
                return False  # @39
            i=self.lower(path)  # @41
            if i<len(self.keys) and self.keys[i]==path:  # @42
                return False  # @43
            self.keys.insert(i,path)  # @45
            self.vals.insert(i,value)  # @46
            return True  # @47
        def get(self,path):  # @49
            i=self.lower(path)  # @50
            return self.vals[i] if i<len(self.keys) and self.keys[i]==path else -1  # @51
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=24,"至多 24 项操作。")
    for op in ops:
        path,eq,value=op.partition("=")
        data.check(len(op)<=60 and path.startswith("/") and all(k.isascii() and k.isalpha() and k.islower() for k in path[1:].split("/")),"请使用小写路径。")
        data.check(not eq or 1<=len(value)<=8 and value.isascii() and value.isdigit() and value[0]!="0","请使用正整数。")
    return s.simulate(ops)

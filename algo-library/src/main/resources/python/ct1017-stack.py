class Solution:  # @4 封装本题解法。
    class NestedInteger:  # @5
        def __init__(self,x=None):  # @6
            self.value=x  # @7
            self.parts=[]  # @8
        def isInteger(self): return self.value is not None  # @9
        def getInteger(self): return self.value  # @10
        def getList(self): return self.parts  # @11
        def add(self,item): self.parts.append(item)  # @12
    def deserialize(self,text):  # @14
        pending=[]  # @15
        pending.append(self.NestedInteger())  # @16
        i=0  # @17
        while i<len(text):  # @18
            ch=text[i]  # @19
            if ch=='[':  # @20
                pending.append(self.NestedInteger())  # @21
                i+=1  # @22
            elif ch==']':  # @23
                item=pending.pop()  # @24
                pending[-1].add(item)  # @25
                i+=1  # @26
            elif ch==',':  # @27
                i+=1  # @28
            else:  # @29
                start=i  # @30
                if ch=='-':  # @31
                    i+=1  # @32
                while i<len(text) and text[i].isdigit():  # @34
                    i+=1  # @35
                value=int(text[start:i])  # @37
                pending[-1].add(self.NestedInteger(value))  # @38
        return pending[-1].getList()[0]  # @41
# %%
def solve(data,s):
    text=data.line()
    n=len(text)
    data.check(0<n<=80,"请输入长度至多 80 的嵌套整数。")
    nesting=i=0
    need=True
    while i<n:
        ch=text[i]
        if need:
            if ch=='[':
                nesting+=1
                i+=1
            elif ch==']' and i>0 and text[i-1]=='[':
                nesting-=1
                need=False
                i+=1
            else:
                if ch=='-':
                    i+=1
                start=i
                value=0
                while i<n and '0'<=text[i]<='9':
                    value=data.range(value*10+int(text[i]),0,1000000)
                    i+=1
                data.check(i>start,"此处需要整数或列表。")
                need=False
        else:
            data.check(nesting>0 and ch in ',]',"列表元素之间用逗号隔开，末尾用右方括号。")
            if ch==',':
                need=True
            else:
                nesting-=1
            i+=1
    data.check(not need and nesting==0,"请补全列表。")
    def show(x):
        if x.isInteger():
            return str(x.getInteger())
        return "["+",".join(show(item) for item in x.getList())+"]"
    return show(s.deserialize(text))

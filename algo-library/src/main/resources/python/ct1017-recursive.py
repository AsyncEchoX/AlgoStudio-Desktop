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
        pos=[0]  # @15
        root=self.visit(text,pos)  # @16
        return root  # @17
    def visit(self,text,pos):  # @19
        start=pos[0]  # @20
        if text[start]!='[':  # @21
            sign=1  # @22
            if text[start]=='-':  # @23
                sign=-1  # @24
                pos[0]+=1  # @25
            value=0  # @27
            while pos[0]<len(text) and text[pos[0]].isdigit():  # @28
                value=value*10+int(text[pos[0]])  # @29
                pos[0]+=1  # @30
            return self.NestedInteger(value*sign)  # @32
        group=self.NestedInteger()  # @34
        pos[0]+=1  # @35
        while text[pos[0]]!=']':  # @36
            item=self.visit(text,pos)  # @37
            group.add(item)  # @38
            if text[pos[0]]==',':  # @39
                pos[0]+=1  # @40
        pos[0]+=1  # @43
        return group  # @44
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

class Solution:  # @4 封装本题解法。
    def evaluate(self,text):  # @5
        tokens = text.replace("("," ( ").replace(")"," ) ").split()  # @6
        pos = [0]  # @7
        env = {}  # @8
        result = self.visit(tokens,pos,env)  # @9
        return result  # @10
    def visit(self,tokens,pos,env):  # @12
        t = tokens[pos[0]]  # @13
        pos[0] += 1  # @14
        if t != "(":  # @15
            atom = env[t] if t[0].isalpha() else int(t)  # @16
            return atom  # @17
        op = tokens[pos[0]]  # @19
        pos[0] += 1  # @20
        value = 0  # @21
        if op=="let":  # @22
            local = env.copy()  # @23
            while tokens[pos[0]][0].isalpha() and tokens[pos[0]+1] != ")":  # @24
                key = tokens[pos[0]]  # @25
                pos[0] += 1  # @26
                bound = self.visit(tokens,pos,local)  # @27
                local[key] = bound  # @28
            value = self.visit(tokens,pos,local)  # @30
        else:  # @31
            a = self.visit(tokens,pos,env)  # @32
            b = self.visit(tokens,pos,env)  # @33
            value = a+b if op=="add" else a*b  # @34
            if not -2**31 <= value < 2**31:  # @35
                raise ValueError("数值越界")  # @36
        pos[0] += 1  # @39
        return value  # @40
# %%
def solve(data,s):
    text=data.line()
    data.check(1<=len(text)<=180 and all(x in "- abcdefghijklmnopqrstuvwxyz0123456789()" for x in text),"仅支持 1 至 180 个表达式字符。")
    frames=[[]]
    for t in text.replace("("," ( ").replace(")"," ) ").split():
        if t=="(":
            frames.append([])
        elif t==")":
            data.check(len(frames)>1 and frames[-1],"括号不匹配或空表达式。")
            a=frames.pop()
            if a[0]=="let":
                data.check(len(a)>=4 and len(a)%2==0,"let 需要绑定和返回式。")
                for i in range(1,len(a)-1,2):
                    data.check(a[i].isalnum() and a[i][0].isalpha(),"绑定名无效。")
            else:
                data.check(a[0] in ("add","mult") and len(a)==3,"二元表达式无效。")
            frames[-1].append("#")
        else:
            if t in ("add","mult","let"):
                data.check(len(frames)>1 and not frames[-1],"关键字不能作变量。")
            elif not (t.isalnum() and t[0].isalpha()):
                data.integer(t)
            frames[-1].append(t)
    data.check(len(frames)==1 and len(frames[0])==1,"需要一个完整表达式。")
    return s.evaluate(text)

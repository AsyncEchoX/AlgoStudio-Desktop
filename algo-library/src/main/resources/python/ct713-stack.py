class Solution:  # @4 封装本题解法。
    def evaluate(self,text):  # @5
        tokens = text.replace("("," ( ").replace(")"," ) ").split()  # @6
        n = len(tokens)  # @7
        op = [""]*(n+1)  # @8
        key = [""]*(n+1)  # @9
        left = [0]*(n+1)  # @10
        env = []  # @11
        env.append({})  # @12
        d = 0  # @13
        value = 0  # @14
        for i in range(n):  # @15
            t = tokens[i]  # @16
            if t=="(":  # @17
                d += 1  # @18
                op[d] = tokens[i+1]  # @19
                key[d] = ""  # @20
                env.append(env[-1].copy())  # @21
            elif i > 0 and tokens[i-1]=="(":  # @22
                continue  # @23
            elif d>0 and op[d]=="let" and not key[d] and t[0].isalpha() and tokens[i+1]!=")":  # @24
                key[d] = t  # @25
            else:  # @26
                if t==")":  # @27
                    if op[d]!="let":  # @28
                        value = left[d]+value if op[d]=="add" else left[d]*value  # @29
                        if not -2**31 <= value < 2**31:  # @30
                            raise ValueError("数值越界")  # @31
                    env.pop()  # @34
                    d -= 1  # @35
                else:  # @36
                    value = env[-1][t] if t[0].isalpha() else int(t)  # @37
                if d>0 and key[d]:  # @39
                    env[-1][key[d]] = value  # @40
                    key[d] = ""  # @41
                elif d>0 and op[d]!="let" and tokens[i+1]!=")":  # @42
                    left[d] = value  # @43
        return value  # @47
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

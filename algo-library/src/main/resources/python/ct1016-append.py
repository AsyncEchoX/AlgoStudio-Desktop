class Solution:  # @4 封装本题解法。
    def replaceSpaces(self,S,length):  # @5
        out=[]  # @6
        for i in range(length):  # @7
            if S[i]==' ':  # @8
                out.append("%20")  # @9
            else:  # @10
                out.append(S[i])  # @11
        return "".join(out)  # @14
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.replaceSpaces(a,data.range(data.num(),0,len(a)))

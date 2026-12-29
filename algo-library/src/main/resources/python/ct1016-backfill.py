class Solution:  # @4 封装本题解法。
    def replaceSpaces(self,S,length):  # @5
        end=length  # @6
        for i in range(length):  # @7
            if S[i]==' ':  # @8
                end+=2  # @9
        out=[' ']*end  # @12
        for i in range(length-1,-1,-1):  # @13
            if S[i]==' ':  # @14
                end-=3  # @15
                out[end]='%'  # @16
                out[end+1]='2'  # @17
                out[end+2]='0'  # @18
            else:  # @19
                end-=1  # @20
                out[end]=S[i]  # @21
        return "".join(out)  # @24
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.replaceSpaces(a,data.range(data.num(),0,len(a)))

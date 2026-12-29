class Solution:  # @4 封装本题解法。
    def licenseKeyFormatting(self,s,k):  # @5
        out=[]  # @6
        used=0  # @7
        for i in range(len(s)-1,-1,-1):  # @8
            c=s[i]  # @9
            if c!="-":  # @10
                if used==k:  # @11
                    out.append("-")  # @12
                    used=0  # @13
                out.append(c.upper())  # @15
                used+=1  # @16
        return "".join(reversed(out))  # @19
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=80 and all(c=="-" or c.isascii() and c.isalnum() for c in a),"需要 1 至 80 个英文字母、数字或短横线。")
    return s.licenseKeyFormatting(a,data.range(data.num(),1,40))

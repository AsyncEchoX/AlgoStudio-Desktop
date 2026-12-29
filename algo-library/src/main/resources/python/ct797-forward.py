class Solution:  # @4 封装本题解法。
    def licenseKeyFormatting(self,s,k):  # @5
        out=[]  # @6
        n=0  # @7
        for c in s:  # @8
            if c!="-":  # @9
                n+=1  # @10
        left=n%k or k  # @13
        for c in s:  # @14
            if c!="-":  # @15
                if left==0:  # @16
                    out.append("-")  # @17
                    left=k  # @18
                out.append(c.upper())  # @20
                left-=1  # @21
        return "".join(out)  # @24
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=80 and all(c=="-" or c.isascii() and c.isalnum() for c in a),"需要 1 至 80 个英文字母、数字或短横线。")
    return s.licenseKeyFormatting(a,data.range(data.num(),1,40))

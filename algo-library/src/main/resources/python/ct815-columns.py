class Solution:  # @4 封装本题解法。
    def addToArrayForm(self,num,k):  # @5

        digits = str(k)  # @7
        n = max(len(num),len(digits))  # @8
        out = [0]*(n+1)  # @9
        for i in range(len(num)):  # @10
            out[n-i] = num[-1-i]  # @11
        for i in range(len(digits)):  # @13
            v = int(digits[-1-i])  # @14
            out[n-i] += v  # @15
        for i in range(n,0,-1):  # @17
            if out[i]>=10:  # @18
                out[i] -= 10  # @19
                out[i-1] += 1  # @20
        if out[0]==0:  # @23
            out.pop(0)  # @24
        return out  # @26
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,0,9)
    data.check(len(a)==1 or a[0]!=0,"不得含有前导零。")
    return s.addToArrayForm(a,data.range(data.num(),0,10000))

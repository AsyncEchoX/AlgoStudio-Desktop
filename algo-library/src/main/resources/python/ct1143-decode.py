class Solution:  # @4 封装本题解法。
    def isOneBitCharacter(self,bits):  # @5
        n=len(bits)  # @6
        i=0  # @7
        while i<n-1:  # @8
            step=1+bits[i]  # @9
            i+=step  # @10
        return i==n-1  # @12
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"数量应为 1 至 60 项。")
    for x in a:
        data.range(x,0,1)
    data.check(a[-1]==0,"末位必须为零。")
    return s.isOneBitCharacter(a)

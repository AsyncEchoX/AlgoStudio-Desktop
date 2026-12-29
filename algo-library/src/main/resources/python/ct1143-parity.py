class Solution:  # @4 封装本题解法。
    def isOneBitCharacter(self,bits):  # @5
        n=len(bits)  # @6
        i=n-2  # @7
        ones=0  # @8
        while i>=0 and bits[i]==1:  # @9
            ones+=1  # @10
            i-=1  # @11
        return ones%2==0  # @13
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"数量应为 1 至 60 项。")
    for x in a:
        data.range(x,0,1)
    data.check(a[-1]==0,"末位必须为零。")
    return s.isOneBitCharacter(a)

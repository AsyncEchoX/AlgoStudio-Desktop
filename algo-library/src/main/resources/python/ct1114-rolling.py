class Solution:  # @4 封装本题解法。
    def maxPower(self,s):  # @5
        best=1  # @6
        n=len(s)  # @7
        streak=1  # @8
        for i in range(1,n):  # @9
            if s[i]==s[i-1]:  # @10
                streak+=1  # @11
            else:  # @12
                streak=1  # @13
            best=max(best,streak)  # @15
        return best  # @17
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=50 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 50 的小写字母串。")
    return s.maxPower(a)

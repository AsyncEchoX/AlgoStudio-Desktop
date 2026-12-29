class Solution:  # @4 封装本题解法。
    def maxPower(self,s):  # @5
        best=1  # @6
        n=len(s)  # @7
        left=0  # @8
        while left<n:  # @9
            right=left+1  # @10
            while right<n and s[right]==s[left]:  # @11
                right+=1  # @12
            best=max(best,right-left)  # @14
            left=right  # @15
        return best  # @17
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=50 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 50 的小写字母串。")
    return s.maxPower(a)

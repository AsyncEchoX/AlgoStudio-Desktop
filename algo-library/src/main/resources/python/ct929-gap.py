class Solution:  # @4 封装本题解法。
    def maxLengthBetweenEqualCharacters(self,s):  # @5
        best = -1  # @6
        n = len(s)  # @7
        for gap in range(n-1,0,-1):  # @8
            for i in range(n-gap):  # @9
                j = i+gap  # @10
                if s[i]==s[j]:  # @11
                    return gap-1  # @12
        return best  # @16
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    return s.maxLengthBetweenEqualCharacters(a)

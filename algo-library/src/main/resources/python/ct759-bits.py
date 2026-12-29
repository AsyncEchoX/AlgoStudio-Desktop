class Solution:  # @4 封装本题解法。
    def isUnique(self,s):  # @5
        n = len(s)  # @6
        mask = 0  # @7
        for i in range(n):  # @8
            bit = 1 << (ord(s[i])-97)  # @9
            if mask & bit:  # @10
                return False  # @11
            mask |= bit  # @13
        return True  # @15
# %%
def solve(data,s):
    a=data.line()
    data.check(0<=len(a)<=100 and all("a"<=v<="z" for v in a),"请输入长度为 0 至 100 的小写字母串。")
    return s.isUnique(a)

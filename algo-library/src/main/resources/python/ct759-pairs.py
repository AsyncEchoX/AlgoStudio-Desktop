class Solution:  # @4 封装本题解法。
    def isUnique(self,s):  # @5
        n = len(s)  # @6
        for i in range(1,n):  # @7
            for j in range(i):  # @8
                if s[i]==s[j]:  # @9
                    return False  # @10
        return True  # @14
# %%
def solve(data,s):
    a=data.line()
    data.check(0<=len(a)<=100 and all("a"<=v<="z" for v in a),"请输入长度为 0 至 100 的小写字母串。")
    return s.isUnique(a)

class Solution:  # @4 封装本题解法。
    def letterCasePermutation(self, s):  # @5
        out = [""]  # @6
        for c in s:  # @7
            next = []  # @8
            for p in out:  # @9
                next.append(p + c.upper())  # @10
                if c.isalpha():  # @11
                    next.append(p + c.lower())  # @12
            out = next  # @15
        return out  # @17
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=8 and a.isascii() and a.isalnum(),"请输入 1 至 8 个字母和数字。")
    return s.letterCasePermutation(a)

class Solution:  # @4 封装本题解法。
    def makeGood(self,s):  # @5
        stack = []  # @6
        for c in s:  # @7
            n = len(stack)  # @8
            if n and abs(ord(stack[-1])-ord(c))==32:  # @9
                stack.pop()  # @10
            else:  # @11
                stack.append(c)  # @12
        return "".join(stack)  # @15
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(("a"<=v<="z" or "A"<=v<="Z") for v in a),"请输入长度为 1 至 40 的英文字母串。")
    return s.makeGood(a)

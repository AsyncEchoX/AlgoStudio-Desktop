from collections import deque  # @- 使用双端队列。


class Solution:  # @4 封装本题解法。
    def reformat(self,s):  # @5
        n = len(s)  # @6
        alpha = deque()  # @7
        nums = deque()  # @8
        for c in s:  # @9
            if c>='a':  # @10
                alpha.append(c)  # @11
            else:  # @12
                nums.append(c)  # @13
        letters = len(alpha)  # @16
        digits = len(nums)  # @17
        if abs(letters-digits)>1:  # @18
            return ""  # @19
        first = letters>=digits  # @21
        out = []  # @22
        for i in range(n):  # @23
            if first:  # @24
                out.append(alpha.popleft())  # @25
            else:  # @26
                out.append(nums.popleft())  # @27
            first = not first  # @29
        return "".join(out)  # @31
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(("a"<=v<="z" or "0"<=v<="9") for v in a),"请输入长度为 1 至 40 的小写字母数字串。")
    return s.reformat(a)

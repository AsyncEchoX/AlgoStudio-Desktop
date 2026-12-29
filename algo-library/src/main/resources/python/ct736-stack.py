class Solution:  # @4 封装本题解法。
    def spans(self,prices):  # @5
        n = len(prices)  # @6
        out = [0]*n  # @7
        stack = []  # @8
        for i in range(n):  # @9
            while stack and prices[stack[-1]] <= prices[i]:  # @10
                stack.pop()  # @11
            prev = stack[-1] if stack else -1  # @13
            out[i] = i-prev  # @14
            stack.append(i)  # @15
        return out  # @17
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,100000)
    return s.spans(a)

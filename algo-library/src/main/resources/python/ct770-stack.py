class Solution:  # @4 封装解法，每次处理一组独立输入。
    def longestWPI(self, hours: list[int]) -> int:  # @5
        n = len(hours)  # @6
        best = 0  # @7
        prefix = [0] * (n + 1)  # @8
        for i in range(0, n):  # @9
            score = 1 if hours[i] > 8 else -1  # @10
            prefix[i + 1] = prefix[i] + score  # @11
        stack = []  # @13
        for i in range(0, n + 1):  # @14
            if not stack or prefix[stack[-1]] > prefix[i]:  # @15
                stack.append(i)  # @16
        for right in range(n,-1,-1):  # @19
            while stack and prefix[stack[-1]] < prefix[right]:  # @20
                left = stack.pop()  # @21
                best = max(best, right - left)  # @22
        return best  # @25
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=36,"数据尺寸无效。")
    for x in a: data.range(x,0,24)
    return s.longestWPI(a)

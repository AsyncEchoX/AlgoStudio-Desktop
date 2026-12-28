from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def largestRectangleArea(self, heights: list[int]) -> int:  # @5
        stack = deque()  # @6
        n, best = len(heights), 0  # @7
        for i in range(n + 1):  # @8
            h = -1 if i == n else heights[i]  # @9
            while stack and heights[stack[-1]] >= h:  # @10
                j = stack.pop()  # @11
                left = -1 if not stack else stack[-1]  # @12
                width = i - left - 1  # @13
                best = max(best, heights[j] * width)  # @14
            if i < n:  # @16
                stack.append(i)  # @17
        return best  # @20
# %%
def solve(data, s):
    h = data.ints()
    for x in h:
        data.range(x, 0, 10000)
    return s.largestRectangleArea(h)

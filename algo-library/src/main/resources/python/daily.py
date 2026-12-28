from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:  # @5
        ans = [0] * len(temperatures)  # @6
        stack = deque()  # @7
        for i in range(len(temperatures)):  # @8
            while stack and temperatures[i] > temperatures[stack[-1]]:  # @9
                j = stack.pop()  # @10
                ans[j] = i - j  # @11
            stack.append(i)  # @13
        return ans  # @15
# %%
def solve(data, s):
    return s.dailyTemperatures(data.ints())

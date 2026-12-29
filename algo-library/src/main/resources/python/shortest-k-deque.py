from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestSubarray(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        prefix = [0] * (n + 1)  # @7
        queue = deque()  # @8
        queue.append(0)  # @9
        best = n + 1  # @10
        for end in range(1, n + 1):  # @11
            prefix[end] = prefix[end - 1] + nums[end - 1]  # @12
            while len(queue) > 0 and prefix[end] - prefix[queue[0]] >= k:  # @13
                start = queue[0]  # @14
                best = min(best, end - start)  # @15
                queue.popleft()  # @16
            while len(queue) > 0 and prefix[queue[-1]] >= prefix[end]:  # @18
                queue.pop()  # @19
            queue.append(end)  # @21
        return best if best <= n else -1  # @23
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-100000 <= item and item <= 100000, "nums 每个值应在 -100000 至 100000 之间。")
    data.check(1 <= k and k <= 1000000000, "k 取值为 1 至 1000000000。")
    return s.shortestSubarray(nums, k)

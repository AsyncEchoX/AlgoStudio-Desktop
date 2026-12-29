class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestSubarray(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        prefix = [0] * (n + 1)  # @7
        indices = []  # @8
        best = n + 1  # @9
        for i in range(n + 1):  # @10
            if i > 0:  # @11
                prefix[i] = prefix[i - 1] + nums[i - 1]  # @12
            low = 0  # @14
            high = len(indices)  # @15
            while low < high:  # @16
                mid = (low + high) // 2  # @17
                if prefix[indices[mid]] <= prefix[i] - k:  # @18
                    low = mid + 1  # @19
                else:  # @20
                    high = mid  # @21
            if low > 0:  # @24
                best = min(best, i - indices[low - 1])  # @25
            while len(indices) > 0 and prefix[indices[-1]] >= prefix[i]:  # @27
                indices.pop()  # @28
            indices.append(i)  # @30
        return best if best <= n else -1  # @32
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-100000 <= item and item <= 100000, "nums 每个值应在 -100000 至 100000 之间。")
    data.check(1 <= k and k <= 1000000000, "k 取值为 1 至 1000000000。")
    return s.shortestSubarray(nums, k)

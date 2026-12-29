class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sumRanges(self, nums: list[int], queries: list[list[int]]) -> list[int]:  # @5
        ans = []  # @6
        for interval in queries:  # @7
            total = 0  # @8
            for i in range(interval[0], interval[1] + 1):  # @9
                total += nums[i]  # @10
            ans.append(total)  # @12
        return ans  # @14
# %%
def solve(data, s):
    nums = data.ints()
    queries = data.grid()
    data.check(1 <= len(nums) and len(nums) <= 64, "nums 长度应在 1 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    data.check(len(queries) <= 24, "一次最多输入 24 个区间。")
    for query in queries:
        data.check(len(query) == 2 and (0 <= query[0] and query[0] <= query[1] and query[1] < len(nums)), "每组应为合法的左右下标，且左端不超过右端。")
    return s.sumRanges(nums, queries)

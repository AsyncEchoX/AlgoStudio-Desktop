class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findTargetSumWays(self, nums: list[int], target: int) -> int:  # @5
        ways = {}  # @6
        sums = []  # @7
        sums.append(0)  # @8
        ways[0] = 1  # @9
        for x in nums:  # @10
            following = {}  # @11
            newSums = []  # @12
            for value in sums:  # @13
                for sign in range(-1, 2, 2):  # @14
                    nxt = value + sign * x  # @15
                    if nxt not in following:  # @16
                        newSums.append(nxt)  # @17
                        following[nxt] = 0  # @18
                    following[nxt] += ways[value]  # @20
            sums = newSums  # @23
            ways = following  # @24
        return ways.get(target, 0)  # @26
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 15, "nums 长度应在 0 到 15 之间。")
    for item in nums:
        data.check(0 <= item and item <= 40, "nums 每个值应在 0 至 40 之间。")
    data.check(-10000 <= target and target <= 10000, "target 取值为 -10000 至 10000。")
    sumIn = 0
    for vIn in nums:
        sumIn += vIn
    data.check(sumIn <= 96, "数组元素之和不能超过 96。")
    return s.findTargetSumWays(nums, target)

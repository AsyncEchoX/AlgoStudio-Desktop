class Solution:  # @4 把解法和辅助方法放在同一类中。
    def jump(self, nums: list[int]) -> int:  # @5
        if len(nums) == 0:  # @6
            return -1  # @7
        ans = 0  # @9
        curEnd = 0  # @10
        nextEnd = 0  # @11
        for i in range(len(nums) - 1):  # @12
            nextEnd = max(nextEnd, i + nums[i])  # @13
            if i == curEnd:  # @14
                if nextEnd == curEnd:  # @15
                    return -1  # @16
                curEnd = nextEnd  # @18
                ans += 1  # @19
        return ans  # @22
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.range(x, 0, 1000000000)
    return s.jump(a)

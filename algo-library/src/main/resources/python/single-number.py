class Solution:  # @4 把解法和辅助方法放在同一类中。
    def singleNumber(self, nums: list[int]) -> int:  # @5
        acc = 0  # @6
        for i in range(len(nums)):  # @7
            x = nums[i]  # @8
            acc ^= x  # @9
        return acc  # @11
# %%
def solve(data, s):
    a = data.ints()
    freq = {}
    for x in a:
        freq[x] = freq.get(x, 0) + 1
    data.check(list(freq.values()).count(1) == 1 and all(v <= 2 for v in freq.values()), '需要恰好一个数出现一次，其余数字各出现两次')
    return s.singleNumber(a)

class Solution:  # @4 把解法和辅助方法放在同一类中。
    def majorityElement(self, nums: list[int]) -> int:  # @5
        candidate, votes = 0, 0  # @6
        for i in range(len(nums)):  # @7
            x = nums[i]  # @8
            if votes == 0:  # @9
                candidate = x  # @10
            votes += 1 if x == candidate else -1  # @12
        return candidate  # @14
# %%
def solve(data, s):
    a = data.ints()
    freq = {}
    for x in a:
        freq[x] = freq.get(x, 0) + 1
    data.check(any(n > len(a) // 2 for n in freq.values()), '输入中必须有一个数字出现次数严格超过一半')
    return s.majorityElement(a)

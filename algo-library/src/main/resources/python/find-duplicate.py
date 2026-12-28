class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findDuplicate(self, nums: list[int]) -> int:  # @5
        slow, fast = 0, 0  # @6
        while True:  # @7
            slow = nums[slow]  # @8
            fast = nums[nums[fast]]  # @9
            if slow == fast:  # @10
                break  # @- 结束当前循环，转到循环之后。
        slow = 0  # @11
        while slow != fast:  # @12
            slow = nums[slow]  # @13
            fast = nums[fast]  # @14
        return slow  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 2, '至少需要两个数')
    counts = [0] * len(a)
    repeated = 0
    for x in a:
        data.range(x, 1, len(a) - 1)
        counts[x] += 1
        if counts[x] == 2:
            repeated += 1
    data.check(repeated == 1, '须恰好有一种数值重复，可以重复两次以上')
    return s.findDuplicate(a)

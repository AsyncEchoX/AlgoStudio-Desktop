class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallSum(self, nums: list[int]) -> int:  # @5
        ordered = nums.copy()  # @6
        ordered.sort()  # @7
        n = len(nums)  # @8
        tree = [0] * (n + 1)  # @9
        total = 0  # @10
        for x in nums:  # @11
            low = 0  # @12
            high = n  # @13
            while low < high:  # @14
                mid = (low + high) // 2  # @15
                if ordered[mid] < x:  # @16
                    low = mid + 1  # @17
                else:  # @18
                    high = mid  # @19
            i = low  # @22
            while i > 0:  # @23
                total += tree[i]  # @24
                i -= i & -i  # @25
            i = low + 1  # @27
            while i <= n:  # @28
                tree[i] += x  # @29
                i += i & -i  # @30
        return total  # @33
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 36, "nums 长度应在 0 到 36 之间。")
    for item in nums:
        data.check(-2000000000 <= item and item <= 2000000000, "nums 每个值应在 -2000000000 至 2000000000 之间。")
    return s.smallSum(nums)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reversePairs(self, nums: list[int]) -> int:  # @5
        ordered = nums.copy()  # @6
        ordered.sort()  # @7
        n = len(nums)  # @8
        tree = [0] * (n + 1)  # @9
        total = 0  # @10
        for i in range(n - 1, -1, -1):  # @11
            left = 0  # @12
            right = n  # @13
            while left < right:  # @14
                mid = (left + right) // 2  # @15
                if ordered[mid] < nums[i]:  # @16
                    left = mid + 1  # @17
                else:  # @18
                    right = mid  # @19
            p = left  # @22
            while p > 0:  # @23
                total += tree[p]  # @24
                p -= p & -p  # @25
            p = left + 1  # @27
            while p <= n:  # @28
                tree[p] += 1  # @29
                p += p & -p  # @30
        return total  # @33
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.reversePairs(nums)

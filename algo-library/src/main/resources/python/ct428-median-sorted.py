class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def medians(self, nums: list[int]) -> list[float]:  # @5
        ordered = []  # @6
        ans = []  # @7
        for num in nums:  # @8
            left = 0  # @9
            right = len(ordered)  # @10
            while left < right:  # @11
                mid = (left + right) // 2  # @12
                if ordered[mid] < num:  # @13
                    left = mid + 1  # @14
                else:  # @15
                    right = mid  # @16
            ordered.insert(left, num)  # @19
            n = len(ordered)  # @20
            total = ordered[(n - 1) // 2] + ordered[n // 2]  # @21
            ans.append(total / 2.0)  # @22
        return ans  # @24
# %%
def solve(data, s):
    nums = data.ints()
    return s.medians(nums)

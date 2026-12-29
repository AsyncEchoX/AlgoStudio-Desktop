class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countSmaller(self, nums: list[int]) -> list[int]:  # @5
        ordered = nums.copy()  # @6
        ordered.sort()  # @7
        n = len(nums)  # @8
        bit = [0] * (n + 1)  # @9
        answer = [0] * n  # @10
        for i in range(n - 1, -1, -1):  # @11
            left = 0  # @12
            right = n  # @13
            while left < right:  # @14
                mid = (left + right) // 2  # @15
                if ordered[mid] < nums[i]:  # @16
                    left = mid + 1  # @17
                else:  # @18
                    right = mid  # @19
            j = left  # @22
            while j > 0:  # @23
                answer[i] += bit[j]  # @24
                j -= j & -j  # @25
            j = left + 1  # @27
            while j <= n:  # @28
                bit[j] += 1  # @29
                j += j & -j  # @30
        return answer  # @33
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.countSmaller(nums)

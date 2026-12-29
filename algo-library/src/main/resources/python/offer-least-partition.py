class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestK(self, nums: list[int], k: int) -> list[int]:  # @5
        if k == 0:  # @6
            return [0] * 0  # @7
        left = 0  # @9
        right = len(nums)  # @10
        while left < right:  # @11
            pivot = nums[(left + right) // 2]  # @12
            low = left  # @13
            high = right  # @14
            i = left  # @15
            while i < high:  # @16
                if nums[i] < pivot:  # @17
                    tmp = nums[i]  # @18
                    nums[i] = nums[low]  # @19
                    nums[low] = tmp  # @20
                    low += 1  # @21
                    i += 1  # @22
                else:  # @23
                    if nums[i] > pivot:  # @24
                        high -= 1  # @25
                        tmp = nums[i]  # @26
                        nums[i] = nums[high]  # @27
                        nums[high] = tmp  # @28
                    else:  # @29
                        i += 1  # @30
            if low <= k and k <= high:  # @34
                break  # @35
            if k < low:  # @37
                right = low  # @38
            else:  # @39
                left = high  # @40
        return nums[:k]  # @43
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-10000 <= item and item <= 10000, "nums 每个值应在 -10000 至 10000 之间。")
    data.check(0 <= k and k <= len(nums), "k 应在 0 与数组长度之间。")
    return sorted(s.smallestK(nums, k))

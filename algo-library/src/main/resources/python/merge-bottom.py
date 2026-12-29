class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def mergeSort(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        buffer = [0] * n  # @7
        width = 1  # @8
        while width < n:  # @9
            start = 0  # @10
            while start < n:  # @11
                mid = min(n, start + width)  # @12
                end = min(n, mid + width)  # @13
                i = start  # @14
                j = mid  # @15
                for k in range(start, end):  # @16
                    if i < mid and (j >= end or nums[i] <= nums[j]):  # @17
                        buffer[k] = nums[i]  # @18
                        i += 1  # @19
                    else:  # @20
                        buffer[k] = nums[j]  # @21
                        j += 1  # @22
                start = end  # @25
            for p in range(n):  # @27
                nums[p] = buffer[p]  # @28
            width *= 2  # @30
        return nums  # @32
# %%
def solve(data, s):
    nums = data.ints()
    return s.mergeSort(nums)

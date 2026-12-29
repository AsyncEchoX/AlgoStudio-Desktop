class Solution:  # @4 封装解法，每次处理一组独立输入。
    def search(self, nums: list[int], target: int) -> bool:  # @5
        n = len(nums)  # @6
        left = 0  # @7
        right = n - 1  # @8
        while left <= right:  # @9
            mid = (left + right) // 2  # @10
            if nums[mid] == target:  # @11
                return True  # @12
            if nums[left] == nums[mid]:  # @14
                left += 1  # @15
                continue  # @16
            if nums[left] < nums[mid]:  # @18
                if nums[left] <= target and target < nums[mid]:  # @19
                    right = mid - 1  # @20
                else:  # @22
                    left = mid + 1  # @23
            else:  # @26
                if nums[mid] < target and target <= nums[right]:  # @27
                    left = mid + 1  # @28
                else:  # @30
                    right = mid - 1  # @31
        return False  # @35
# %%
def solve(data, s):
    a = data.ints()
    n = data.range(len(a), 1, 64)
    data.check(sum(a[i] > a[(i+1)%n] for i in range(n)) <= 1, "需要非递减数组的循环移动结果。")
    return s.search(a, data.num())

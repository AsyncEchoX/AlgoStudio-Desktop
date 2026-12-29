class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def heapSort(self, nums: list[int]) -> list[int]:  # @5
        for i in range(1, len(nums)):  # @6
            child = i  # @7
            while child > 0:  # @8
                parent = (child - 1) // 2  # @9
                if nums[parent] >= nums[child]:  # @10
                    break  # @11
                temp = nums[child]  # @13
                nums[child] = nums[parent]  # @14
                nums[parent] = temp  # @15
                child = parent  # @16
        for end in range(len(nums) - 1, 0, -1):  # @19
            top = nums[0]  # @20
            nums[0] = nums[end]  # @21
            nums[end] = top  # @22
            root = 0  # @23
            while root * 2 + 1 < end:  # @24
                child = root * 2 + 1  # @25
                if child + 1 < end and nums[child + 1] > nums[child]:  # @26
                    child += 1  # @27
                if nums[root] >= nums[child]:  # @29
                    break  # @30
                value = nums[root]  # @32
                nums[root] = nums[child]  # @33
                nums[child] = value  # @34
                root = child  # @35
        return nums  # @38
# %%
def solve(data, s):
    nums = data.ints()
    return s.heapSort(nums)

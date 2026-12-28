class Solution:  # @4 把解法和辅助方法放在同一类中。
    def swap(self, a: list[int], i: int, j: int) -> None:  # @5
        tmp = a[i]  # @6
        a[i] = a[j]  # @7
        a[j] = tmp  # @8

    def sortColors(self, nums: list[int]) -> None:  # @11
        zero, i, two = 0, 0, len(nums)  # @12
        while i < two:  # @13
            if nums[i] == 0:  # @14
                if zero != i:  # @15
                    self.swap(nums, zero, i)  # @16
                zero += 1  # @18
                i += 1  # @19
            elif nums[i] == 2:  # @20
                two -= 1  # @21
                if i != two:  # @22
                    self.swap(nums, i, two)  # @23
            else:  # @25
                i += 1  # @26
        return  # @29
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.range(x, 0, 2)
    s.sortColors(a)
    return a

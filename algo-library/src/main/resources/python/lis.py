class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lengthOfLIS(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        tails = [0] * n  # @7
        idx, prev = [0] * n, [0] * n  # @8
        size = 0  # @9
        for i in range(n):  # @10
            x = nums[i]  # @11
            left, right = 0, size  # @12
            while left < right:  # @13
                mid = left + (right - left) // 2  # @14
                if tails[mid] < x:  # @15
                    left = mid + 1  # @16
                else:  # @17
                    right = mid  # @18
            prev[i] = -1 if left == 0 else idx[left - 1]  # @21
            tails[left] = x  # @22
            idx[left] = i  # @23
            if left == size:  # @24
                size += 1  # @- 更新 size，供下一步使用。
        sequence = []  # @26
        at = -1 if size == 0 else idx[size - 1]  # @27
        while at >= 0:  # @28
            sequence.append(nums[at])  # @29
            at = prev[at]  # @30
        sequence.reverse()  # @32
        return size  # @33
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 个值')
    return s.lengthOfLIS(a)

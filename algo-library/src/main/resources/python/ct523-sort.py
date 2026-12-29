class Solution:  # @4 封装本题解法。
    def thirdMax(self, nums: list[int]) -> int:  # @5
        a = nums.copy()  # @6
        a.sort()  # @7
        rank = 1  # @8
        for i in range(len(a) - 2, -1, -1):  # @9
            if a[i] != a[i + 1]:  # @10
                rank += 1  # @11
                if rank == 3:  # @12
                    return a[i]  # @13
        return a[-1]  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 80)
    return s.thirdMax(a)

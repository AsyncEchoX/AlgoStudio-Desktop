class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def rotate(self, nums: list[int], k: int) -> list[int]:  # @5
        n = len(nums)  # @6
        if n == 0:  # @7
            return nums  # @8
        k %= n  # @10
        buffer = [0] * n  # @11
        for i in range(n):  # @12
            dest = (i + k) % n  # @13
            buffer[dest] = nums[i]  # @14
        for i in range(n):  # @16
            nums[i] = buffer[i]  # @17
        return nums  # @19
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(k >= 0, "右移步数不能为负。")
    return s.rotate(nums, k)

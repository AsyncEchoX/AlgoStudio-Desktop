class Solution:  # @4 封装解法，每次处理一组独立输入。
    def search(self, nums: list[int], target: int) -> bool:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            if nums[i] == target:  # @8
                return True  # @9
        return False  # @12
# %%
def solve(data, s):
    a = data.ints()
    n = data.range(len(a), 1, 64)
    data.check(sum(a[i] > a[(i+1)%n] for i in range(n)) <= 1, "需要非递减数组的循环移动结果。")
    return s.search(a, data.num())

class Solution:  # @4 把解法和辅助方法放在同一类中。
    def twoSum(self, a: list[int], target: int) -> list[int]:  # @5
        first = {}  # @6
        for i in range(len(a)):  # @7
            need = target - a[i]  # @8 从目标值中减去当前值，在已读前缀中寻找这个补数。
            j = first.get(need)  # @9 未找到时返回 None
            if j is not None:  # @10
                return [j, i]  # @11
            first.setdefault(a[i], i)  # @13
        return []  # @15
# %%
def solve(data, s):
    return s.twoSum(data.ints(), data.num())

class Solution:  # @4 把解法和辅助方法放在同一类中。
    def twoSum(self, a: list[int], target: int) -> list[int]:  # @5
        for i in range(1, len(a)):  # @6
            for j in range(i):  # @7
                subtotal = a[i] + a[j]  # @8 计算这一对不同位置的元素之和。
                if subtotal == target:  # @9
                    return [j, i]  # @10
        return []  # @14
# %%
def solve(data, s):
    return s.twoSum(data.ints(), data.num())

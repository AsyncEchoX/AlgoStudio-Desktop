class Solution:  # @4 把解法和辅助方法放在同一类中。
    def twoSum(self, a: list[int], target: int) -> list[int]:  # @5
        idx = [None] * len(a)  # @6
        for i in range(len(a)):  # @7
            idx[i] = i  # @- 把右侧计算结果保存到 idx[i]。
        idx.sort(key=lambda i: a[i])  # @8
        l, r, x, y = 0, len(a) - 1, -1, len(a)  # @9
        while l < r:  # @10
            subtotal = a[idx[l]] + a[idx[r]]  # @11
            if subtotal < target:  # @12
                l += 1  # @13
            elif subtotal > target:  # @14
                r -= 1  # @15
            else:  # @16
                p = r  # @17
                while p > l + 1 and a[idx[p - 1]] == a[idx[r]]:  # @18
                    p -= 1  # @- 更新 p，供下一步使用。
                i, j = min(idx[l], idx[p]), max(idx[l], idx[p])  # @19
                if j < y or (j == y and i < x):  # @20
                    x = i  # @21
                    y = j  # @22
                r = p - 1  # @24
                l += 1  # @25
        return [] if x < 0 else [x, y]  # @28
# %%
def solve(data, s):
    return s.twoSum(data.ints(), data.num())

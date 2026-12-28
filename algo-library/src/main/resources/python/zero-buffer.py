class Solution:  # @4 把解法和辅助方法放在同一类中。
    def moveZeroes(self, a: list[int]) -> None:  # @5
        w = 0  # @6
        b = [0] * len(a)  # @7
        for i in range(len(a)):  # @8
            if a[i] != 0:  # @9
                b[w] = a[i]  # @10
                w += 1  # @- 更新 w，供下一步使用。
        for i in range(len(a)):  # @13
            a[i] = b[i]  # @14
        return  # @16
# %%
def solve(data, s):
    a = data.ints()
    s.moveZeroes(a)
    return a

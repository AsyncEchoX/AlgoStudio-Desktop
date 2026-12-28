class Solution:  # @4 把解法和辅助方法放在同一类中。
    def moveZeroes(self, a: list[int]) -> None:  # @5
        w = 0  # @6
        for i in range(len(a)):  # @7
            if a[i] != 0:  # @8
                a[w] = a[i]  # @9
                w += 1  # @- 更新 w，供下一步使用。
        while w < len(a):  # @12
            a[w] = 0  # @13
            w += 1  # @- 更新 w，供下一步使用。
        return  # @15
# %%
def solve(data, s):
    a = data.ints()
    s.moveZeroes(a)
    return a

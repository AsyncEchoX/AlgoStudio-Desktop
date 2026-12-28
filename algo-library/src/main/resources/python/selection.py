class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i + 1 < len(a):  # @6
            minimum = i  # @7
            for j in range(i + 1, len(a)):  # @8
                if a[j] < a[minimum]:  # @9
                    minimum = j  # @10
            if minimum != i:  # @13
                x = a[i]  # @14
                a[i] = a[minimum]  # @15
                a[minimum] = x  # @16
            i += 1  # @- 更新 i，供下一步使用。
        return a  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '演示最多 80 项')
    return s.sortArray(a)

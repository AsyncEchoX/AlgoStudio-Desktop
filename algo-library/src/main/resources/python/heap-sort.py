class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        for i in range(len(a) // 2 - 1, -1, -1):  # @6
            self.down(a, i, len(a))  # @7
        for end in range(len(a) - 1, 0, -1):  # @9
            self.swap(a, 0, end)  # @10
            self.down(a, 0, end)  # @11
        return a  # @13

    def down(self, a: list[int], i: int, size: int) -> None:  # @16
        while 2 * i + 1 < size:  # @17
            child = 2 * i + 1  # @18
            if child + 1 < size and a[child + 1] > a[child]:  # @19
                child += 1  # @- 更新 child，供下一步使用。
            if a[i] >= a[child]:  # @20
                break  # @- 结束当前循环，转到循环之后。
            self.swap(a, i, child)  # @21
            i = child  # @22

    def swap(self, a: list[int], i: int, j: int) -> None:  # @26
        v = a[i]  # @27
        a[i] = a[j]  # @28
        a[j] = v  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '演示最多 80 项')
    return s.sortArray(a)

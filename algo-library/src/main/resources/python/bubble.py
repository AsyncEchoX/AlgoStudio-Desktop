class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        for end in range(len(a) - 1, 0, -1):  # @6
            changed = False  # @7
            for j in range(end):  # @8
                if a[j] > a[j + 1]:  # @9
                    tmp = a[j]  # @10
                    a[j] = a[j + 1]  # @11
                    a[j + 1] = tmp  # @12
                    changed = True  # @13
            if not changed:  # @16
                break  # @- 结束当前循环，转到循环之后。
        return a  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '演示最多 80 项')
    return s.sortArray(a)

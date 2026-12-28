class Solution:  # @4 把解法和辅助方法放在同一类中。
    def moveZeroes(self, a: list[int]) -> None:  # @5
        write = 0  # @6
        for read in range(len(a)):  # @7
            if a[read] != 0:  # @8
                if write != read:  # @9
                    tmp = a[write]  # @10
                    a[write] = a[read]  # @11
                    a[read] = tmp  # @12
                write += 1  # @14
        return  # @17
# %%
def solve(data, s):
    a = data.ints()
    s.moveZeroes(a)
    return a

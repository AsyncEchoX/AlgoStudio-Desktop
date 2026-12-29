class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def totalNQueens(self, n: int) -> int:  # @5
        half = n // 2  # @6
        path = []  # @7
        total = 0  # @8
        for col in range(half):  # @9
            bit = 1 << col  # @10
            path.append(col)  # @11
            count = self.search(n, bit, bit << 1, bit >> 1, path)  # @12
            path.pop()  # @13
            total += 2 * count  # @14
        if n % 2 == 1:  # @16
            bit = 1 << half  # @17
            path.append(half)  # @18
            middle = self.search(n, bit, bit << 1, bit >> 1, path)  # @19
            path.pop()  # @20
            total += middle  # @21
        return total  # @23

    def search(self, n: int, cols: int, rising: int, falling: int, path: list[int]) -> int:  # @26
        full = (1 << n) - 1  # @27
        if cols == full:  # @28
            return 1  # @29
        free = full & ~((cols | rising) | falling)  # @31
        total = 0  # @32
        while free != 0:  # @33
            bit = free & -free  # @34
            free -= bit  # @35
            col = (bit - 1).bit_count()  # @36
            path.append(col)  # @37
            count = self.search(n, cols | bit, (rising | bit) << 1, (falling | bit) >> 1, path)  # @38
            path.pop()  # @39
            total += count  # @40
        return total  # @42
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 9, "n 取值为 1 至 9。")
    return s.totalNQueens(n)

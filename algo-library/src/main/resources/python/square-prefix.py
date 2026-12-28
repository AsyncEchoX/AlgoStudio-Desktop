class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maximalSquare(self, a: list[list[str]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        best = 0  # @7
        subtotal = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(1, m + 1):  # @9
            for j in range(1, n + 1):  # @10
                v = ord(a[i - 1][j - 1]) - ord('0')  # @11
                subtotal[i][j] = subtotal[i - 1][j] + subtotal[i][j - 1] - subtotal[i - 1][j - 1] + v  # @12
        lo, hi = 1, min(m, n)  # @15
        while lo <= hi:  # @16
            k = lo + (hi - lo) // 2  # @17
            found = False  # @18
            i = k  # @- 把右侧计算结果保存到 i。
            while i <= m and not found:  # @19
                for j in range(k, n + 1):  # @20
                    total = subtotal[i][j] - subtotal[i - k][j] - subtotal[i][j - k] + subtotal[i - k][j - k]  # @21
                    if total == k * k:  # @22
                        found = True  # @23
                        break  # @24
                i += 1  # @- 更新 i，供下一步使用。
            if found:  # @28
                best = k  # @29
                lo = k + 1  # @30
            else:  # @31
                hi = k - 1  # @32
        return best * best  # @35
# %%
def solve(data, s):
    a = data.chars()
    data.check(len(a) <= 16, '最多 16 行')
    for row in a:
        data.check(len(row) <= 16 and re.fullmatch('[01]+', ''.join(row)), '每行最多 16 位，只能是 0 或 1')
    return s.maximalSquare(a)

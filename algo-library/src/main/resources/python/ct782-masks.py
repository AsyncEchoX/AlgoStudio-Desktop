class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numberOfPatterns(self, m: int, n: int) -> int:  # @5
        total = 0  # @6
        counts = [0] * (10)  # @7
        dp = [[0] * (9) for _ in range(512)]  # @8
        for u in range(0, 9):  # @9
            dp[1 << u][u] = 1  # @10
        for mask in range(1, 512):  # @12
            size = mask.bit_count()  # @13
            if size <= n:  # @14
                for u in range(0, 9):  # @15
                    if dp[mask][u] > 0:  # @16
                        counts[size] += dp[mask][u]  # @17
                        for v in range(0, 9):  # @18
                            if size < n and (mask & (1 << v)) == 0:  # @19
                                row = u // 3 + v // 3  # @20
                                col = u % 3 + v % 3  # @21
                                mid = (row // 2) * 3 + col // 2  # @22
                                if row % 2 != 0 or col % 2 != 0 or (mask & (1 << mid)) != 0:  # @23
                                    dp[mask | (1 << v)][v] += dp[mask][u]  # @24
        for length in range(m, n + 1):  # @32
            total += counts[length]  # @33
        return total  # @35
# %%
def solve(data, s):
    m=data.range(data.num(),1,9)
    n=data.range(data.num(),1,9)
    data.check(m <= n,"长度区间无效。")
    return s.numberOfPatterns(m,n)

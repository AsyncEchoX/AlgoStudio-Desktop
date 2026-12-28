class Solution:  # @4 把解法和辅助方法放在同一类中。
    def spiralOrder(self, a: list[list[int]]) -> list[int]:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        ans = []  # @7
        seen = [[False] * n for _ in range(m)]  # @8
        dr = [0, 1, 0, -1]  # @9
        dc = [1, 0, -1, 0]  # @10
        r, c, d = 0, 0, 0  # @11
        for i in range(m * n):  # @12
            ans.append(a[r][c])  # @13
            seen[r][c] = True  # @14
            if i + 1 == m * n:  # @15
                break  # @- 结束当前循环，转到循环之后。
            x, y = r + dr[d], c + dc[d]  # @16
            if x < 0 or x >= m or y < 0 or y >= n or seen[x][y]:  # @17
                d = (d + 1) % 4  # @18
            r += dr[d]  # @20
            c += dc[d]  # @21
        return ans  # @23
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a[0]) <= 16), '矩阵最多 16 行、16 列')
    return s.spiralOrder(a)

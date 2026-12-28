class Solution:  # @4 把解法和辅助方法放在同一类中。
    def numIslands(self, a: list[list[str]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        delta = [-1, 0, 1, 0, -1]  # @7
        count = 0  # @8
        for i in range(m):  # @9
            for j in range(n):  # @10
                if a[i][j] != '1':  # @11
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                count += 1  # @12
                r, c = i, j  # @13
                a[r][c] = 'S'  # @14
                while True:  # @15
                    d = 0  # @16
                    while d < 4:  # @17
                        x, y = r + delta[d], c + delta[d + 1]  # @18
                        if x >= 0 and x < m and y >= 0 and y < n and a[x][y] == '1':  # @19
                            break  # @- 结束当前循环，转到循环之后。
                        d += 1  # @20
                    if d < 4:  # @22
                        r += delta[d]  # @23
                        c += delta[d + 1]  # @24
                        a[r][c] = chr(ord('a') + d)  # @25
                    else:  # @26
                        startAt = a[r][c]  # @27
                        a[r][c] = '0'  # @28
                        if startAt == 'S':  # @29
                            break  # @- 结束当前循环，转到循环之后。
                        r -= delta[ord(startAt) - ord('a')]  # @30
                        c -= delta[ord(startAt) - ord('a') + 1]  # @31
        return count  # @36
# %%
def solve(data, s):
    g = data.chars()
    data.check(len(g) <= 8 and (len(g) == 0 or len(g[0]) <= 8), '最多 8 × 8 格')
    for row in g:
        data.check(re.fullmatch('[01]+', ''.join(row)), '每行只含 0、1，行间用空格分隔')
    return s.numIslands(g)

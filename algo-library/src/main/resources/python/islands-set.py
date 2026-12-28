class Solution:  # @4 把解法和辅助方法放在同一类中。
    def numIslands(self, a: list[list[str]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        parent = [0] * m * n  # @7
        size = [0] * m * n  # @8
        parent[:] = [-1] * len(parent)  # @9
        count = 0  # @10
        for i in range(m):  # @11
            for j in range(n):  # @12
                if a[i][j] == '0':  # @13
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                p = i * n + j  # @14
                parent[p] = p  # @15
                size[p] = 1  # @16
                count += 1  # @17
                for side in range(2):  # @18
                    if side == 1 and j == 0:  # @19
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    q = p - n if side == 0 else p - 1  # @20
                    if q < 0 or parent[q] < 0:  # @21
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    x, y = self.find(parent, p), self.find(parent, q)  # @22
                    if x == y:  # @23
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    if size[x] < size[y]:  # @24
                        tmp = x  # @25
                        x = y  # @26
                        y = tmp  # @27
                    parent[y] = x  # @29
                    size[x] += size[y]  # @30
                    count -= 1  # @31
        return count  # @35

    def find(self, parent: list[int], p: int) -> int:  # @37
        while p != parent[p]:  # @38
            parent[p] = parent[parent[p]]  # @39
            p = parent[p]  # @40
        return p  # @42
# %%
def solve(data, s):
    g = data.chars()
    data.check(len(g) <= 8 and (len(g) == 0 or len(g[0]) <= 8), '最多 8 × 8 格')
    for row in g:
        data.check(re.fullmatch('[01]+', ''.join(row)), '每行只含 0、1，行间用空格分隔')
    return s.numIslands(g)

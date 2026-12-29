class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getMaximumGold(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        pos = [0] * (m * n)  # @8
        gold = [0] * (m * n)  # @9
        k = 0  # @10
        for r in range(0, m):  # @11
            for c in range(0, n):  # @12
                if grid[r][c] > 0:  # @13
                    pos[k] = r * n + c  # @14
                    gold[k] = grid[r][c]  # @15
                    k += 1  # @16
        best = 0  # @20
        path = [0] * (k)  # @21
        cursor = [0] * (k)  # @22
        used = [0] * (k)  # @23
        for first in range(0, k):  # @24
            d = 0  # @25
            path[0] = first  # @26
            used[first] = 1  # @27
            cursor[0] = 0  # @28
            total = gold[first]  # @29
            while d >= 0:  # @30
                u = path[d]  # @31
                best = max(best, total)  # @32
                if cursor[d] == k:  # @33
                    used[u] = 0  # @34
                    total -= gold[u]  # @35
                    d -= 1  # @36
                else:  # @38
                    v = cursor[d]  # @39
                    cursor[d] += 1  # @40
                    gap = abs(pos[u] // n - pos[v] // n) + abs(pos[u] % n - pos[v] % n)  # @41
                    if gap == 1 and used[v] == 0:  # @42
                        d += 1  # @43
                        path[d] = v  # @44
                        used[v] = 1  # @45
                        cursor[d] = 0  # @46
                        total += gold[v]  # @47
        return best  # @52
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=5,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,100)
    data.check(len(a[0])<=5 and sum(x>0 for row in a for x in row)<=7,"网格过大。")
    return s.getMaximumGold(a)

from bisect import bisect_left, insort  # @- 在有序前缀列表中查下界和插入。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxSumSubmatrix(self, grid: list[list[int]], k: int) -> int | None:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        best = -1000000  # @8
        for top in range(0, m):  # @9
            cols = [0] * (n)  # @10
            for bottom in range(top, m):  # @11
                for j in range(0, n):  # @12
                    cols[j] += grid[bottom][j]  # @13
                seen = []  # @15
                seen.append(0)  # @16
                sum = 0  # @17
                for r in range(0, n):  # @18
                    sum += cols[r]  # @19
                    limit = sum - k  # @20
                    prev = bisect_left(seen, limit)  # @21
                    if prev < len(seen):  # @22
                        candidate = sum - seen[prev]  # @23
                        best = max(best, candidate)  # @24
                    insort(seen, sum)  # @26
        if best == -1000000:  # @30
            return None  # @31
        return best  # @33
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a) > 0 and len(a) <= 6 and len(a[0]) <= 6,"矩阵尺寸无效。")
    for row in a:
        for x in row:data.range(x,-100,100)
    k=data.range(data.num(),-100000,100000)
    return s.maxSumSubmatrix(a,k)

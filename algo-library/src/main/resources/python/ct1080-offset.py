class Solution:  # @4 封装解法，每次处理一组独立输入。
    def largestOverlap(self, a: list[list[int]], b: list[list[int]]) -> int:  # @5
        n = len(a)  # @6
        best = 0  # @7
        src = []  # @8
        dst = []  # @9
        for r in range(0, n):  # @10
            for c in range(0, n):  # @11
                if a[r][c] == 1:  # @12
                    src.append(r * n + c)  # @13
                if b[r][c] == 1:  # @15
                    dst.append(r * n + c)  # @16
        width = 2 * n - 1  # @20
        count = [[0] * (width) for _ in range(width)]  # @21
        for p in src:  # @22
            for q in dst:  # @23
                dr = q // n - p // n + n - 1  # @24
                dc = q % n - p % n + n - 1  # @25
                count[dr][dc] += 1  # @26
                best = max(best, count[dr][dc])  # @27
        return best  # @30
# %%
def solve(data, s):
    a,b=data.grid(),data.grid()
    data.check(len(a) >= 1 and len(a) <= 6 and len(b) == len(a) and len(a[0]) == len(a) and len(b[0]) == len(a),"需要同尺寸的方阵。")
    for g in (a,b):
        for row in g:
            for x in row:data.range(x,0,1)
    return s.largestOverlap(a,b)

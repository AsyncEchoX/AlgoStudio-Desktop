class Solution:  # @4 封装本题解法。
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:  # @5
        n = len(matrix)  # @6
        cells = n * n  # @7
        fixed = [0] * (cells)  # @8
        import heapq; queue = []  # @9
        for j in range(0, n):  # @10
            code = (matrix[0][j] + 100) * cells + j  # @11
            heapq.heappush(queue, code)  # @12
        while queue:  # @14
            code = heapq.heappop(queue)  # @15
            id = code % cells  # @16
            if fixed[id] == 0:  # @17
                fixed[id] = 1  # @18
                cost = code // cells  # @19
                i = id // n  # @20
                j = id % n  # @21
                if i == n - 1:  # @22
                    return cost - 100 * n  # @23
                lo = max(0, j - 1)  # @25
                hi = min(n - 1, j + 1)  # @26
                for k in range(lo, hi + 1):  # @27
                    sum = cost + matrix[i + 1][k] + 100  # @28
                    next = sum * cells + (i + 1) * n + k  # @29
                    heapq.heappush(queue, next)  # @30
        return 0  # @34
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,-100,100)
    data.check(len(a)==len(a[0]),"需要方阵。")
    return s.minFallingPathSum(a)

class Solution:  # @4 封装解法，每次处理一组独立输入。
    def movingCount(self, m: int, n: int, k: int) -> int:  # @5
        board = [[0] * n for _ in range(m)]  # @6
        for r in range(0, m):  # @7
            for c in range(0, n):  # @8
                sum = r // 10 + r % 10 + c // 10 + c % 10  # @9
                board[r][c] = -1 if sum > k else 0  # @10
        parent = [0] * (m * n)  # @13
        parent[:] = [-1] * (m * n)  # @14
        for r in range(0, m):  # @15
            for c in range(0, n):  # @16
                if board[r][c] == 0:  # @17
                    for p in range(0, 2):  # @18
                        u = r - (1 if p == 0 else 0)  # @19
                        v = c - (1 if p == 1 else 0)  # @20
                        if u >= 0 and v >= 0 and board[u][v] == 0:  # @21
                            a = r * n + c  # @22
                            b = u * n + v  # @23
                            while parent[a] >= 0:  # @24
                                a = parent[a]  # @25
                            while parent[b] >= 0:  # @27
                                b = parent[b]  # @28
                            if a != b:  # @30
                                if parent[a] > parent[b]:  # @31
                                    tmp = a  # @32
                                    a = b  # @33
                                    b = tmp  # @34
                                parent[a] += parent[b]  # @36
                                parent[b] = a  # @37
        root = 0  # @44
        while parent[root] >= 0:  # @45
            root = parent[root]  # @46
        return -parent[root]  # @48
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) == 3, "请输入行数、列数和数位和上限。")
    return s.movingCount(data.range(a[0], 1, 12), data.range(a[1], 1, 12), data.range(a[2], 0, 20))

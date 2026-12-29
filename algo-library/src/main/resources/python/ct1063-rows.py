class Solution:  # @4 封装解法，每次处理一组独立输入。
    def rangeSums(self, a: list[list[int]], ops: list[list[int]]) -> list[int]:  # @5
        m = len(a)  # @6
        n = len(a[0])  # @7
        out = []  # @8
        prefix = [[0] * (n + 1) for _ in range(m)]  # @9
        for r in range(0, m):  # @10
            for c in range(0, n):  # @11
                prefix[r][c + 1] = prefix[r][c] + a[r][c]  # @12
        for p in ops:  # @15
            r = p[1]  # @16
            c = p[2]  # @17
            if p[0] == 0:  # @18
                delta = p[3] - a[r][c]  # @19
                a[r][c] = p[3]  # @20
                for j in range(c + 1, n + 1):  # @21
                    prefix[r][j] += delta  # @22
            else:  # @25
                total = 0  # @26
                for i in range(r, p[3] + 1):  # @27
                    total += prefix[i][p[4] + 1] - prefix[i][c]  # @28
                out.append(total)  # @30
        return out  # @33
# %%
def solve(data, s):
    a,ops=data.grid(),data.grid()
    data.check(len(a) >= 1 and len(a) <= 6 and len(a[0]) <= 6 and len(ops) <= 16 and (len(ops) == 0 or len(ops[0]) == 5),"尺寸或操作数量无效。")
    for row in a:
        for v in row:data.range(v,-1000000,1000000)
    for p in ops:
        data.check(p[1] >= 0 and p[1] < len(a) and p[2] >= 0 and p[2] < len(a[0]) and ((p[0] == 0 and p[3] >= -1000000 and p[3] <= 1000000 and p[4] == 0) or (p[0] == 1 and p[3] >= p[1] and p[3] < len(a) and p[4] >= p[2] and p[4] < len(a[0]))),"修改或查询操作无效。")

    return s.rangeSums(a,ops)

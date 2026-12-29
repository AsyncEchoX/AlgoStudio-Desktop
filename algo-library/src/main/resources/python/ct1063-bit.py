class Solution:  # @4 封装解法，每次处理一组独立输入。
    def rangeSums(self, a: list[list[int]], ops: list[list[int]]) -> list[int]:  # @5
        m = len(a)  # @6
        n = len(a[0])  # @7
        out = []  # @8
        bit = [[0] * (n + 1) for _ in range(m + 1)]  # @9
        size = m * n  # @10
        count = len(ops)  # @11
        for step in range(0, size + count):  # @12
            init = step < size  # @13
            if init or ops[step - size][0] == 0:  # @14
                r = step // n if init else ops[step - size][1]  # @15
                c = step % n if init else ops[step - size][2]  # @16
                value = a[r][c] if init else ops[step - size][3]  # @17
                delta = value if init else value - a[r][c]  # @18
                a[r][c] = value  # @19
                x = r + 1  # @20
                while x <= m:  # @21
                    y = c + 1  # @22
                    while y <= n:  # @23
                        bit[x][y] += delta  # @24
                        y += y & -y  # @25
                    x += x & -x  # @27
            else:  # @30
                p = ops[step - size]  # @31
                total = 0  # @32
                for corner in range(0, 4):  # @33
                    x = p[3] + 1 if corner < 2 else p[1]  # @34
                    limit = p[4] + 1 if corner % 2 == 0 else p[2]  # @35
                    sign = 1 if corner in (0,3) else -1  # @36
                    while x > 0:  # @37
                        y = limit  # @38
                        while y > 0:  # @39
                            total += sign * bit[x][y]  # @40
                            y -= y & -y  # @41
                        x -= x & -x  # @43
                out.append(total)  # @46
        return out  # @49
# %%
def solve(data, s):
    a,ops=data.grid(),data.grid()
    data.check(len(a) >= 1 and len(a) <= 6 and len(a[0]) <= 6 and len(ops) <= 16 and (len(ops) == 0 or len(ops[0]) == 5),"尺寸或操作数量无效。")
    for row in a:
        for v in row:data.range(v,-1000000,1000000)
    for p in ops:
        data.check(p[1] >= 0 and p[1] < len(a) and p[2] >= 0 and p[2] < len(a[0]) and ((p[0] == 0 and p[3] >= -1000000 and p[3] <= 1000000 and p[4] == 0) or (p[0] == 1 and p[3] >= p[1] and p[3] < len(a) and p[4] >= p[2] and p[4] < len(a[0]))),"修改或查询操作无效。")

    return s.rangeSums(a,ops)

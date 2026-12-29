class Solution:  # @4 封装本题解法。
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:  # @5
        mod = 1000000007  # @6
        stay = [[0] * (maxMove + 1) for _ in range(2)]  # @7
        for axis in range(0, 2):  # @8
            size = m if axis == 0 else n  # @9
            start = startRow if axis == 0 else startColumn  # @10
            row = [0] * (size)  # @11
            row[start] = 1  # @12
            stay[axis][0] = 1  # @13
            for d in range(1, maxMove + 1):  # @14
                next = [0] * (size)  # @15
                for j in range(0, size):  # @16
                    if j > 0:  # @17
                        next[j] = row[j - 1]  # @18
                    if j + 1 < size:  # @20
                        next[j] = (next[j] + row[j + 1]) % mod  # @21
                    stay[axis][d] = (stay[axis][d] + next[j]) % mod  # @23
                row = next  # @25
        choose = [0] * (maxMove + 1)  # @28
        choose[0] = 1  # @29
        prev = 1  # @30
        total = 0  # @31
        for d in range(1, maxMove + 1):  # @32
            for i in range(d, 0, -1):  # @33
                choose[i] = (choose[i] + choose[i - 1]) % mod  # @34
            inside = 0  # @36
            for i in range(0, d + 1):  # @37
                part = choose[i] * stay[0][i] % mod  # @38
                inside = (inside + part * stay[1][d - i]) % mod  # @39
            total = (total + 4 * prev - inside + mod) % mod  # @41
            prev = inside  # @42
        return total  # @44
# %%
def solve(data, s):
    a = data.range(data.num(),1,50)
    b = data.range(data.num(),1,50)
    c = data.range(data.num(),0,50)
    d = data.range(data.num(),0,49)
    e = data.range(data.num(),0,49)
    data.range(d,0,a-1)
    data.range(e,0,b-1)
    return s.findPaths(a, b, c, d, e)

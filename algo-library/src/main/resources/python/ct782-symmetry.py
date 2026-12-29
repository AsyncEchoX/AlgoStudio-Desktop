class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numberOfPatterns(self, m: int, n: int) -> int:  # @5
        total = 0  # @6
        counts = [0] * (10)  # @7
        roots = [0,1,4]  # @8
        weight = [4,4,1]  # @9
        path = [0] * (9)  # @10
        used = [0] * (9)  # @11
        cursor = [0] * (9)  # @12
        for i in range(0, 3):  # @13
            d = 0  # @14
            path[0] = roots[i]  # @15
            used[path[0]] = 1  # @16
            cursor[0] = 0  # @17
            counts[1] += weight[i]  # @18
            while d >= 0:  # @19
                u = path[d]  # @20
                if d + 1 == n or cursor[d] == 9:  # @21
                    used[u] = 0  # @22
                    d -= 1  # @23
                else:  # @25
                    v = cursor[d]  # @26
                    cursor[d] += 1  # @27
                    if used[v] == 0:  # @28
                        row = u // 3 + v // 3  # @29
                        col = u % 3 + v % 3  # @30
                        mid = (row // 2) * 3 + col // 2  # @31
                        if row % 2 != 0 or col % 2 != 0 or used[mid] == 1:  # @32
                            d += 1  # @33
                            path[d] = v  # @34
                            used[v] = 1  # @35
                            cursor[d] = 0  # @36
                            counts[d + 1] += weight[i]  # @37
        for length in range(m, n + 1):  # @43
            total += counts[length]  # @44
        return total  # @46
# %%
def solve(data, s):
    m=data.range(data.num(),1,9)
    n=data.range(data.num(),1,9)
    data.check(m <= n,"长度区间无效。")
    return s.numberOfPatterns(m,n)

class Solution:  # @4 封装本题解法。
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:  # @5
        m = len(s2)  # @6
        seen = [0] * (m)  # @7
        gain = [0] * (m)  # @8
        pos = 0  # @9
        used = 0  # @10
        count = 0  # @11
        while used < n1:  # @12
            if seen[pos] > 0:  # @13
                period = used - (seen[pos] - 1)  # @14
                rounds = (n1 - used) // period  # @15
                count += rounds * (count - gain[pos])  # @16
                used += rounds * period  # @17
            else:  # @18
                seen[pos] = used + 1  # @19
                gain[pos] = count  # @20
            if used < n1:  # @22
                for i in range(0, len(s1)):  # @23
                    if s1[i] == s2[pos]:  # @24
                        pos += 1  # @25
                        if pos == m:  # @26
                            pos = 0  # @27
                            count += 1  # @28
                used += 1  # @32
        return count // n2  # @35
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,32)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.range(data.num(),1,1000000)
    c = data.line()
    data.range(len(c),1,32)
    data.check(all('a' <= ch <= 'z' for ch in c),"请检查字符串字符。")
    d = data.range(data.num(),1,1000000)
    return s.getMaxRepetitions(a, b, c, d)

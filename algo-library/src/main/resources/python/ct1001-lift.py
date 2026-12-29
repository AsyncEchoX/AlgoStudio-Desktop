class Solution:  # @4 封装本题解法。
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:  # @5
        m = len(s2)  # @6
        jump = [0] * (m)  # @7
        gain = [0] * (m)  # @8
        for start in range(0, m):  # @9
            pos = start  # @10
            count = 0  # @11
            for i in range(0, len(s1)):  # @12
                if s1[i] == s2[pos]:  # @13
                    pos += 1  # @14
                    if pos == m:  # @15
                        pos = 0  # @16
                        count += 1  # @17
            jump[start] = pos  # @21
            gain[start] = count  # @22
        left = n1  # @24
        pos = 0  # @25
        count = 0  # @26
        while left > 0:  # @27
            if (left & 1) == 1:  # @28
                count += gain[pos]  # @29
                pos = jump[pos]  # @30
            next = [0] * (m)  # @32
            extra = [0] * (m)  # @33
            for i in range(0, m):  # @34
                next[i] = jump[jump[i]]  # @35
                extra[i] = gain[i] + gain[jump[i]]  # @36
            jump = next  # @38
            gain = extra  # @39
            left >>= 1  # @40
        return count // n2  # @42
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

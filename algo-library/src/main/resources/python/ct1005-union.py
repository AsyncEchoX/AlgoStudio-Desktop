class Solution:  # @4 封装解法，每次处理一组独立输入。
    def smallestEquivalentString(self, s1: str, s2: str, base: str) -> str:  # @5
        m = len(s1)  # @6
        rep = [0] * (26)  # @7
        for i in range(0, 26):  # @8
            rep[i] = i  # @9
        for i in range(0, m):  # @11
            x = ord(s1[i]) - ord('a')  # @12
            y = ord(s2[i]) - ord('a')  # @13
            while rep[x] != x:  # @14
                x = rep[x]  # @15
            while rep[y] != y:  # @17
                y = rep[y]  # @18
            rep[max(x, y)] = min(x, y)  # @20
        n = len(base)  # @22
        out = []  # @23
        for i in range(0, n):  # @24
            z = ord(base[i]) - ord('a')  # @25
            while rep[z] != z:  # @26
                z = rep[z]  # @27
            out.append(chr(ord('a') + z))  # @29
        return "".join(out)  # @31
# %%
def solve(data, s):
    a,b,t=data.line(),data.line(),data.line()
    data.check(len(a)==len(b) and all(re.fullmatch("[a-z]{1,40}",x) for x in (a,b,t)),"字符串格式无效。")
    return s.smallestEquivalentString(a,b,t)

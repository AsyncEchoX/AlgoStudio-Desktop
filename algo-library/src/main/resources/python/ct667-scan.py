class Solution:  # @4 封装本题解法。
    def shortestToChar(self, s: str, c: str) -> list[int]:  # @5
        n = len(s)  # @6
        dist = [0] * (n)  # @7
        last = -n  # @8
        for i in range(0, n):  # @9
            if s[i] == c[0]:  # @10
                last = i  # @11
            dist[i] = i - last  # @13
        last = 2 * n  # @15
        for i in range(n - 1, 0 - 1, -1):  # @16
            if s[i] == c[0]:  # @17
                last = i  # @18
            dist[i] = min(dist[i], last - i)  # @20
        return dist  # @22
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,48)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,1)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    data.check(b in a,"目标字符必须已出现。")
    return s.shortestToChar(a, b)

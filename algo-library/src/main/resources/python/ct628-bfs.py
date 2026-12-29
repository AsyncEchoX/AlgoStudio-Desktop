class Solution:  # @4 封装本题解法。
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:  # @5
        m = len(str1)  # @6
        n = len(str2)  # @7
        dist = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        path = [[""] * (n + 1) for _ in range(m + 1)]  # @9
        queue = [0] * ((m + 1) * (n + 1))  # @10
        head = 0  # @11
        tail = 1  # @12
        dist[0][0] = 1  # @13
        path[0][0] = ""  # @14
        while head < tail:  # @15
            code = queue[head]  # @16
            head += 1  # @17
            i = code // (n + 1)  # @18
            j = code % (n + 1)  # @19
            for c in range(0, 26):  # @20
                ch = chr(ord('a') + c)  # @21
                x = i  # @22
                y = j  # @23
                if i < m and str1[i] == ch:  # @24
                    x += 1  # @25
                if j < n and str2[j] == ch:  # @27
                    y += 1  # @28
                if dist[x][y] == 0:  # @30
                    dist[x][y] = dist[i][j] + 1  # @31
                    path[x][y] = path[i][j] + ch  # @32
                    queue[tail] = x * (n + 1) + y  # @33
                    tail += 1  # @34
        return path[m][n]  # @38
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,12)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,12)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.shortestCommonSupersequence(a, b)

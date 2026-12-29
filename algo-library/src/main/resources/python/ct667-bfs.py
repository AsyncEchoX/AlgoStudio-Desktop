class Solution:  # @4 封装本题解法。
    def shortestToChar(self, s: str, c: str) -> list[int]:  # @5
        n = len(s)  # @6
        dist = [0] * (n)  # @7
        queue = [0] * (n)  # @8
        head = 0  # @9
        tail = 0  # @10
        for i in range(0, n):  # @11
            if s[i] == c[0]:  # @12
                queue[tail] = i  # @13
                tail += 1  # @14
            else:  # @15
                dist[i] = -1  # @16
        while head < tail:  # @19
            i = queue[head]  # @20
            head += 1  # @21
            for d in (-1, 1):  # @22
                j = i + d  # @23
                if j >= 0 and j < n and dist[j] < 0:  # @24
                    dist[j] = dist[i] + 1  # @25
                    queue[tail] = j  # @26
                    tail += 1  # @27
        return dist  # @31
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

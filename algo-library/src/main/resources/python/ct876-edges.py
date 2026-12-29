class Solution:  # @4 封装本题解法。
    def encode(self, s: str) -> str:  # @5
        n = len(s)  # @6
        edge = [[""] * (n + 1) for _ in range(n + 1)]  # @7
        path = [""] * (n + 1)  # @8
        for l in range(n - 1, 0 - 1, -1):  # @9
            edge[l][l + 1] = s[l]  # @10
            for j in range(l + 1, n + 1):  # @11
                path[j] = s[l:j]  # @12
            for j in range(l + 1, n + 1):  # @14
                width = j - l  # @15
                for r in range(j + 1, n + 1):  # @16
                    label = edge[j][r]  # @17
                    if label and len(path[j]) + len(label) < len(path[r]):  # @18
                        path[r] = path[j] + label  # @19
                r = j + width  # @22
                count = 2  # @23
                while r <= n and s[l:j] == s[r - width:r]:  # @24
                    label = str(count) + "[" + path[j] + "]"  # @25
                    if len(label) < len(path[r]):  # @26
                        edge[l][r] = label  # @27
                        path[r] = label  # @28
                    r += width  # @30
                    count += 1  # @31
        return path[n]  # @35
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,32)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.encode(a)

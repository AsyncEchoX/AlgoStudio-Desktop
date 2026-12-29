class Solution:  # @4 封装本题解法。
    def longestAwesome(self, s: str) -> int:  # @5
        n = len(s)  # @6
        first = [0] * (1024)  # @7
        for k in range(1, 1024):  # @8
            first[k] = n + 1  # @9
        mask = 0  # @11
        best = 0  # @12
        for i in range(0, n):  # @13
            x = int(s[i])  # @14
            mask ^= 1 << x  # @15
            best = max(best, i + 1 - first[mask])  # @16
            for d in range(0, 10):  # @17
                other = mask ^ (1 << d)  # @18
                best = max(best, i + 1 - first[other])  # @19
            first[mask] = min(first[mask], i + 1)  # @21
        return best  # @23
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all(ch in "0123456789" for ch in a),"请检查字符串字符。")
    return s.longestAwesome(a)

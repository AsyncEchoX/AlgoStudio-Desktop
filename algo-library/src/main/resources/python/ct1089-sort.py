class Solution:  # @4 封装本题解法。
    def minDeletions(self, s: str) -> int:  # @5
        n = len(s)  # @6
        freq = [0] * (26)  # @7
        for i in range(0, n):  # @8
            x = ord(s[i]) - ord('a')  # @9
            freq[x] += 1  # @10
        total = 0  # @12
        freq.sort()  # @13
        cap = n  # @14
        for i in range(25, 0 - 1, -1):  # @15
            keep = min(freq[i], cap)  # @16
            total += freq[i] - keep  # @17
            cap = max(0, keep - 1)  # @18
        return total  # @20
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.minDeletions(a)

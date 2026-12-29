class Solution:  # @4 封装本题解法。
    def minDeletions(self, s: str) -> int:  # @5
        n = len(s)  # @6
        freq = [0] * (26)  # @7
        for i in range(0, n):  # @8
            x = ord(s[i]) - ord('a')  # @9
            freq[x] += 1  # @10
        total = 0  # @12
        bucket = [0] * (n + 1)  # @13
        for i in range(0, 26):  # @14
            bucket[freq[i]] += 1  # @15
        for f in range(n, 0, -1):  # @17
            if bucket[f] > 1:  # @18
                extra = bucket[f] - 1  # @19
                bucket[f] = 1  # @20
                bucket[f - 1] += extra  # @21
                total += extra  # @22
        return total  # @25
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.minDeletions(a)

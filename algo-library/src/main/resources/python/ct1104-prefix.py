class Solution:  # @4 封装本题解法。
    def maxVowels(self, s: str, k: int) -> int:  # @5
        n = len(s)  # @6
        vowels = "aeiou"  # @7
        best = 0  # @8
        prefix = [0] * (n + 1)  # @9
        for i in range(0, n):  # @10
            prefix[i + 1] = prefix[i]  # @11
            if s[i] in vowels:  # @12
                prefix[i + 1] += 1  # @13
        for l in range(0, n - k + 1):  # @16
            count = prefix[l + k] - prefix[l]  # @17
            best = max(best, count)  # @18
        return best  # @20
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.range(data.num(),1,120)
    data.range(b,1,len(a))
    return s.maxVowels(a, b)

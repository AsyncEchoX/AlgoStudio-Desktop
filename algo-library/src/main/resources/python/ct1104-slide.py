class Solution:  # @4 封装本题解法。
    def maxVowels(self, s: str, k: int) -> int:  # @5
        n = len(s)  # @6
        vowels = "aeiou"  # @7
        best = 0  # @8
        count = 0  # @9
        for i in range(0, n):  # @10
            if s[i] in vowels:  # @11
                count += 1  # @12
            if i >= k and s[i - k] in vowels:  # @14
                count -= 1  # @15
            if i + 1 >= k:  # @17
                best = max(best, count)  # @18
        return best  # @21
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.range(data.num(),1,120)
    data.range(b,1,len(a))
    return s.maxVowels(a, b)

class Solution:  # @4 封装本题解法。
    def countBinarySubstrings(self, s: str) -> int:  # @5
        n = len(s)  # @6
        total = 0  # @7
        for i in range(1, n):  # @8
            if s[i - 1] != s[i]:  # @9
                left = i - 1  # @10
                right = i  # @11
                while left >= 0 and right < n and s[left] == s[i - 1] and s[right] == s[i]:  # @12
                    total += 1  # @13
                    left -= 1  # @14
                    right += 1  # @15
        return total  # @19
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all(ch in "01" for ch in a),"请检查字符串字符。")
    return s.countBinarySubstrings(a)

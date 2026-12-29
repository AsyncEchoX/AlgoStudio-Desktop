class Solution:  # @4 封装本题解法。
    def breakPalindrome(self, palindrome: str) -> str:  # @5
        n = len(palindrome)  # @6
        if n == 1:  # @7
            return ""  # @8
        chars = list(palindrome)  # @10
        half = n // 2  # @11
        for i in range(0, half):  # @12
            if chars[i] != 'a':  # @13
                chars[i] = 'a'  # @14
                return "".join(chars)  # @15
        chars[n - 1] = 'b'  # @18
        return "".join(chars)  # @19
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,48)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    data.check(a==a[::-1],"需要回文串。")
    return s.breakPalindrome(a)

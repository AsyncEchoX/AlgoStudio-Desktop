class Solution:  # @4 封装本题解法。
    def breakPalindrome(self, palindrome: str) -> str:  # @5
        n = len(palindrome)  # @6
        letters = "abcdefghijklmnopqrstuvwxyz"  # @7
        best = ""  # @8
        for i in range(0, n):  # @9
            mirror = n - 1 - i  # @10
            if i != mirror:  # @11
                for j in range(0, 26):  # @12
                    ch = letters[j]  # @13
                    if ch != palindrome[i]:  # @14
                        candidate = palindrome[:i] + ch + palindrome[i + 1:]  # @15
                        if not best or candidate < best:  # @16
                            best = candidate  # @17
        return best  # @23
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,48)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    data.check(a==a[::-1],"需要回文串。")
    return s.breakPalindrome(a)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isPalindrome(self, text: str) -> bool:  # @5
        clean = []  # @6
        for ch in text:  # @7
            if ch.isalnum():  # @8
                clean.append(ch.lower())  # @9
        word = ''.join(clean)  # @12
        backward = word[::-1]  # @13
        return word == backward  # @14
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 100, "text 长度应在 0 到 100 之间。")
    for symbol in text:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.isPalindrome(text)

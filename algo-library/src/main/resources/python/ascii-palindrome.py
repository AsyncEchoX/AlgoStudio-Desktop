class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isPalindrome(self, text: str) -> bool:  # @5
        left = 0  # @6
        right = len(text) - 1  # @7
        while left < right:  # @8
            if not text[left].isalnum():  # @9
                left += 1  # @10
                continue  # @11
            if not text[right].isalnum():  # @13
                right -= 1  # @14
                continue  # @15
            if text[left].lower() != text[right].lower():  # @17
                return False  # @18
            left += 1  # @20
            right -= 1  # @21
        return True  # @23
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 100, "text 长度应在 0 到 100 之间。")
    for symbol in text:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.isPalindrome(text)

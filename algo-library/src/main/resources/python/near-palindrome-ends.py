class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validPalindrome(self, text: str) -> bool:  # @5
        left = 0  # @6
        right = len(text) - 1  # @7
        while left < right and text[left] == text[right]:  # @8
            left += 1  # @9
            right -= 1  # @10
        if left >= right:  # @12
            return True  # @13
        removeLeft = self.palindrome(text, left + 1, right)  # @15
        if removeLeft:  # @16
            return True  # @17
        removeRight = self.palindrome(text, left, right - 1)  # @19
        return removeRight  # @20

    def palindrome(self, text: str, left: int, right: int) -> bool:  # @23
        while left < right:  # @24
            if text[left] != text[right]:  # @25
                return False  # @26
            left += 1  # @28
            right -= 1  # @29
        return True  # @31
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.validPalindrome(text)

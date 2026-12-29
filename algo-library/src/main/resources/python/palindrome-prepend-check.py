class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestPalindrome(self, text: str) -> str:  # @5
        length = len(text)  # @6
        while length > 0:  # @7
            left = 0  # @8
            right = length - 1  # @9
            while left < right and text[left] == text[right]:  # @10
                left += 1  # @11
                right -= 1  # @12
            if left >= right:  # @14
                break  # @15
            length -= 1  # @17
        tail = text[length:]  # @19
        return tail[::-1] + text  # @20
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 52, "text 长度应在 0 到 52 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.shortestPalindrome(text)

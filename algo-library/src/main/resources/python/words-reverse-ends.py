class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverseWords(self, text: str) -> str:  # @5
        letters = list(text)  # @6
        start = 0  # @7
        while start < len(letters):  # @8
            end = start  # @9
            while end < len(letters) and letters[end] != ' ':  # @10
                end += 1  # @11
            left = start  # @13
            right = end - 1  # @14
            while left < right:  # @15
                tmp = letters[left]  # @16
                letters[left] = letters[right]  # @17
                letters[right] = tmp  # @18
                left += 1  # @19
                right -= 1  # @20
            start = end + 1  # @22
        if len(letters) == 0:  # @24
            return ""  # @25
        return ''.join(letters)  # @27
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 80, "text 长度应在 0 到 80 之间。")
    for symbol in text:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.reverseWords(text)

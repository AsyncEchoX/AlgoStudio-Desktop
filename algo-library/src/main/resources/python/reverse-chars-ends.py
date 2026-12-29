class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverseString(self, letters: list[str]) -> str:  # @5
        left = 0  # @6
        right = len(letters) - 1  # @7
        if left >= right:  # @8
            return ''.join(letters)  # @9
        while left < right:  # @11
            tmp = letters[left]  # @12
            letters[left] = letters[right]  # @13
            letters[right] = tmp  # @14
            left += 1  # @15
            right -= 1  # @16
        return ''.join(letters)  # @18
# %%
def solve(data, s):
    letters = list(data.line())
    data.check(0 <= len(letters) and len(letters) <= 80, "letters 长度应在 0 到 80 之间。")
    for symbol in letters:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.reverseString(letters)

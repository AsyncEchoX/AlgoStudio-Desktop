class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def permutation(self, text: str) -> list[str]:  # @5
        letters = list(text)  # @6
        letters.sort()  # @7
        result = []  # @8
        while True:  # @9
            result.append(''.join(letters))  # @10
            i = len(letters) - 2  # @11
            while i >= 0 and letters[i] >= letters[i + 1]:  # @12
                i -= 1  # @13
            if i < 0:  # @15
                break  # @16
            j = len(letters) - 1  # @18
            while letters[j] <= letters[i]:  # @19
                j -= 1  # @20
            temp = letters[i]  # @22
            letters[i] = letters[j]  # @23
            letters[j] = temp  # @24
            left = i + 1  # @25
            right = len(letters) - 1  # @26
            while left < right:  # @27
                temp = letters[left]  # @28
                letters[left] = letters[right]  # @29
                letters[right] = temp  # @30
                left += 1  # @31
                right -= 1  # @32
        return result  # @35
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 6, "text 长度应在 1 到 6 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.permutation(text)

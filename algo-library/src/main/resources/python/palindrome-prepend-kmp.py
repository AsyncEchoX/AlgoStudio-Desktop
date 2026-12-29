class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestPalindrome(self, text: str) -> str:  # @5
        rev = text[::-1]  # @6
        joined = text + "#" + rev  # @7
        prefix = [0] * (len(joined))  # @8
        for i in range(1, len(joined)):  # @9
            j = prefix[i - 1]  # @10
            while j > 0 and joined[i] != joined[j]:  # @11
                j = prefix[j - 1]  # @12
            if joined[i] == joined[j]:  # @14
                j += 1  # @15
            prefix[i] = j  # @17
        length = prefix[len(joined) - 1]  # @19
        return rev[:len(text) - length] + text  # @20
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 52, "text 长度应在 0 到 52 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.shortestPalindrome(text)

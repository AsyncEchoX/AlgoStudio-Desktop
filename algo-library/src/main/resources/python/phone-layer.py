class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def letterCombinations(self, digits: str) -> list[str]:  # @5
        ans = []  # @6
        if len(digits) == 0:  # @7
            return ans  # @8
        keys = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]  # @10
        ans.append("")  # @11
        for button in digits:  # @12
            letters = keys[int(button)]  # @13
            layer = []  # @14
            for prefix in ans:  # @15
                for ch in letters:  # @16
                    layer.append(prefix + ch)  # @17
            ans = layer  # @20
        return ans  # @22
# %%
def solve(data, s):
    digits = data.line()
    data.check(0 <= len(digits) and len(digits) <= 3, "digits 长度应在 0 到 3 之间。")
    for symbol in digits:
        data.check(symbol in "23456789", "请对照题目限定的字符范围输入。")
    return s.letterCombinations(digits)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def characterReplacement(self, text: str, k: int) -> int:  # @5
        best = 0  # @6
        tested = [0] * 26  # @7
        for j in range(len(text)):  # @8
            target = text[j]  # @9
            code = ord(target) - ord('A')  # @10
            if tested[code] != 0:  # @11
                continue  # @12
            tested[code] = 1  # @14
            left = 0  # @15
            changes = 0  # @16
            for right in range(len(text)):  # @17
                if text[right] != target:  # @18
                    changes += 1  # @19
                while changes > k:  # @21
                    if text[left] != target:  # @22
                        changes -= 1  # @23
                    left += 1  # @25
                best = max(best, right - left + 1)  # @27
        return best  # @30
# %%
def solve(data, s):
    text = data.line()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    data.check(0 <= k and k <= len(text), "替换次数为零至原串长度。")
    return s.characterReplacement(text, k)

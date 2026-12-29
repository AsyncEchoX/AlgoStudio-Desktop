class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def characterReplacement(self, text: str, k: int) -> int:  # @5
        counts = [0] * 26  # @6
        left = 0  # @7
        most = 0  # @8
        for right in range(len(text)):  # @9
            code = ord(text[right]) - ord('A')  # @10
            counts[code] += 1  # @11
            most = max(most, counts[code])  # @12
            if right - left + 1 > most + k:  # @13
                drop = ord(text[left]) - ord('A')  # @14
                counts[drop] -= 1  # @15
                left += 1  # @16
        return len(text) - left  # @19
# %%
def solve(data, s):
    text = data.line()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    data.check(0 <= k and k <= len(text), "替换次数为零至原串长度。")
    return s.characterReplacement(text, k)

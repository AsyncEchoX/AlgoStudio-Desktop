class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, text: str, k: int) -> str:  # @5
        buffer = list(text)  # @6
        count = [0] * (len(text))  # @7
        size = 0  # @8
        for ch in text:  # @9
            buffer[size] = ch  # @10
            count[size] = count[size - 1] + 1 if size > 0 and buffer[size - 1] == ch else 1  # @11
            size += 1  # @12
            if count[size - 1] == k:  # @13
                size -= k  # @14
        valid = buffer[:size]  # @17
        return ''.join(valid)  # @18
# %%
def solve(data, s):
    text = data.line()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(2 <= k and k <= 100, "k 取值为 2 至 100。")
    return s.removeDuplicates(text, k)

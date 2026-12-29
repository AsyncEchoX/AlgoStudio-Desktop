class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, text: str, k: int) -> str:  # @5
        stack = []  # @6
        counts = []  # @7
        for ch in text:  # @8
            if len(stack) > 0 and stack[-1] == ch:  # @9
                pos = len(counts) - 1  # @10
                counts[pos] += 1  # @11
            else:  # @12
                stack.append(ch)  # @13
                counts.append(1)  # @14
            if counts[-1] == k:  # @16
                stack.pop()  # @17
                counts.pop()  # @18
        out = []  # @21
        for i in range(len(stack)):  # @22
            out.extend(stack[i] * counts[i])  # @23
        return ''.join(out)  # @25
# %%
def solve(data, s):
    text = data.line()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(2 <= k and k <= 100, "k 取值为 2 至 100。")
    return s.removeDuplicates(text, k)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeKdigits(self, num: str, k: int) -> str:  # @5
        if k == len(num):  # @6
            return "0"  # @7
        stack = []  # @9
        for ch in num:  # @10
            while k > 0 and len(stack) > 0 and stack[len(stack) - 1] > ch:  # @11
                stack.pop()  # @12
                k -= 1  # @13
            stack.append(ch)  # @15
        while k > 0:  # @17
            stack.pop()  # @18
            k -= 1  # @19
        pos = 0  # @21
        while pos < len(stack) and stack[pos] == '0':  # @22
            pos += 1  # @23
        text = ''.join(stack)  # @25
        return "0" if pos == len(text) else text[pos:]  # @26
# %%
def solve(data, s):
    num = data.line()
    k = data.num()
    data.check(1 <= len(num) and len(num) <= 64, "num 长度应在 1 到 64 之间。")
    for symbol in num:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    data.check(0 <= k and k <= len(num), "删除数不能超过数字串长度。")
    return s.removeKdigits(num, k)

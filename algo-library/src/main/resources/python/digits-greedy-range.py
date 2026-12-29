class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeKdigits(self, num: str, k: int) -> str:  # @5
        start = 0  # @6
        out = []  # @7
        for i in range(len(num) - k):  # @8
            best = start  # @9
            for j in range(start + 1, k + i + 1):  # @10
                if num[j] < num[best]:  # @11
                    best = j  # @12
            if len(out) > 0 or num[best] != '0':  # @15
                out.append(num[best])  # @16
            start = best + 1  # @18
        return "0" if len(out) == 0 else ''.join(out)  # @20
# %%
def solve(data, s):
    num = data.line()
    k = data.num()
    data.check(1 <= len(num) and len(num) <= 64, "num 长度应在 1 到 64 之间。")
    for symbol in num:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    data.check(0 <= k and k <= len(num), "删除数不能超过数字串长度。")
    return s.removeKdigits(num, k)

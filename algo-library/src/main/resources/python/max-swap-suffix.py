class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximumSwap(self, num: int) -> int:  # @5
        text = str(num)  # @6
        digits = list(text)  # @7
        right = len(digits) - 1  # @8
        a = -1  # @9
        b = -1  # @10
        for i in range(len(digits) - 2, -1, -1):  # @11
            if digits[i] > digits[right]:  # @12
                right = i  # @13
            else:  # @14
                if digits[i] < digits[right]:  # @15
                    a = i  # @16
                    b = right  # @17
        if a >= 0:  # @21
            tmp = digits[a]  # @22
            digits[a] = digits[b]  # @23
            digits[b] = tmp  # @24
        return int(''.join(digits))  # @26
# %%
def solve(data, s):
    num = data.num()
    data.check(0 <= num and num <= 100000000, "num 取值为 0 至 100000000。")
    return s.maximumSwap(num)

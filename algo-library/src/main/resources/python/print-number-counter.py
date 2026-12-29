class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def printNumbers(self, n: int) -> list[int]:  # @5
        digits = ['\0'] * n  # @6
        digits[:] = ['0'] * len(digits)  # @7
        sequenceOut = []  # @8
        while True:  # @9
            pos = n - 1  # @10
            while pos >= 0 and digits[pos] == '9':  # @11
                digits[pos] = '0'  # @12
                pos -= 1  # @13
            if pos < 0:  # @15
                break  # @16
            digits[pos] = chr(ord(digits[pos]) + 1)  # @18
            value = int(''.join(digits))  # @19
            sequenceOut.append(value)  # @20
        return sequenceOut  # @22
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 3, "n 取值为 1 至 3。")
    return s.printNumbers(n)

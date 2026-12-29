class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximumSwap(self, num: int) -> int:  # @5
        text = str(num)  # @6
        digits = list(text)  # @7
        last = [0] * 10  # @8
        last[:] = [-1] * len(last)  # @9
        for i in range(len(digits)):  # @10
            last[int(digits[i])] = i  # @11
        for i in range(len(digits)):  # @13
            current = int(digits[i])  # @14
            for value in range(9, current, -1):  # @15
                if last[value] > i:  # @16
                    j = last[value]  # @17
                    tmp = digits[i]  # @18
                    digits[i] = digits[j]  # @19
                    digits[j] = tmp  # @20
                    return int(''.join(digits))  # @21
        return num  # @25
# %%
def solve(data, s):
    num = data.num()
    data.check(0 <= num and num <= 100000000, "num 取值为 0 至 100000000。")
    return s.maximumSwap(num)

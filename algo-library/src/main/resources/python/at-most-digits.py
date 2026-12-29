class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def atMostNGivenDigitSet(self, digits: list[int], n: int) -> int:  # @5
        text = str(n)  # @6
        smaller = 0  # @7
        equal = True  # @8
        for i in range(len(text)):  # @9
            limit = int(text[i])  # @10
            smaller *= len(digits)  # @11
            if i > 0:  # @12
                smaller += len(digits)  # @13
            if equal:  # @15
                equal = False  # @16
                for x in digits:  # @17
                    if x < limit:  # @18
                        smaller += 1  # @19
                    if x == limit:  # @21
                        equal = True  # @22
        return smaller + 1 if equal else smaller  # @27
# %%
def solve(data, s):
    digits = data.ints()
    n = data.num()
    data.check(1 <= len(digits) and len(digits) <= 9, "digits 长度应在 1 到 9 之间。")
    for item in digits:
        data.check(1 <= item and item <= 9, "digits 每个值应在 1 至 9 之间。")
    for z in range(1, len(digits)):
        data.check(digits[z - 1] < digits[z], "输入需要严格递增。")
    data.check(1 <= n and n <= 1000000000, "n 取值为 1 至 1000000000。")
    return s.atMostNGivenDigitSet(digits, n)

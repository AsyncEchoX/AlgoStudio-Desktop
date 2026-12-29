class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def atMostNGivenDigitSet(self, digits: list[int], n: int) -> int:  # @5
        text = str(n)  # @6
        size = len(text)  # @7
        ways = [0] * size  # @8
        ways[0] = 1  # @9
        total = 0  # @10
        for i in range(1, size):  # @11
            ways[i] = ways[i - 1] * len(digits)  # @12
            total += ways[i]  # @13
        for i in range(size):  # @15
            limit = int(text[i])  # @16
            matched = False  # @17
            for x in digits:  # @18
                if x < limit:  # @19
                    total += ways[size - i - 1]  # @20
                if x == limit:  # @22
                    matched = True  # @23
            if not matched:  # @26
                return total  # @27
        return total + 1  # @30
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

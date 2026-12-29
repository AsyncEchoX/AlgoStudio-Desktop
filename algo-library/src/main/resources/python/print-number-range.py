class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def printNumbers(self, n: int) -> list[int]:  # @5
        limit = 1  # @6
        for i in range(n):  # @7
            limit *= 10  # @8
        sequenceOut = []  # @10
        for value in range(1, limit):  # @11
            sequenceOut.append(value)  # @12
        return sequenceOut  # @14
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 3, "n 取值为 1 至 3。")
    return s.printNumbers(n)

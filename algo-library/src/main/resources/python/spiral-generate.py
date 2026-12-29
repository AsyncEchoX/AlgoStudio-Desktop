class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def generateMatrix(self, n: int) -> list[list[int]]:  # @5
        grid = [[0] * n for _ in range(n)]  # @6
        low = 0  # @7
        high = n - 1  # @8
        value = 1  # @9
        while low < high:  # @10
            for j in range(low, high):  # @11
                grid[low][j] = value  # @12
                value += 1  # @13
            for i in range(low, high):  # @15
                grid[i][high] = value  # @16
                value += 1  # @17
            for j in range(high, low, -1):  # @19
                grid[high][j] = value  # @20
                value += 1  # @21
            for i in range(high, low, -1):  # @23
                grid[i][low] = value  # @24
                value += 1  # @25
            low += 1  # @27
            high -= 1  # @28
        if low == high:  # @30
            grid[low][low] = value  # @31
        return grid  # @33
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 10, "n 取值为 1 至 10。")
    return s.generateMatrix(n)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def getRow(self, rowIndex: int) -> list[int]:  # @5
        result = []  # @6
        current = 1  # @7
        result.append(1)  # @8
        for k in range(1, rowIndex + 1):  # @9
            current = current * (rowIndex - k + 1) // k  # @10
            result.append(current)  # @11
        return result  # @13
# %%
def solve(data, s):
    rowIndex = data.num()
    data.check(0 <= rowIndex and rowIndex <= 33, "rowIndex 取值为 0 至 33。")
    return s.getRow(rowIndex)

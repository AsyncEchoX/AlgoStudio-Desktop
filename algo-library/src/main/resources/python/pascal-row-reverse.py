class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def getRow(self, rowIndex: int) -> list[int]:  # @5
        row = []  # @6
        row.append(1)  # @7
        for level in range(1, rowIndex + 1):  # @8
            row.append(1)  # @9
            for i in range(level - 1, 0, -1):  # @10
                row[i] = row[i] + row[i - 1]  # @11
        return row  # @14
# %%
def solve(data, s):
    rowIndex = data.num()
    data.check(0 <= rowIndex and rowIndex <= 33, "rowIndex 取值为 0 至 33。")
    return s.getRow(rowIndex)

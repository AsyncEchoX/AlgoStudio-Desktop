class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def generate(self, numRows: int) -> list[list[int]]:  # @5
        answer = []  # @6
        for r in range(numRows):  # @7
            row = []  # @8
            value = 1  # @9
            for c in range(r + 1):  # @10
                row.append(value)  # @11
                value = value * (r - c) // (c + 1)  # @12
            answer.append(row)  # @14
        return answer  # @16
# %%
def solve(data, s):
    numRows = data.num()
    data.check(0 <= numRows and numRows <= 30, "numRows 取值为 0 至 30。")
    return s.generate(numRows)

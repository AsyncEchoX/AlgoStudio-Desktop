class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findContinuousSequence(self, target: int) -> list[list[int]]:  # @5
        left = 1  # @6
        right = 2  # @7
        total = 3  # @8
        result = []  # @9
        while left * 2 < target:  # @10
            if total < target:  # @11
                right += 1  # @12
                total += right  # @13
            else:  # @14
                if total == target:  # @15
                    row = []  # @16
                    for i in range(left, right + 1):  # @17
                        row.append(i)  # @18
                    result.append(row)  # @20
                total -= left  # @22
                left += 1  # @23
        return result  # @26
# %%
def solve(data, s):
    target = data.num()
    data.check(1 <= target and target <= 1200, "target 取值为 1 至 1200。")
    return s.findContinuousSequence(target)

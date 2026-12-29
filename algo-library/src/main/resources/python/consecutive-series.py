class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findContinuousSequence(self, target: int) -> list[list[int]]:  # @5
        length = 1  # @6
        while (length + 1) * (length + 2) // 2 <= target:  # @7
            length += 1  # @8
        answer = []  # @10
        for size in range(length, 1, -1):  # @11
            rest = target - size * (size - 1) // 2  # @12
            if rest % size == 0:  # @13
                first = rest // size  # @14
                row = []  # @15
                for i in range(size):  # @16
                    row.append(first + i)  # @17
                answer.append(row)  # @19
        return answer  # @22
# %%
def solve(data, s):
    target = data.num()
    data.check(1 <= target and target <= 1200, "target 取值为 1 至 1200。")
    return s.findContinuousSequence(target)

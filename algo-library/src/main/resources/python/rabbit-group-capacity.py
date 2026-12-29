class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numRabbits(self, answers: list[int]) -> int:  # @5
        seats = {}  # @6
        result = 0  # @7
        for x in answers:  # @8
            if seats.get(x, 0) == 0:  # @9
                result += x + 1  # @10
                seats[x] = x  # @11
            else:  # @12
                seats[x] -= 1  # @13
        return result  # @16
# %%
def solve(data, s):
    answers = data.ints()
    data.check(0 <= len(answers) and len(answers) <= 60, "answers 长度应在 0 到 60 之间。")
    for item in answers:
        data.check(0 <= item and item <= 1000000, "answers 每个值应在 0 至 1000000 之间。")
    return s.numRabbits(answers)

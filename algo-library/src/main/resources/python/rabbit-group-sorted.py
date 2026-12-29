class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numRabbits(self, answers: list[int]) -> int:  # @5
        answers.sort()  # @6
        result = 0  # @7
        i = 0  # @8
        while i < len(answers):  # @9
            j = i + 1  # @10
            while j < len(answers) and answers[j] == answers[i]:  # @11
                j += 1  # @12
            size = answers[i] + 1  # @14
            groups = (j - i + size - 1) // size  # @15
            result += groups * size  # @16
            i = j  # @17
        return result  # @19
# %%
def solve(data, s):
    answers = data.ints()
    data.check(0 <= len(answers) and len(answers) <= 60, "answers 长度应在 0 到 60 之间。")
    for item in answers:
        data.check(0 <= item and item <= 1000000, "answers 每个值应在 0 至 1000000 之间。")
    return s.numRabbits(answers)

class Solution:  # @4 封装解法，每次处理一组独立输入。
    def rankScores(self, scores: list[int]) -> list[str]:  # @5
        n = len(scores)  # @6
        out = []  # @7
        scores.sort()  # @8
        rank = 0  # @9
        for step in range(0, n):  # @10
            i = n - 1 - step  # @11
            if step == 0 or scores[i] != scores[i + 1]:  # @12
                rank += 1  # @13
            value = abs(scores[i])  # @15
            sign = "-" if scores[i] < 0 else ""  # @16
            frac = str(100 + value % 100)[1:]  # @17
            row = sign + str(value // 100) + "." + frac + " " + str(rank)  # @18
            out.append(row)  # @19
        return out  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(0<=len(a)<=40,"数组长度无效。")
    return s.rankScores(a)

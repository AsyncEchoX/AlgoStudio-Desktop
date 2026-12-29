class Solution:  # @4 封装解法，每次处理一组独立输入。
    def rankScores(self, scores: list[int]) -> list[str]:  # @5
        n = len(scores)  # @6
        out = []  # @7
        ranks = [0] * (n)  # @8
        for i in range(0, n):  # @9
            higher = set()  # @10
            for x in scores:  # @11
                if x > scores[i]:  # @12
                    higher.add(x)  # @13
            ranks[i] = len(higher) + 1  # @16
        order = [0] * n  # @18
        for i in range(0, n):  # @19
            order[i] = i  # @20
        order.sort(key=lambda i: ranks[i])  # @22
        for i in order:  # @23
            rank = ranks[i]  # @24
            value = abs(scores[i])  # @25
            sign = "-" if scores[i] < 0 else ""  # @26
            frac = str(100 + value % 100)[1:]  # @27
            row = sign + str(value // 100) + "." + frac + " " + str(rank)  # @28
            out.append(row)  # @29
        return out  # @31
# %%
def solve(data, s):
    a=data.ints()
    data.check(0<=len(a)<=40,"数组长度无效。")
    return s.rankScores(a)

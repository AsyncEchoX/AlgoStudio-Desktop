class Solution:  # @4 封装本题解法。
    def largestValsFromLabels(self, values: list[int], labels: list[int], numWanted: int, useLimit: int) -> int:  # @5
        n = len(values)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: -values[i])  # @11
        used = {}  # @12
        total = 0  # @13
        chosen = 0  # @14
        for i in order:  # @15
            if chosen == numWanted:  # @16
                break  # @17
            label = labels[i]  # @19
            count = used.get(label, 0)  # @20
            if count < useLimit:  # @21
                total += values[i]  # @22
                used[label] = count + 1  # @23
                chosen += 1  # @24
        return total  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,10)
    for z in a:
        data.range(z,0,20000)
    b = data.ints()
    data.range(len(b),1,10)
    for z in b:
        data.range(z,0,20000)
    c = data.range(data.num(),1,10)
    d = data.range(data.num(),1,10)
    data.check(len(a)==len(b) and c<=len(a) and d<=len(a),"请检查标签数和名额。")
    return s.largestValsFromLabels(a, b, c, d)

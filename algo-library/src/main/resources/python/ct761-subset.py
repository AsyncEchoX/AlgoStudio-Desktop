class Solution:  # @4 封装本题解法。
    def largestValsFromLabels(self, values: list[int], labels: list[int], numWanted: int, useLimit: int) -> int:  # @5
        n = len(values)  # @6
        best = 0  # @7
        for mask in range(0, (1 << n)):  # @8
            if mask.bit_count() <= numWanted:  # @9
                used = {}  # @10
                sum = 0  # @11
                valid = True  # @12
                for i in range(0, n):  # @13
                    if (mask & (1 << i)) != 0:  # @14
                        label = labels[i]  # @15
                        count = used.get(label, 0) + 1  # @16
                        if count > useLimit:  # @17
                            valid = False  # @18
                            break  # @19
                        used[label] = count  # @21
                        sum += values[i]  # @22
                if valid:  # @25
                    best = max(best, sum)  # @26
        return best  # @30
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

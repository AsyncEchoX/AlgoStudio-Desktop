class Solution:  # @4 封装本题解法。
    def probabilityOfHeads(self, prob: list[float], target: int) -> float:  # @5
        n = len(prob)  # @6
        size = 1 << n  # @7
        total = 0.0  # @8
        for mask in range(0, size):  # @9
            count = mask.bit_count()  # @10
            if count == target:  # @11
                weight = 1.0  # @12
                for i in range(0, n):  # @13
                    if (mask & (1 << i)) != 0:  # @14
                        weight *= prob[i]  # @15
                    else:  # @16
                        weight *= 1.0 - prob[i]  # @17
                total += weight  # @20
        return total  # @23
# %%
def solve(data, s):
    tokens = data.words()
    data.range(len(tokens),1,12)
    a = []
    for w in tokens:
        data.check(re.fullmatch("0(?:[.][0-9]{1,6})?|1(?:[.]0{1,6})?",w),"概率在零到一之间，小数最多六位。")
        a.append(float(w))
    return s.probabilityOfHeads(a,data.range(data.num(),0,len(a)))

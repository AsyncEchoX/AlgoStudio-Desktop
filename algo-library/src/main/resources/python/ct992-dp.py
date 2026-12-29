class Solution:  # @4 封装本题解法。
    def probabilityOfHeads(self, prob: list[float], target: int) -> float:  # @5
        n = len(prob)  # @6
        dp = [0.0] * (target + 1)  # @7
        dp[0] = 1.0  # @8
        for i in range(0, n):  # @9
            p = prob[i]  # @10
            for j in range(min(target, i + 1), 1 - 1, -1):  # @11
                tails = dp[j] * (1.0 - p)  # @12
                heads = dp[j - 1] * p  # @13
                dp[j] = tails + heads  # @14
            dp[0] *= 1.0 - p  # @16
        return dp[target]  # @18
# %%
def solve(data, s):
    tokens = data.words()
    data.range(len(tokens),1,12)
    a = []
    for w in tokens:
        data.check(re.fullmatch("0(?:[.][0-9]{1,6})?|1(?:[.]0{1,6})?",w),"概率在零到一之间，小数最多六位。")
        a.append(float(w))
    return s.probabilityOfHeads(a,data.range(data.num(),0,len(a)))

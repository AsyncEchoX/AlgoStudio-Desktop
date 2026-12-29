class Solution:  # @4 封装本题解法。
    def stoneGameV(self, stoneValue: list[int]) -> int:  # @5
        n = len(stoneValue)  # @6
        sum = [0] * (n + 1)  # @7
        for i in range(0, n):  # @8
            sum[i + 1] = sum[i] + stoneValue[i]  # @9
        left = [[0] * (n) for _ in range(n)]  # @11
        right = [[0] * (n) for _ in range(n)]  # @12
        ans = 0  # @13
        for l in range(n - 1, 0 - 1, -1):  # @14
            left[l][l] = stoneValue[l]  # @15
            right[l][l] = stoneValue[l]  # @16
            p = l - 1  # @17
            for r in range(l + 1, n):  # @18
                value = sum[r + 1] - sum[l]  # @19
                while p + 1 < r and 2 * (sum[p + 2] - sum[l]) <= value:  # @20
                    p += 1  # @21
                score = 0  # @23
                if p >= l:  # @24
                    score = left[l][p]  # @25
                q = p + 2  # @27
                if 2 * (sum[p + 1] - sum[l]) == value:  # @28
                    q = p + 1  # @29
                if q <= r:  # @31
                    score = max(score, right[q][r])  # @32
                gain = value + score  # @34
                left[l][r] = max(left[l][r - 1], gain)  # @35
                right[l][r] = max(right[l + 1][r], gain)  # @36
                ans = score  # @37
        return ans  # @40
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,1,1000000)
    return s.stoneGameV(a)

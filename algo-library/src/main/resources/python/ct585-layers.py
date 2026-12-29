class Solution:  # @4 封装本题解法。
    def pileBox(self, box: list[list[int]]) -> int:  # @5
        n = len(box)  # @6
        dp = [0] * n  # @7
        best = 0  # @8
        for round in range(1, n + 1):  # @9
            next = [0] * n  # @10
            changed = False  # @11
            for i in range(n):  # @12
                next[i] = box[i][2]  # @13
                for top in range(n):  # @14
                    if all(box[top][k] < box[i][k] for k in range(3)):  # @15
                        next[i] = max(next[i], dp[top] + box[i][2])  # @16
                changed = changed or next[i] > dp[i]  # @19
                best = max(best, next[i])  # @20
            dp = next  # @22
            if not changed:  # @23
                break  # @24
        return best  # @27
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,14)
    data.range(len(a[0]),3,3)
    for row in a:
        for v in row:
            data.range(v,1,100)
    return s.pileBox(a)

class Solution:  # @4 封装本题解法。
    def canCross(self, stones: list[int]) -> bool:  # @5
        n = len(stones)  # @6
        dp = [[0] * (n + 2) for _ in range(n)]  # @7
        dp[0][0] = 1  # @8
        index = {}  # @9
        for i in range(0, n):  # @10
            index[stones[i]] = i  # @11
        queue = [0] * (n * n)  # @13
        head = 0  # @14
        tail = 1  # @15
        while head < tail:  # @16
            code = queue[head]  # @17
            head += 1  # @18
            i = code // n  # @19
            last = code % n  # @20
            if i == n - 1:  # @21
                return True  # @22
            for d in range(max(1, last - 1), last + 1 + 1):  # @24
                pos = stones[i] + d  # @25
                if pos in index:  # @26
                    j = index[pos]  # @27
                    if dp[j][d] == 0:  # @28
                        dp[j][d] = 1  # @29
                        queue[tail] = j * n + d  # @30
                        tail += 1  # @31
        return False  # @36
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,32)
    data.check(a[0]==0 and all(x<y for x,y in zip(a,a[1:])),"从零开始且严格递增。")
    return s.canCross(a)

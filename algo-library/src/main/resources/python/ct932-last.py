class Solution:  # @4 封装本题解法。
    def minHeightShelves(self, books: list[list[int]], shelfWidth: int) -> int:  # @5
        n = len(books)  # @6
        inf = 1000000000  # @7
        dp = [0] * (n + 1)  # @8
        for i in range(1, n + 1):  # @9
            dp[i] = inf  # @10
            width = 0  # @11
            height = 0  # @12
            for j in range(i - 1, 0 - 1, -1):  # @13
                width += books[j][0]  # @14
                if width > shelfWidth:  # @15
                    break  # @16
                height = max(height, books[j][1])  # @18
                dp[i] = min(dp[i], dp[j] + height)  # @19
        return dp[n]  # @22
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,12)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    k = data.range(data.num(), 1, 1000)
    data.check(all(row[0]<=k for row in a),"单本书过厚。")
    return s.minHeightShelves(a, k)

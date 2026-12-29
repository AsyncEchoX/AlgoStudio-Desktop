class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def candy(self, ratings: list[int]) -> int:  # @5
        n = len(ratings)  # @6
        amounts = [0] * n  # @7
        amounts[:] = [1] * len(amounts)  # @8
        for i in range(1, n):  # @9
            if ratings[i] > ratings[i - 1]:  # @10
                amounts[i] = amounts[i - 1] + 1  # @11
        total = 0  # @14
        for i in range(n - 1, -1, -1):  # @15
            if i + 1 < n and ratings[i] > ratings[i + 1]:  # @16
                amounts[i] = max(amounts[i], amounts[i + 1] + 1)  # @17
            total += amounts[i]  # @19
        return total  # @21
# %%
def solve(data, s):
    ratings = data.ints()
    data.check(0 <= len(ratings) and len(ratings) <= 64, "ratings 长度应在 0 到 64 之间。")
    for item in ratings:
        data.check(0 <= item and item <= 10000, "ratings 每个值应在 0 至 10000 之间。")
    return s.candy(ratings)

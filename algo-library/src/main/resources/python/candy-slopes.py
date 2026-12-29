class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def candy(self, ratings: list[int]) -> int:  # @5
        if len(ratings) == 0:  # @6
            return 0  # @7
        total = 1  # @9
        up = 1  # @10
        peak = 1  # @11
        down = 0  # @12
        for i in range(1, len(ratings)):  # @13
            if ratings[i] >= ratings[i - 1]:  # @14
                up = up + 1 if ratings[i] > ratings[i - 1] else 1  # @15
                peak = up  # @16
                down = 0  # @17
                total += up  # @18
            else:  # @19
                up = 1  # @20
                down += 1  # @21
                total += down  # @22
                if down >= peak:  # @23
                    total += 1  # @24
        return total  # @28
# %%
def solve(data, s):
    ratings = data.ints()
    data.check(0 <= len(ratings) and len(ratings) <= 64, "ratings 长度应在 0 到 64 之间。")
    for item in ratings:
        data.check(0 <= item and item <= 10000, "ratings 每个值应在 0 至 10000 之间。")
    return s.candy(ratings)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxScore(self, cards: list[int], k: int) -> int:  # @5
        total = 0  # @6
        for i in range(k):  # @7
            total += cards[i]  # @8
        best = total  # @10
        n = len(cards)  # @11
        for count in range(1, k + 1):  # @12
            total -= cards[k - count]  # @13
            total += cards[n - count]  # @14
            best = max(best, total)  # @15
        return best  # @17
# %%
def solve(data, s):
    cards = data.ints()
    k = data.num()
    data.check(1 <= len(cards) and len(cards) <= 60, "cards 长度应在 1 到 60 之间。")
    for item in cards:
        data.check(1 <= item and item <= 1000000, "cards 每个值应在 1 至 1000000 之间。")
    data.check(0 <= k and k <= len(cards), "取牌数量应在零至总张数之间。")
    return s.maxScore(cards, k)

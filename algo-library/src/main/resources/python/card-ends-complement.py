class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxScore(self, cards: list[int], k: int) -> int:  # @5
        width = len(cards) - k  # @6
        total = 0  # @7
        window = 0  # @8
        minimum = 0  # @9
        for i in range(len(cards)):  # @10
            total += cards[i]  # @11
            window += cards[i]  # @12
            if i >= width:  # @13
                window -= cards[i - width]  # @14
            if i + 1 == width:  # @16
                minimum = window  # @17
            if i + 1 > width:  # @19
                minimum = min(minimum, window)  # @20
        return total - minimum  # @23
# %%
def solve(data, s):
    cards = data.ints()
    k = data.num()
    data.check(1 <= len(cards) and len(cards) <= 60, "cards 长度应在 1 到 60 之间。")
    for item in cards:
        data.check(1 <= item and item <= 1000000, "cards 每个值应在 1 至 1000000 之间。")
    data.check(0 <= k and k <= len(cards), "取牌数量应在零至总张数之间。")
    return s.maxScore(cards, k)

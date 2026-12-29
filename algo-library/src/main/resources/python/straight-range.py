class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isStraight(self, cards: list[int]) -> bool:  # @5
        seen = set()  # @6
        low = 14  # @7
        high = 0  # @8
        for x in cards:  # @9
            if x == 0:  # @10
                continue  # @11
            if x in seen:  # @13
                return False  # @14
            seen.add(x)  # @16
            low = min(low, x)  # @17
            high = max(high, x)  # @18
        return high - low < 5  # @20
# %%
def solve(data, s):
    cards = data.ints()
    data.check(5 <= len(cards) and len(cards) <= 5, "cards 长度应在 5 到 5 之间。")
    for item in cards:
        data.check(0 <= item and item <= 13, "cards 每个值应在 0 至 13 之间。")
    jokers = 0
    for x in cards:
        if x == 0:
            jokers += 1
    data.check(jokers <= 2, "一副牌最多有两张王。")
    return s.isStraight(cards)

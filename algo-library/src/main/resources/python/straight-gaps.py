class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isStraight(self, cards: list[int]) -> bool:  # @5
        cards.sort()  # @6
        jokers = 0  # @7
        while jokers < len(cards) and cards[jokers] == 0:  # @8
            jokers += 1  # @9
        start = jokers + 1  # @11
        for i in range(start, len(cards)):  # @12
            gap = cards[i] - cards[i - 1] - 1  # @13
            if gap < 0:  # @14
                return False  # @15
            jokers -= gap  # @17
            if jokers < 0:  # @18
                return False  # @19
        return True  # @22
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

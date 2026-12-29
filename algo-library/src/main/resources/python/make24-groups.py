class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def judgePoint24(self, cards: list[int]) -> bool:  # @5
        pairs = []  # @6
        for mask in range(16):  # @7
            pairs.append([])  # @8
        for i in range(4):  # @10
            for j in range(i + 1, 4):  # @11
                mask = (1 << i) | (1 << j)  # @12
                pairs[mask] = self.combine(cards[i], cards[j])  # @13
        for mask in range(1, 15):  # @16
            if len(pairs[mask]) == 0:  # @17
                continue  # @18
            rest = 15 ^ mask  # @20
            for x in pairs[mask]:  # @21
                if mask < rest:  # @22
                    for y in pairs[rest]:  # @23
                        ok = self.hit(x, y)  # @24
                        if ok:  # @25
                            return True  # @26
                for i in range(4):  # @30
                    if (rest & (1 << i)) == 0:  # @31
                        continue  # @32
                    last = ((rest ^ (1 << i)) - 1).bit_count()  # @34
                    triple = self.combine(x, cards[i])  # @35
                    for value in triple:  # @36
                        ok = self.hit(value, cards[last])  # @37
                        if ok:  # @38
                            return True  # @39
        return False  # @45

    def combine(self, a: float, b: float) -> list[float]:  # @48
        choices = []  # @49
        choices.append(a + b)  # @50
        choices.append(a * b)  # @51
        choices.append(a - b)  # @52
        choices.append(b - a)  # @53
        if abs(b) > 1e-09:  # @54
            choices.append(a / b)  # @55
        if abs(a) > 1e-09:  # @57
            choices.append(b / a)  # @58
        return choices  # @60

    def hit(self, a: float, b: float) -> bool:  # @63
        eps = 1e-07  # @64
        if abs(a + b - 24) < eps or abs(a * b - 24) < eps or abs(abs(a - b) - 24) < eps:  # @65
            return True  # @66
        return abs(b) > 1e-09 and abs(a / b - 24) < eps or abs(a) > 1e-09 and abs(b / a - 24) < eps  # @68
# %%
def solve(data, s):
    cards = data.ints()
    data.check(4 <= len(cards) and len(cards) <= 4, "cards 长度应在 4 到 4 之间。")
    for item in cards:
        data.check(1 <= item and item <= 9, "cards 每个值应在 1 至 9 之间。")
    return s.judgePoint24(cards)

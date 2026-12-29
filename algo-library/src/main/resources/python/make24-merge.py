class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def judgePoint24(self, cards: list[int]) -> bool:  # @5
        nums = [0.0] * 4  # @6
        for i in range(4):  # @7
            nums[i] = cards[i] * 1.0  # @8
        possible = self.search(nums)  # @10
        return possible  # @11

    def search(self, nums: list[float]) -> bool:  # @14
        n = len(nums)  # @15
        if n == 2:  # @16
            match = self.hit(nums[0], nums[1])  # @17
            return match  # @18
        for i in range(n):  # @20
            for j in range(i + 1, n):  # @21
                reduced = [0.0] * (n - 1)  # @22
                pos = 0  # @23
                for k in range(n):  # @24
                    if k != i and k != j:  # @25
                        reduced[pos] = nums[k]  # @26
                        pos += 1  # @27
                choices = self.combine(nums[i], nums[j])  # @30
                for value in choices:  # @31
                    reduced[pos] = value  # @32
                    ok = self.search(reduced)  # @33
                    if ok:  # @34
                        return True  # @35
        return False  # @40

    def combine(self, a: float, b: float) -> list[float]:  # @43
        choices = []  # @44
        choices.append(a + b)  # @45
        choices.append(a * b)  # @46
        choices.append(a - b)  # @47
        choices.append(b - a)  # @48
        if abs(b) > 1e-09:  # @49
            choices.append(a / b)  # @50
        if abs(a) > 1e-09:  # @52
            choices.append(b / a)  # @53
        return choices  # @55

    def hit(self, a: float, b: float) -> bool:  # @58
        eps = 1e-07  # @59
        if abs(a + b - 24) < eps or abs(a * b - 24) < eps or abs(abs(a - b) - 24) < eps:  # @60
            return True  # @61
        return abs(b) > 1e-09 and abs(a / b - 24) < eps or abs(a) > 1e-09 and abs(b / a - 24) < eps  # @63
# %%
def solve(data, s):
    cards = data.ints()
    data.check(4 <= len(cards) and len(cards) <= 4, "cards 长度应在 4 到 4 之间。")
    for item in cards:
        data.check(1 <= item and item <= 9, "cards 每个值应在 1 至 9 之间。")
    return s.judgePoint24(cards)

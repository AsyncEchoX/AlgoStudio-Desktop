class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def makesquare(self, sticks: list[int]) -> bool:  # @5
        if len(sticks) < 4:  # @6
            return False  # @7
        total = 0  # @9
        for length in sticks:  # @10
            total += length  # @11
        if total % 4 != 0:  # @13
            return False  # @14
        side = total // 4  # @16
        sticks.sort()  # @17
        if sticks[len(sticks) - 1] > side:  # @18
            return False  # @19
        sides = [0] * 4  # @21
        ok = self.place(sticks, len(sticks) - 1, side, sides)  # @22
        return ok  # @23

    def place(self, sticks: list[int], pos: int, side: int, sides: list[int]) -> bool:  # @26
        if pos < 0:  # @27
            return True  # @28
        tried = set()  # @30
        for i in range(4):  # @31
            skipSide = sides[i] in tried or sides[i] + sticks[pos] > side  # @32
            if skipSide:  # @33
                continue  # @34
            tried.add(sides[i])  # @36
            sides[i] += sticks[pos]  # @37
            done = self.place(sticks, pos - 1, side, sides)  # @38
            if done:  # @39
                return True  # @40
            sides[i] -= sticks[pos]  # @42
        return False  # @44
# %%
def solve(data, s):
    sticks = data.ints()
    data.check(0 <= len(sticks) and len(sticks) <= 15, "sticks 长度应在 0 到 15 之间。")
    for item in sticks:
        data.check(1 <= item and item <= 1000000, "sticks 每个值应在 1 至 1000000 之间。")
    return s.makesquare(sticks)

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
        failed = set()  # @21
        ok = self.attach(sticks, side, 0, 0, failed)  # @22
        return ok  # @23

    def attach(self, sticks: list[int], side: int, mask: int, used: int, failed: set[int]) -> bool:  # @26
        if mask == (1 << len(sticks)) - 1:  # @27
            return True  # @28
        if mask in failed:  # @30
            return False  # @31
        previous = -1  # @33
        for i in range(len(sticks) - 1, -1, -1):  # @34
            bit = 1 << i  # @35
            skipStick = (mask & bit) != 0 or sticks[i] == previous or used + sticks[i] > side  # @36
            if skipStick:  # @37
                continue  # @38
            previous = sticks[i]  # @40
            nextLen = (used + sticks[i]) % side  # @41
            done = self.attach(sticks, side, mask | bit, nextLen, failed)  # @42
            if done:  # @43
                return True  # @44
            if used == 0:  # @46
                break  # @47
        failed.add(mask)  # @50
        return False  # @51
# %%
def solve(data, s):
    sticks = data.ints()
    data.check(0 <= len(sticks) and len(sticks) <= 15, "sticks 长度应在 0 到 15 之间。")
    for item in sticks:
        data.check(1 <= item and item <= 1000000, "sticks 每个值应在 1 至 1000000 之间。")
    return s.makesquare(sticks)

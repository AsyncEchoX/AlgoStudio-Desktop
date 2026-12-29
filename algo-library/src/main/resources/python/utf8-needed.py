class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validUtf8(self, bytesIn: list[int]) -> bool:  # @5
        needed = 0  # @6
        for value in bytesIn:  # @7
            if needed > 0:  # @8
                if (value >> 6) != 2:  # @9
                    return False  # @10
                needed -= 1  # @12
                continue  # @13
            if (value >> 7) == 0:  # @15
                continue  # @16
            if (value >> 5) == 6:  # @18
                needed = 1  # @19
                continue  # @20
            if (value >> 4) == 14:  # @22
                needed = 2  # @23
                continue  # @24
            if (value >> 3) == 30:  # @26
                needed = 3  # @27
                continue  # @28
            return False  # @30
        return needed == 0  # @32
# %%
def solve(data, s):
    bytesIn = data.ints()
    data.check(0 <= len(bytesIn) and len(bytesIn) <= 64, "bytesIn 长度应在 0 到 64 之间。")
    for item in bytesIn:
        data.check(0 <= item and item <= 255, "bytesIn 每个值应在 0 至 255 之间。")
    return s.validUtf8(bytesIn)

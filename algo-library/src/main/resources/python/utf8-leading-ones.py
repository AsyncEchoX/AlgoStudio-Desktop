class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validUtf8(self, bytesIn: list[int]) -> bool:  # @5
        i = 0  # @6
        while i < len(bytesIn):  # @7
            mask = 128  # @8
            ones = 0  # @9
            while mask > 0 and (bytesIn[i] & mask) != 0:  # @10
                ones += 1  # @11
                mask = mask >> 1  # @12
            if ones == 0:  # @14
                i += 1  # @15
                continue  # @16
            if ones == 1 or ones > 4 or i + ones > len(bytesIn):  # @18
                return False  # @19
            for j in range(i + 1, i + ones):  # @21
                if (bytesIn[j] & 192) != 128:  # @22
                    return False  # @23
            i += ones  # @26
        return True  # @28
# %%
def solve(data, s):
    bytesIn = data.ints()
    data.check(0 <= len(bytesIn) and len(bytesIn) <= 64, "bytesIn 长度应在 0 到 64 之间。")
    for item in bytesIn:
        data.check(0 <= item and item <= 255, "bytesIn 每个值应在 0 至 255 之间。")
    return s.validUtf8(bytesIn)

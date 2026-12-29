class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMaximumXOR(self, nums: list[int]) -> int:  # @5
        zero = {}  # @6
        one = {}  # @7
        count = 1  # @8
        best = 0  # @9
        highest = 0  # @10
        for value in nums:  # @11
            while highest < 30 and (value >> highest + 1) != 0:  # @12
                highest += 1  # @13
        for value in nums:  # @16
            node = 0  # @17
            result = 0  # @18
            if count > 1:  # @19
                for bit in range(highest, -1, -1):  # @20
                    digit = (value >> bit) & 1  # @21
                    opposite = one.get(node, -1) if digit == 0 else zero.get(node, -1)  # @22
                    if opposite >= 0:  # @23
                        node = opposite  # @24
                        result = result | (1 << bit)  # @25
                    else:  # @26
                        node = zero[node] if digit == 0 else one[node]  # @27
                best = max(best, result)  # @30
            node = 0  # @32
            for bit in range(highest, -1, -1):  # @33
                digit = (value >> bit) & 1  # @34
                if digit == 0:  # @35
                    if node not in zero:  # @36
                        zero[node] = count  # @37
                        count += 1  # @38
                    node = zero[node]  # @40
                else:  # @41
                    if node not in one:  # @42
                        one[node] = count  # @43
                        count += 1  # @44
                    node = one[node]  # @46
        return best  # @50
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 16, "nums 长度应在 1 到 16 之间。")
    for item in nums:
        data.check(0 <= item and item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。")
    return s.findMaximumXOR(nums)

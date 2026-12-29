class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lastStoneWeightII(self, stones: list[int]) -> int:  # @5
        total = 0  # @6
        for weight in stones:  # @7
            total += weight  # @8
        target = total // 2  # @10
        blocks = target // 30 + 1  # @11
        bits = [0] * blocks  # @12
        bits[0] = 1  # @13
        mask = 1073741823  # @14
        for weight in stones:  # @15
            whole = weight // 30  # @16
            shift = weight % 30  # @17
            for pos in range(blocks - 1, whole - 1, -1):  # @18
                src = pos - whole  # @19
                moved = (bits[src] << shift) & mask  # @20
                if shift > 0 and src > 0:  # @21
                    moved = moved | (bits[src - 1] >> 30 - shift)  # @22
                bits[pos] = bits[pos] | moved  # @24
        best = target  # @27
        while ((bits[best // 30] >> best % 30) & 1) == 0:  # @28
            best -= 1  # @29
        return total - 2 * best  # @31
# %%
def solve(data, s):
    stones = data.ints()
    data.check(1 <= len(stones) and len(stones) <= 20, "stones 长度应在 1 到 20 之间。")
    for item in stones:
        data.check(1 <= item and item <= 100, "stones 每个值应在 1 至 100 之间。")
    sumIn = 0
    for xIn in stones:
        sumIn += xIn
    data.check(sumIn <= 400, "演示的总重量不能超过 400。")
    return s.lastStoneWeightII(stones)

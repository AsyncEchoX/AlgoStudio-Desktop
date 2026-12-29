class Solution:  # @4 封装本题解法。
    def minSwaps(self, data: list[int]) -> int:  # @5
        k = 0  # @6
        for i in range(len(data)):  # @7
            k += data[i]  # @8
        if k == 0:  # @10
            return 0  # @11
        best = k  # @13
        zeros = 0  # @14
        for right in range(len(data)):  # @15
            zeros += 1 - data[right]  # @16
            if right >= k:  # @17
                zeros -= 1 - data[right - k]  # @18
            if right + 1 >= k:  # @20
                best = min(best, zeros)  # @21
        return best  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.check(1 <= len(a) <= 80, "请输入 1 至 80 项。")
    for x in a:
        data.range(x, 0, 1)
    return s.minSwaps(a)

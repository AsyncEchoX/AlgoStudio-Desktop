class Solution:  # @4 封装本题解法。
    def minSwaps(self, data: list[int]) -> int:  # @5
        pos = []  # @6
        for i in range(len(data)):  # @7
            if data[i] == 1:  # @8
                pos.append(i)  # @9
        k = len(pos)  # @12
        left, kept = 0, 0  # @13
        for right in range(k):  # @14
            while pos[right] - pos[left] >= k:  # @15
                left += 1  # @16
            kept = max(kept, right - left + 1)  # @18
        return k - kept  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.check(1 <= len(a) <= 80, "请输入 1 至 80 项。")
    for x in a:
        data.range(x, 0, 1)
    return s.minSwaps(a)

class Solution:  # @4 封装本题解法。
    def minimumMountainRemovals(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        up = [0] * (n)  # @7
        down = [0] * (n)  # @8
        for i in range(0, n):  # @9
            up[i] = 1  # @10
            for j in range(0, i):  # @11
                if nums[j] < nums[i]:  # @12
                    up[i] = max(up[i], up[j] + 1)  # @13
            length = up[i]  # @16
        for i in range(n - 1, 0 - 1, -1):  # @18
            down[i] = 1  # @19
            for j in range(i + 1, n):  # @20
                if nums[j] < nums[i]:  # @21
                    down[i] = max(down[i], down[j] + 1)  # @22
            length = down[i]  # @25
        keep = 0  # @27
        for i in range(1, n - 1):  # @28
            if up[i] > 1 and down[i] > 1:  # @29
                length = up[i] + down[i] - 1  # @30
                keep = max(keep, length)  # @31
        return n - keep  # @34
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),3,48)
    for z in a:
        data.range(z,1,1000000000)
    data.check(any(min(a[:i])<a[i] and min(a[i+1:])<a[i] for i in range(1,len(a)-1)),"必须能选出山形子序列。")
    return s.minimumMountainRemovals(a)

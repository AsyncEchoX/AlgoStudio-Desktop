class Solution:  # @4 封装本题解法。
    def minimumMountainRemovals(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        up = [0] * (n)  # @7
        down = [0] * (n)  # @8
        for side in range(0, 2):  # @9
            tails = [0] * (n)  # @10
            size = 0  # @11
            for p in range(0, n):  # @12
                i = p if side == 0 else n - 1 - p  # @13
                lo = 0  # @14
                hi = size  # @15
                while lo < hi:  # @16
                    mid = (lo + hi) // 2  # @17
                    if tails[mid] < nums[i]:  # @18
                        lo = mid + 1  # @19
                    else:  # @20
                        hi = mid  # @21
                tails[lo] = nums[i]  # @24
                size = max(size, lo + 1)  # @25
                if side == 0:  # @26
                    up[i] = lo + 1  # @27
                else:  # @28
                    down[i] = lo + 1  # @29
        keep = 0  # @33
        for i in range(1, n - 1):  # @34
            if up[i] > 1 and down[i] > 1:  # @35
                length = up[i] + down[i] - 1  # @36
                keep = max(keep, length)  # @37
        return n - keep  # @40
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),3,48)
    for z in a:
        data.range(z,1,1000000000)
    data.check(any(min(a[:i])<a[i] and min(a[i+1:])<a[i] for i in range(1,len(a)-1)),"必须能选出山形子序列。")
    return s.minimumMountainRemovals(a)

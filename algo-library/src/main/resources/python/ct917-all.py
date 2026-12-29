class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumAbsDifference(self, nums: list[int]) -> list[list[int]]:  # @5
        n = len(nums)  # @6
        best = 4294967296  # @7
        out = []  # @8
        for i in range(0, n):  # @9
            for j in range(i + 1, n):  # @10
                lo = min(nums[i], nums[j])  # @11
                hi = max(nums[i], nums[j])  # @12
                gap = hi - lo  # @13
                if gap < best:  # @14
                    best = gap  # @15
                    out.clear()  # @16
                if gap == best:  # @18
                    out.append([lo, hi])  # @19
        out.sort()  # @23
        return out  # @24
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=36,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    data.check(len(set(a))==len(a),"输入必须互异。")
    return s.minimumAbsDifference(a)

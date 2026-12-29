class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:  # @5
        n = len(intervals)  # @6
        starts = [0] * n  # @7
        for i in range(0, n):  # @8
            starts[i] = i  # @9
        starts.sort(key=lambda i: intervals[i][0])  # @11
        out = [0] * (n)  # @12
        for i in range(0, n):  # @13
            end = intervals[i][1]  # @14
            lo = 0  # @15
            hi = n  # @16
            while lo < hi:  # @17
                mid = (lo + hi) // 2  # @18
                if intervals[starts[mid]][0] < end:  # @19
                    lo = mid + 1  # @20
                else:  # @22
                    hi = mid  # @23
            out[i] = starts[lo] if lo < n else -1  # @26
        return out  # @28
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a) >= 1 and len(a) <= 32 and len(a[0]) == 2,"需要一到三十二个区间。")
    data.check(all(l<=r for l,r in a) and len({l for l,r in a})==len(a),"起点重复或区间倒置。")
    return s.findRightInterval(a)

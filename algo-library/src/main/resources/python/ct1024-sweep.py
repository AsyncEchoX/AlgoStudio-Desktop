class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:  # @5
        n = len(intervals)  # @6
        starts = [0] * n  # @7
        for i in range(0, n):  # @8
            starts[i] = i  # @9
        starts.sort(key=lambda i: intervals[i][0])  # @11
        out = [0] * (n)  # @12
        ends = [0] * n  # @13
        for i in range(0, n):  # @14
            ends[i] = i  # @15
        ends.sort(key=lambda i: intervals[i][1])  # @17
        p = 0  # @18
        for i in ends:  # @19
            end = intervals[i][1]  # @20
            while p < n and intervals[starts[p]][0] < end:  # @21
                p += 1  # @22
            out[i] = starts[p] if p < n else -1  # @24
        return out  # @26
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a) >= 1 and len(a) <= 32 and len(a[0]) == 2,"需要一到三十二个区间。")
    data.check(all(l<=r for l,r in a) and len({l for l,r in a})==len(a),"起点重复或区间倒置。")
    return s.findRightInterval(a)

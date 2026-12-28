class Solution:  # @4 把解法和辅助方法放在同一类中。
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:  # @5
        intervals.sort(key=lambda a: a[0])  # @6 按区间左端点升序排列，相同起点保留原来的相对次序。
        ans = []  # @7
        for i in range(len(intervals)):  # @8
            cur = intervals[i]  # @9
            if not ans or cur[0] > ans[-1][1]:  # @10
                ans.append(cur[:])  # @11
            else:  # @12
                last = ans[-1]  # @13
                last[1] = max(last[1], cur[1])  # @14
        return list(ans)  # @17
# %%
def solve(data, s):
    a = data.grid()
    for x in a:
        data.check(len(x) == 2 and x[0] <= x[1], '每个区间必须给出起点和不小于起点的终点')
    return s.merge(a)

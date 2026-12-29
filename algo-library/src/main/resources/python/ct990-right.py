class Solution:  # @4 封装本题解法。
    def intersectionSizeTwo(self, intervals: list[list[int]]) -> int:  # @5
        n = len(intervals)  # @6
        a = intervals.copy()  # @7
        a.sort(key=lambda x: (x[1], -x[0]))  # @8
        low = -2  # @9
        high = -1  # @10
        total = 0  # @11
        for i in range(0, n):  # @12
            left = a[i][0]  # @13
            right = a[i][1]  # @14
            if left > high:  # @15
                low = right - 1  # @16
                high = right  # @17
                total += 2  # @18
            else:  # @19
                if left > low:  # @20
                    low = high  # @21
                    high = right  # @22
                    total += 1  # @23
        return total  # @27
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,24)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,0,80)
    for row in a: data.check(row[0]<row[1],"左端点应小于右端点。")
    return s.intersectionSizeTwo(a)

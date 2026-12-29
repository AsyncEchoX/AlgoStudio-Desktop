class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def insert(self, intervals: list[list[int]], extra: list[int]) -> list[list[int]]:  # @5
        result = []  # @6
        n = len(intervals)  # @7
        left = extra[0]  # @8
        right = extra[1]  # @9
        i = 0  # @10
        while i < n and intervals[i][1] < left:  # @11
            result.append(intervals[i])  # @12
            i += 1  # @13
        while i < n and intervals[i][0] <= right:  # @15
            left = min(left, intervals[i][0])  # @16
            right = max(right, intervals[i][1])  # @17
            i += 1  # @18
        result.append([left, right])  # @20
        while i < n:  # @21
            result.append(intervals[i])  # @22
            i += 1  # @23
        return result  # @25
# %%
def solve(data, s):
    intervals = data.grid()
    extra = data.ints()
    data.check(len(intervals) <= 40 and len(extra) == 2 and extra[0] <= extra[1], "最多 40 段。新区间需要两个有序端点。")
    for z in range(len(intervals)):
        data.check(len(intervals[z]) == 2 and intervals[z][0] <= intervals[z][1], "每一行应是一个合法闭区间。")
        data.check(z == 0 or intervals[z - 1][1] < intervals[z][0], "原区间必须有序且互不相交。")
    return s.insert(intervals, extra)

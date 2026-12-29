class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def insert(self, intervals: list[list[int]], extra: list[int]) -> list[list[int]]:  # @5
        left = 0  # @6
        high = len(intervals)  # @7
        while left < high:  # @8
            mid = (left + high) // 2  # @9
            if intervals[mid][1] < extra[0]:  # @10
                left = mid + 1  # @11
            else:  # @12
                high = mid  # @13
        right = left  # @16
        high = len(intervals)  # @17
        while right < high:  # @18
            mid = (right + high) // 2  # @19
            if intervals[mid][0] <= extra[1]:  # @20
                right = mid + 1  # @21
            else:  # @22
                high = mid  # @23
        result = []  # @26
        for i in range(left):  # @27
            result.append(intervals[i])  # @28
        start = extra[0]  # @30
        end = extra[1]  # @31
        if left < right:  # @32
            start = min(start, intervals[left][0])  # @33
            end = max(end, intervals[right - 1][1])  # @34
        result.append([start, end])  # @36
        for i in range(right, len(intervals)):  # @37
            result.append(intervals[i])  # @38
        return result  # @40
# %%
def solve(data, s):
    intervals = data.grid()
    extra = data.ints()
    data.check(len(intervals) <= 40 and len(extra) == 2 and extra[0] <= extra[1], "最多 40 段。新区间需要两个有序端点。")
    for z in range(len(intervals)):
        data.check(len(intervals[z]) == 2 and intervals[z][0] <= intervals[z][1], "每一行应是一个合法闭区间。")
        data.check(z == 0 or intervals[z - 1][1] < intervals[z][0], "原区间必须有序且互不相交。")
    return s.insert(intervals, extra)

class Solution:  # @4 封装本题解法。
    def scheduleCourse(self, courses: list[list[int]]) -> int:  # @5
        n = len(courses)  # @6
        a = courses.copy()  # @7
        a.sort(key=lambda v: v[1])  # @8
        import heapq; chosen = []  # @9 保存负时长，让最小堆优先弹出时长最大的课程。
        elapsed = 0  # @10
        for i in range(0, n):  # @11
            duration = a[i][0]  # @12
            heapq.heappush(chosen, -duration)  # @13
            elapsed += duration  # @14
            if elapsed > a[i][1]:  # @15
                removed = -heapq.heappop(chosen)  # @16
                elapsed -= removed  # @17
        return len(chosen)  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,48)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,10000)
    return s.scheduleCourse(a)

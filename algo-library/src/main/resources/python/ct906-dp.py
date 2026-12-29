class Solution:  # @4 封装本题解法。
    def scheduleCourse(self, courses: list[list[int]]) -> int:  # @5
        n = len(courses)  # @6
        a = courses.copy()  # @7
        a.sort(key=lambda v: v[1])  # @8
        inf = 1000000000  # @9
        finish = [0] * (n + 1)  # @10
        finish = [inf] * (n + 1)  # @11
        finish[0] = 0  # @12
        for i in range(0, n):  # @13
            for k in range(i, 0 - 1, -1):  # @14
                end = finish[k] + a[i][0]  # @15
                if end <= a[i][1]:  # @16
                    finish[k + 1] = min(finish[k + 1], end)  # @17
        best = n  # @21
        while finish[best] == inf:  # @22
            best -= 1  # @23
        return best  # @25
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,48)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,10000)
    return s.scheduleCourse(a)

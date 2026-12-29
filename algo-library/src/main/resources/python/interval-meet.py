class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intervalIntersection(self, a: list[list[int]], b: list[list[int]]) -> list[list[int]]:  # @5
        answer = []  # @6
        i = 0  # @7
        j = 0  # @8
        while i < len(a) and j < len(b):  # @9
            left = max(a[i][0], b[j][0])  # @10
            right = min(a[i][1], b[j][1])  # @11
            if left <= right:  # @12
                answer.append([left, right])  # @13
            if a[i][1] < b[j][1]:  # @15
                i += 1  # @16
            else:  # @17
                j += 1  # @18
        return answer  # @21
# %%
def solve(data, s):
    a = data.grid()
    b = data.grid()
    data.check(len(a) <= 20, "每组最多 20 个区间。")
    for jIn in range(len(a)):
        data.check(len(a[jIn]) == 2 and a[jIn][0] <= a[jIn][1], "需要闭区间的左右端点。")
        if jIn > 0:
            data.check(a[jIn - 1][1] < a[jIn][0], "同组区间应升序且互不相交。")
    data.check(len(b) <= 20, "每组最多 20 个区间。")
    for jIn in range(len(b)):
        data.check(len(b[jIn]) == 2 and b[jIn][0] <= b[jIn][1], "需要闭区间的左右端点。")
        if jIn > 0:
            data.check(b[jIn - 1][1] < b[jIn][0], "同组区间应升序且互不相交。")
    return s.intervalIntersection(a, b)

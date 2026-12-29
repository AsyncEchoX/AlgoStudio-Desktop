class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intervalIntersection(self, a: list[list[int]], b: list[list[int]]) -> list[list[int]]:  # @5
        result = []  # @6
        for first in a:  # @7
            for second in b:  # @8
                if second[1] < first[0]:  # @9
                    continue  # @10
                if second[0] > first[1]:  # @12
                    break  # @13
                left = max(first[0], second[0])  # @15
                right = min(first[1], second[1])  # @16
                result.append([left, right])  # @17
        return result  # @20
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

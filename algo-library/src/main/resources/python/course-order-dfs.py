class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findOrder(self, n: int, pairs: list[list[int]]) -> list[int]:  # @5
        deps = []  # @6
        for i in range(n):  # @7
            deps.append([])  # @8
        for pair in pairs:  # @10
            deps[pair[0]].append(pair[1])  # @11
        color = [0] * n  # @13
        ans = []  # @14
        for start in range(n):  # @15
            ok = self.visit(start, deps, color, ans)  # @16
            if not ok:  # @17
                ans.clear()  # @18
                return ans  # @19
        return ans  # @22

    def visit(self, course: int, deps: list[list[int]], color: list[int], ans: list[int]) -> bool:  # @25
        if color[course] == 1:  # @26
            return False  # @27
        if color[course] == 2:  # @29
            return True  # @30
        color[course] = 1  # @32
        for pre in deps[course]:  # @33
            ok = self.visit(pre, deps, color, ans)  # @34
            if not ok:  # @35
                return False  # @36
        color[course] = 2  # @39
        ans.append(course)  # @40
        return True  # @41
# %%
def solve(data, s):
    n = data.num()
    pairs = data.grid()
    data.check(1 <= n and n <= 16, "n 取值为 1 至 16。")
    data.check(len(pairs) <= 48, "依赖关系不能超过 48 对。")
    for pair in pairs:
        data.check(len(pair) == 2 and (0 <= pair[0] and pair[0] < n) and (0 <= pair[1] and pair[1] < n), "依赖应为合法的课程编号对。")
    return s.findOrder(n, pairs)

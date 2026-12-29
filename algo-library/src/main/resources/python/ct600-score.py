class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findJudge(self, n: int, trust: list[list[int]]) -> int:  # @5
        score = [0] * (n + 1)  # @6
        for e in trust:  # @7
            score[e[0]] -= 1  # @8
            score[e[1]] += 1  # @9
        for i in range(1, n + 1):  # @11
            if score[i] == n - 1:  # @12
                return i  # @13
        return -1  # @16
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 24)
    a = data.grid()
    data.check(len(a) <= 64, "至多 64 条关系。")
    seen = set()
    for e in a:
        data.check(len(e) == 2 and e[0] != e[1], "请输入两位不同居民。")
        data.range(e[0], 1, n)
        data.range(e[1], 1, n)
        data.check(tuple(e) not in seen, "信任关系不得重复。")
        seen.add(tuple(e))
    return s.findJudge(n, a)

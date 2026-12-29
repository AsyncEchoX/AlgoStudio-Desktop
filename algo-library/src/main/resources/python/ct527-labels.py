class Solution:  # @4 封装解法，每次处理一组独立输入。
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:  # @5
        tag = [0] * (n + 1)  # @6
        for i in range(1, n + 1):  # @7
            tag[i] = i  # @8
        for e in dislikes:  # @10
            a = tag[e[0]]  # @11
            b = tag[e[1]]  # @12
            if a == b:  # @13
                return False  # @14
            if a != -b:  # @16
                for i in range(1, n + 1):  # @17
                    if tag[i] == b:  # @18
                        tag[i] = -a  # @19
                    if tag[i] == -b:  # @21
                        tag[i] = a  # @22
        return True  # @27
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    a = data.grid()
    data.check(len(a) <= 40, "至多 40 对。")
    pairs = set()
    for e in a:
        data.check(len(e) == 2 and 1 <= e[0] < e[1] <= n, "需要两个递增的有效编号。")
        data.check(tuple(e) not in pairs, "关系不能重复。")
        pairs.add(tuple(e))
    return s.possibleBipartition(n, a)

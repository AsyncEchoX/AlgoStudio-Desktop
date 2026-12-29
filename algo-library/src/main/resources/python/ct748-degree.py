class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findCelebrity(self, knows: list[list[int]]) -> int:  # @5
        n = len(knows)  # @6
        incoming = [0] * (n)  # @7
        outgoing = [0] * (n)  # @8
        for i in range(0, n):  # @9
            for j in range(0, n):  # @10
                if i != j and knows[i][j] == 1:  # @11
                    incoming[j] += 1  # @12
                    outgoing[i] += 1  # @13
        for i in range(0, n):  # @17
            if incoming[i] == n - 1 and outgoing[i] == 0:  # @18
                return i  # @19
        return -1  # @22
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.findCelebrity(a)

class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findCelebrity(self, knows: list[list[int]]) -> int:  # @5
        n = len(knows)  # @6
        who = 0  # @7
        for i in range(1, n):  # @8
            if knows[who][i] == 1:  # @9
                who = i  # @10
        for i in range(0, n):  # @13
            if i != who and (knows[who][i] == 1 or knows[i][who] == 0):  # @14
                return -1  # @15
        return who  # @18
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.findCelebrity(a)

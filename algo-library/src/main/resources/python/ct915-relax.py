class Solution:  # @4 封装解法，每次处理一组独立输入。
    def wallsAndGates(self, rooms: list[list[int]]) -> list[list[int]]:  # @5
        m = len(rooms)  # @6
        n = len(rooms[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        changed = True  # @9
        while changed:  # @10
            changed = False  # @11
            for r in range(0, m):  # @12
                for c in range(0, n):  # @13
                    if rooms[r][c] >= 0 and rooms[r][c] < 2147483647:  # @14
                        step = rooms[r][c] + 1  # @15
                        for d in range(0, 4):  # @16
                            u = r + delta[d]  # @17
                            v = c + delta[d + 1]  # @18
                            if u >= 0 and u < m and v >= 0 and v < n and rooms[u][v] > step:  # @19
                                rooms[u][v] = step  # @20
                                changed = True  # @21
        return rooms  # @28
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=6,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-1,2147483647)
    data.check(len(a[0]) <= 6,"列数过多。")
    for row in a:data.check(all(x<=0 or x==2147483647 for x in row),"房间标记无效。")
    return s.wallsAndGates(a)

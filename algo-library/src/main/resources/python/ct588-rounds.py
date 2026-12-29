class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:  # @5
        n = len(rooms)  # @6
        seen = [0] * (n)  # @7
        seen[0] = 1  # @8
        count = 1  # @9
        changed = True  # @10
        while changed:  # @11
            changed = False  # @12
            for u in range(0, n):  # @13
                if seen[u] == 1:  # @14
                    for v in rooms[u]:  # @15
                        if seen[v] == 0:  # @16
                            seen[v] = 1  # @17
                            count += 1  # @18
                            changed = True  # @19
        return count == n  # @25
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    rooms = [data.ints() for _ in range(n)]
    for row in rooms:
        data.check(len(set(row)) == len(row), "同一房间的钥匙不能重复。")
        for x in row:
            data.range(x, 0, n-1)
    return s.canVisitAllRooms(rooms)

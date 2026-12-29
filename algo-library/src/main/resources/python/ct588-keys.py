from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:  # @5
        n = len(rooms)  # @6
        seen = [0] * (n)  # @7
        seen[0] = 1  # @8
        count = 1  # @9
        q = deque()  # @10
        q.append(0)  # @11
        while q:  # @12
            u = q.popleft()  # @13
            for v in rooms[u]:  # @14
                if seen[v] == 0:  # @15
                    seen[v] = 1  # @16
                    count += 1  # @17
                    q.append(v)  # @18
        return count == n  # @22
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    rooms = [data.ints() for _ in range(n)]
    for row in rooms:
        data.check(len(set(row)) == len(row), "同一房间的钥匙不能重复。")
        for x in row:
            data.range(x, 0, n-1)
    return s.canVisitAllRooms(rooms)

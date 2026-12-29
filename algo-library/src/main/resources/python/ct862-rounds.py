class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findShortestWay(self, maze: list[list[int]], ball: list[int], hole: list[int]) -> str:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        size = m * n  # @8
        start = ball[0] * n + ball[1]  # @9
        goal = hole[0] * n + hole[1]  # @10
        dr = [1,0,0,-1]  # @11
        dc = [0,-1,1,0]  # @12
        moves = "dlru"  # @13
        dist = [0] * (size)  # @14
        dist = [10000] * size  # @15
        path = [""] * size  # @16
        dist[start] = 0  # @17
        path[start] = ""  # @18
        for round in range(1, size):  # @19
            for u in range(0, size):  # @20
                if dist[u] < 10000 and u != goal:  # @21
                    for d in range(0, 4):  # @22
                        r = u // n  # @23
                        c = u % n  # @24
                        travel = 0  # @25
                        rolling = True  # @26
                        while rolling:  # @27
                            a = r + dr[d]  # @28
                            b = c + dc[d]  # @29
                            if a < 0 or a >= m or b < 0 or b >= n or maze[a][b] == 1:  # @30
                                break  # @31
                            r = a  # @33
                            c = b  # @34
                            travel += 1  # @35
                            rolling = r * n + c != goal  # @36
                        if travel > 0:  # @38
                            v = r * n + c  # @39
                            cost = dist[u] + travel  # @40
                            word = path[u] + moves[d]  # @41
                            if cost < dist[v] or (cost == dist[v] and word < path[v]):  # @42
                                dist[v] = cost  # @43
                                path[v] = word  # @44
        if dist[goal] < 10000:  # @51
            return path[goal]  # @52
        return "impossible"  # @54
# %%
def solve(data, s):
    maze=data.grid()
    data.check(len(maze)>=1 and len(maze)<=5,"数据尺寸无效。")
    for row in maze:
        for x in row: data.range(x,0,1)
    ball=data.ints()
    data.check(len(ball)>=2 and len(ball)<=2,"数据尺寸无效。")
    for x in ball: data.range(x,0,4)
    hole=data.ints()
    data.check(len(hole)>=2 and len(hole)<=2,"数据尺寸无效。")
    for x in hole: data.range(x,0,4)
    data.check(len(maze[0]) <= 5 and ball[0] < len(maze) and ball[1] < len(maze[0]) and hole[0] < len(maze) and hole[1] < len(maze[0]),"坐标或列数无效。")
    data.check(maze[ball[0]][ball[1]] == 0 and maze[hole[0]][hole[1]] == 0 and (ball[0] != hole[0] or ball[1] != hole[1]),"起点和洞口必须是不同空地。")
    return s.findShortestWay(maze,ball,hole)

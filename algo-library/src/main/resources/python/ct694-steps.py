class Solution:  # @4 封装解法，每次处理一组独立输入。
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:  # @5
        n = len(commands)  # @6
        blocked = set()  # @7
        for p in obstacles:  # @8
            blocked.add(p[0] * 1000 + p[1])  # @9
        dx = [0,1,0,-1]  # @11
        dy = [1,0,-1,0]  # @12
        dir = 0  # @13
        x = 0  # @14
        y = 0  # @15
        best = 0  # @16
        for i in range(0, n):  # @17
            if commands[i] == -2:  # @18
                dir = (dir + 3) % 4  # @19
            else:  # @21
                if commands[i] == -1:  # @22
                    dir = (dir + 1) % 4  # @23
                else:  # @25
                    steps = commands[i]  # @26
                    for j in range(0, steps):  # @27
                        u = x + dx[dir]  # @28
                        v = y + dy[dir]  # @29
                        if u * 1000 + v in blocked:  # @30
                            break  # @31
                        x = u  # @33
                        y = v  # @34
                        best = max(best, x * x + y * y)  # @35
        return best  # @40
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=16,"数据尺寸无效。")
    for x in a: data.range(x,-2,9)
    b=data.grid()
    data.check(len(b)>=0 and len(b)<=12 and (len(b)==0 or len(b[0])==2),"数据尺寸无效。")
    for row in b:
        for x in row: data.range(x,-100,100)
    data.check(0 not in a,"指令不能是零。")
    return s.robotSim(a,b)

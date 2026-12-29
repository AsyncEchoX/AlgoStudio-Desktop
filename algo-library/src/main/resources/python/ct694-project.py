class Solution:  # @4 封装解法，每次处理一组独立输入。
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:  # @5
        n = len(commands)  # @6
        dx = [0,1,0,-1]  # @7
        dy = [1,0,-1,0]  # @8
        dir = 0  # @9
        x = 0  # @10
        y = 0  # @11
        best = 0  # @12
        for i in range(0, n):  # @13
            if commands[i] == -2:  # @14
                dir = (dir + 3) % 4  # @15
            else:  # @17
                if commands[i] == -1:  # @18
                    dir = (dir + 1) % 4  # @19
                else:  # @21
                    steps = commands[i]  # @22
                    for p in obstacles:  # @23
                        along = (p[0] - x) * dx[dir] + (p[1] - y) * dy[dir]  # @24
                        side = (p[0] - x) * dy[dir] - (p[1] - y) * dx[dir]  # @25
                        if side == 0 and along > 0:  # @26
                            steps = min(steps, along - 1)  # @27
                    x += dx[dir] * steps  # @30
                    y += dy[dir] * steps  # @31
                    best = max(best, x * x + y * y)  # @32
        return best  # @36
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

class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isRobotBounded(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        x = 0  # @7
        y = 0  # @8
        dx = [0,1,0,-1]  # @9
        dy = [1,0,-1,0]  # @10
        dir = 0  # @11
        for i in range(0, n):  # @12
            op = s[i]  # @13
            if op == 'G':  # @14
                x += dx[dir]  # @15
                y += dy[dir]  # @16
            else:  # @18
                dir = (dir + (1 if op == 'R' else 3)) % 4  # @19
        return (x == 0 and y == 0) or dir != 0  # @22
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[GLR]{1,40}",t),"指令无效。")
    return s.isRobotBounded(t)

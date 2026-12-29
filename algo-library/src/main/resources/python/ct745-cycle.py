class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isRobotBounded(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        x = 0  # @7
        y = 0  # @8
        dx = 0  # @9
        dy = 1  # @10
        for turn in range(0, 4):  # @11
            for i in range(0, n):  # @12
                op = s[i]  # @13
                if op == 'G':  # @14
                    x += dx  # @15
                    y += dy  # @16
                else:  # @18
                    old = dx  # @19
                    dx = dy if op == 'R' else -dy  # @20
                    dy = -old if op == 'R' else old  # @21
        return x == 0 and y == 0  # @25
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[GLR]{1,40}",t),"指令无效。")
    return s.isRobotBounded(t)

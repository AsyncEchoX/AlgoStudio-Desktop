import math  # @- 使用圆周率和双参数反正切。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def visiblePoints(self, points: list[list[int]], angle: int, location: list[int]) -> int:  # @5
        n = len(points)  # @6
        circle = 2 * math.pi  # @7
        limit = angle * circle / 360.0 + 1e-12  # @8
        same = 0  # @9
        best = 0  # @10
        for i in range(0, n):  # @11
            ax = points[i][0] - location[0]  # @12
            ay = points[i][1] - location[1]  # @13
            if ax == 0 and ay == 0:  # @14
                same += 1  # @15
            else:  # @17
                count = 0  # @18
                for j in range(0, n):  # @19
                    bx = points[j][0] - location[0]  # @20
                    by = points[j][1] - location[1]  # @21
                    if bx != 0 or by != 0:  # @22
                        cross = ax * by - ay * bx  # @23
                        dot = ax * bx + ay * by  # @24
                        theta = math.atan2(cross, dot)  # @25
                        if theta < 0:  # @26
                            theta += circle  # @27
                        if theta <= limit:  # @29
                            count += 1  # @30
                best = max(best, count)  # @34
        return best + same  # @37
# %%
def solve(data, s):
    p=data.grid()
    data.check(len(p)>=1 and len(p)<=24 and (len(p)==0 or len(p[0])==2),"数据尺寸无效。")
    for row in p:
        for x in row: data.range(x,0,100)
    angle=data.range(data.num(),0,359)
    loc=data.ints()
    data.check(len(loc)>=2 and len(loc)<=2,"数据尺寸无效。")
    for x in loc: data.range(x,0,100)
    return s.visiblePoints(p,angle,loc)

import math  # @- 使用圆周率和双参数反正切。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def visiblePoints(self, points: list[list[int]], angle: int, location: list[int]) -> int:  # @5
        n = len(points)  # @6
        circle = 2 * math.pi  # @7
        limit = angle * circle / 360.0 + 1e-12  # @8
        same = 0  # @9
        best = 0  # @10
        dirs = []  # @11
        for i in range(0, n):  # @12
            ax = points[i][0] - location[0]  # @13
            ay = points[i][1] - location[1]  # @14
            if ax == 0 and ay == 0:  # @15
                same += 1  # @16
            else:  # @18
                theta = math.atan2(ay, ax)  # @19
                dirs.append(theta)  # @20
        dirs.sort()  # @23
        size = n - same  # @24
        for i in range(0, size):  # @25
            dirs.append(dirs[i] + circle)  # @26
        right = 0  # @28
        for left in range(0, size):  # @29
            while right < left + size and dirs[right] - dirs[left] <= limit:  # @30
                right += 1  # @31
            best = max(best, right - left)  # @33
        return best + same  # @35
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

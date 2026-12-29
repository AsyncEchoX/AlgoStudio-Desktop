class Solution:  # @4 封装解法，每次处理一组独立输入。
    def checkOverlap(self, radius: int, cx: int, cy: int, x1: int, y1: int, x2: int, y2: int) -> bool:  # @5
        square = radius * radius  # @6
        vertical = x1 <= cx and cx <= x2 and y1 - radius <= cy and cy <= y2 + radius  # @7
        horizontal = y1 <= cy and cy <= y2 and x1 - radius <= cx and cx <= x2 + radius  # @8
        if vertical or horizontal:  # @9
            return True  # @10
        for x in (x1,x2):  # @12
            for y in (y1,y2):  # @13
                dx = x - cx  # @14
                dy = y - cy  # @15
                if dx * dx + dy * dy <= square:  # @16
                    return True  # @17
        return False  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=7 and len(a)<=7,"数据尺寸无效。")
    for x in a: data.range(x,-10000,10000)
    data.check(a[0] >= 1 and a[0] <= 2000 and a[3] < a[5] and a[4] < a[6],"半径或顶点无效。")
    return s.checkOverlap(a[0],a[1],a[2],a[3],a[4],a[5],a[6])

class Solution:  # @4 封装解法，每次处理一组独立输入。
    def checkOverlap(self, radius: int, cx: int, cy: int, x1: int, y1: int, x2: int, y2: int) -> bool:  # @5
        square = radius * radius  # @6
        x = min(x2, max(x1, cx))  # @7
        y = min(y2, max(y1, cy))  # @8
        dx = x - cx  # @9
        dy = y - cy  # @10
        return dx * dx + dy * dy <= square  # @11
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=7 and len(a)<=7,"数据尺寸无效。")
    for x in a: data.range(x,-10000,10000)
    data.check(a[0] >= 1 and a[0] <= 2000 and a[3] < a[5] and a[4] < a[6],"半径或顶点无效。")
    return s.checkOverlap(a[0],a[1],a[2],a[3],a[4],a[5],a[6])

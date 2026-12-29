from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:  # @5
        m = len(image)  # @6
        n = len(image[0])  # @7
        old = image[sr][sc]  # @8
        if old == color:  # @9
            return image  # @10
        delta = [-1, 0, 1, 0, -1]  # @12
        q = deque()  # @13
        image[sr][sc] = color  # @14
        q.append(sr * n + sc)  # @15
        while q:  # @16
            id = q.popleft()  # @17
            r = id // n  # @18
            c = id % n  # @19
            for d in range(0, 4):  # @20
                u = r + delta[d]  # @21
                v = c + delta[d + 1]  # @22
                if u >= 0 and u < m and v >= 0 and v < n:  # @23
                    if image[u][v] == old:  # @24
                        image[u][v] = color  # @25
                        q.append(u * n + v)  # @26
        return image  # @31
# %%
def solve(data, s):
    a=data.grid()
    data.check(1<=len(a)<=5 and len(a[0])<=5,"图像尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,99)
    r,c,k = data.range(data.num(),0,len(a)-1),data.range(data.num(),0,len(a[0])-1),data.range(data.num(),0,99)
    return s.floodFill(a,r,c,k)

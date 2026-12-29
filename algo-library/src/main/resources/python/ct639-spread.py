class Solution:  # @4 封装解法，每次处理一组独立输入。
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:  # @5
        m = len(image)  # @6
        n = len(image[0])  # @7
        old = image[sr][sc]  # @8
        if old == color:  # @9
            return image  # @10
        delta = [-1, 0, 1, 0, -1]  # @12
        mask = [[0] * (n) for _ in range(m)]  # @13
        mask[sr][sc] = 1  # @14
        changed = True  # @15
        while changed:  # @16
            changed = False  # @17
            for r in range(0, m):  # @18
                for c in range(0, n):  # @19
                    if mask[r][c] == 1:  # @20
                        for d in range(0, 4):  # @21
                            u = r + delta[d]  # @22
                            v = c + delta[d + 1]  # @23
                            if u >= 0 and u < m and v >= 0 and v < n:  # @24
                                if image[u][v] == old and mask[u][v] == 0:  # @25
                                    mask[u][v] = 1  # @26
                                    changed = True  # @27
        for r in range(0, m):  # @35
            for c in range(0, n):  # @36
                if mask[r][c] == 1:  # @37
                    image[r][c] = color  # @38
        return image  # @42
# %%
def solve(data, s):
    a=data.grid()
    data.check(1<=len(a)<=5 and len(a[0])<=5,"图像尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,99)
    r,c,k = data.range(data.num(),0,len(a)-1),data.range(data.num(),0,len(a[0])-1),data.range(data.num(),0,99)
    return s.floodFill(a,r,c,k)

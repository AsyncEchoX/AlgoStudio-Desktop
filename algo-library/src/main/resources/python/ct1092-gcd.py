class Solution:  # @4 封装本题解法。
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:  # @5
        n = len(coordinates)  # @6
        x = coordinates[0][0]  # @7
        y = coordinates[0][1]  # @8
        dx = 0  # @9
        dy = 0  # @10
        for i in range(1, n):  # @11
            a = coordinates[i][0] - x  # @12
            b = coordinates[i][1] - y  # @13
            u = abs(a)  # @14
            v = abs(b)  # @15
            while v != 0:  # @16
                r = u % v  # @17
                u = v  # @18
                v = r  # @19
            if a < 0 or (a == 0 and b < 0):  # @21
                u = -u  # @22
            a //= u  # @24
            b //= u  # @25
            if i == 1:  # @26
                dx = a  # @27
                dy = b  # @28
            if dx != a or dy != b:  # @30
                return False  # @31
        return True  # @34
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,40)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,-10000,10000)
    data.check(len(a)>=2 and len(set(map(tuple,a)))==len(a),"至少需要两个互不重复的点。")
    return s.checkStraightLine(a)

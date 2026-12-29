class Solution:  # @4 封装本题解法。
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:  # @5
        n = len(coordinates)  # @6
        x = coordinates[0][0]  # @7
        y = coordinates[0][1]  # @8
        dx = coordinates[1][0] - x  # @9
        dy = coordinates[1][1] - y  # @10
        for i in range(2, n):  # @11
            a = coordinates[i][0] - x  # @12
            b = coordinates[i][1] - y  # @13
            if dx * b != dy * a:  # @14
                return False  # @15
        return True  # @18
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

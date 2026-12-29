class Solution:  # @4 封装解法，每次处理一组独立输入。
    def triangleJudgement(self, rows: list[list[int]]) -> list[str]:  # @5
        n = len(rows)  # @6
        out = []  # @7
        for i in range(0, n):  # @8
            row = rows[i]  # @9
            x = row[0]  # @10
            y = row[1]  # @11
            z = row[2]  # @12
            okX = y > x - z  # @13
            okY = z > y - x  # @14
            okZ = x > z - y  # @15
            ok = okX and okY and okZ  # @16
            out.append("Yes" if ok else "No")  # @17
        return out  # @19
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=16 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,1,2147483647)
    return s.triangleJudgement(a)

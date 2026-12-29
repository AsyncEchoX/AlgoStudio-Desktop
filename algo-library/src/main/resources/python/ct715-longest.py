class Solution:  # @4 封装解法，每次处理一组独立输入。
    def triangleJudgement(self, rows: list[list[int]]) -> list[str]:  # @5
        n = len(rows)  # @6
        out = []  # @7
        for i in range(0, n):  # @8
            row = rows[i]  # @9
            longest = max(row[0], max(row[1], row[2]))  # @10
            total = row[0] + row[1] + row[2]  # @11
            ok = total - longest > longest  # @12
            out.append("Yes" if ok else "No")  # @13
        return out  # @15
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=16 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,1,2147483647)
    return s.triangleJudgement(a)

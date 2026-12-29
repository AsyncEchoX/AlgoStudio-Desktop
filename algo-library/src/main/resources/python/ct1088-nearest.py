class Solution:  # @4 封装解法，每次处理一组独立输入。
    def queensAttacktheKing(self, queens: list[list[int]], king: list[int]) -> list[list[int]]:  # @5
        n = len(queens)  # @6
        hit = [0] * (64)  # @7
        best = [0] * (9)  # @8
        at = [0] * (9)  # @9
        for p in queens:  # @10
            x = p[0] - king[0]  # @11
            y = p[1] - king[1]  # @12
            if x == 0 or y == 0 or abs(x) == abs(y):  # @13
                dr = (x > 0) - (x < 0)  # @14
                dc = (y > 0) - (y < 0)  # @15
                key = 3 * (dr + 1) + dc + 1  # @16
                d = max(abs(x), abs(y))  # @17
                if best[key] == 0 or d < best[key]:  # @18
                    best[key] = d  # @19
                    at[key] = p[0] * 8 + p[1]  # @20
        for i in range(0, 9):  # @24
            if best[i] > 0:  # @25
                hit[at[i]] = 1  # @26
        out = []  # @29
        for i in range(0, 64):  # @30
            if hit[i] == 1:  # @31
                out.append([i // 8, i % 8])  # @32
        return out  # @35
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=63 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,7)
    k=data.ints()
    data.check(len(k)>=2 and len(k)<=2,"数据尺寸无效。")
    for x in k: data.range(x,0,7)
    data.check(len(set(map(tuple,a))|{tuple(k)})==len(a)+1,"棋子重叠。")
    return s.queensAttacktheKing(a,k)

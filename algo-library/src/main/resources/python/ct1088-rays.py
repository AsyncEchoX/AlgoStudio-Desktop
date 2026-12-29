class Solution:  # @4 封装解法，每次处理一组独立输入。
    def queensAttacktheKing(self, queens: list[list[int]], king: list[int]) -> list[list[int]]:  # @5
        n = len(queens)  # @6
        hit = [0] * (64)  # @7
        board = [[0] * (8) for _ in range(8)]  # @8
        for p in queens:  # @9
            board[p[0]][p[1]] = 1  # @10
        for dr in range(-1, 2):  # @12
            for dc in range(-1, 2):  # @13
                if dr != 0 or dc != 0:  # @14
                    r = king[0] + dr  # @15
                    c = king[1] + dc  # @16
                    while r >= 0 and r < 8 and c >= 0 and c < 8:  # @17
                        if board[r][c] == 1:  # @18
                            hit[r * 8 + c] = 1  # @19
                            break  # @20
                        r += dr  # @22
                        c += dc  # @23
        out = []  # @28
        for i in range(0, 64):  # @29
            if hit[i] == 1:  # @30
                out.append([i // 8, i % 8])  # @31
        return out  # @34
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

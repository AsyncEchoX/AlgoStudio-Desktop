class Solution:  # @4 封装解法，每次处理一组独立输入。
    def printKMoves(self, k: int) -> list[str]:  # @5
        size = 2 * k + 1  # @6
        r = k  # @7
        c = k  # @8
        d = 0  # @9
        dirs = "RDLU"  # @10
        dr = [0,1,0,-1]  # @11
        dc = [1,0,-1,0]  # @12
        top = k  # @13
        bottom = k  # @14
        left = k  # @15
        right = k  # @16
        black = set()  # @17
        for i in range(0, k):  # @18
            key = r * size + c  # @19
            if key in black:  # @20
                black.remove(key)  # @21
                d = (d + 3) % 4  # @22
            else:  # @24
                black.add(key)  # @25
                d = (d + 1) % 4  # @26
            r += dr[d]  # @28
            c += dc[d]  # @29
            top = min(top, r)  # @30
            bottom = max(bottom, r)  # @31
            left = min(left, c)  # @32
            right = max(right, c)  # @33
        out = []  # @35
        for x in range(top, bottom + 1):  # @36
            row = []  # @37
            for y in range(left, right + 1):  # @38
                ch = '_'  # @39
                if x == r and y == c:  # @40
                    ch = dirs[d]  # @41
                else:  # @43
                    if x * size + y in black:  # @44
                        ch = 'X'  # @45
                row.append(ch)  # @48
            out.append("".join(row))  # @50
        return out  # @52
# %%
def solve(data, s):
    k=data.range(data.num(),0,32)
    return s.printKMoves(k)

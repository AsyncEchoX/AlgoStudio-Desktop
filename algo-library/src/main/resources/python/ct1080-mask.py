class Solution:  # @4 封装解法，每次处理一组独立输入。
    def largestOverlap(self, a: list[list[int]], b: list[list[int]]) -> int:  # @5
        n = len(a)  # @6
        best = 0  # @7
        left = [0] * (n)  # @8
        right = [0] * (n)  # @9
        for r in range(0, n):  # @10
            for c in range(0, n):  # @11
                if a[r][c] == 1:  # @12
                    left[r] |= 1 << c  # @13
                if b[r][c] == 1:  # @15
                    right[r] |= 1 << c  # @16
        for dy in range(1 - n, n):  # @20
            for dx in range(1 - n, n):  # @21
                total = 0  # @22
                for r in range(0, n):  # @23
                    target = r + dy  # @24
                    if target >= 0 and target < n:  # @25
                        shifted = left[r] << dx if dx >= 0 else left[r] >> (-dx)  # @26
                        both = shifted & right[target]  # @27
                        total += both.bit_count()  # @28
                best = max(best, total)  # @31
        return best  # @34
# %%
def solve(data, s):
    a,b=data.grid(),data.grid()
    data.check(len(a) >= 1 and len(a) <= 6 and len(b) == len(a) and len(a[0]) == len(a) and len(b[0]) == len(a),"需要同尺寸的方阵。")
    for g in (a,b):
        for row in g:
            for x in row:data.range(x,0,1)
    return s.largestOverlap(a,b)

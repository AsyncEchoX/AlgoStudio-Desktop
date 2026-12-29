class Solution:  # @4 封装本题解法。
    def tilingRectangle(self, n: int, m: int) -> int:  # @5
        width = min(n, m)  # @6
        height = max(n, m)  # @7
        stack = []  # @8
        stack.append([0] * (height + 1))  # @9
        full = (1 << width) - 1  # @10
        best = width * height  # @11
        while stack:  # @12
            state = stack.pop()  # @13
            used = state[height]  # @14
            r = 0  # @15
            while r < height and state[r] == full:  # @16
                r += 1  # @17
            if r == height:  # @19
                best = min(best, used)  # @20
            else:  # @21
                empty = 0  # @22
                for j in range(r, height):  # @23
                    empty += width - state[j].bit_count()  # @24
                sideMax = min(width, height - r)  # @26
                if (best - used - 1) * sideMax * sideMax >= empty:  # @27
                    c = 0  # @28
                    while (state[r] & (1 << c)) != 0:  # @29
                        c += 1  # @30
                    limit = min(width - c, height - r)  # @32
                    for side in range(1, limit + 1):  # @33
                        mask = ((1 << side) - 1) << c  # @34
                        free = True  # @35
                        for j in range(r, r + side):  # @36
                            if (state[j] & mask) != 0:  # @37
                                free = False  # @38
                        if not free:  # @41
                            break  # @42
                        next = state.copy()  # @44
                        for j in range(r, r + side):  # @45
                            next[j] |= mask  # @46
                        next[height] = used + 1  # @48
                        stack.append(next)  # @49
        return best  # @54
# %%
def solve(data, s):
    a = data.range(data.num(),1,13)
    b = data.range(data.num(),1,13)
    return s.tilingRectangle(a, b)

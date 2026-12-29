class Solution:  # @4 封装本题解法。
    def tilingRectangle(self, n: int, m: int) -> int:  # @5
        width = min(n, m)  # @6
        height = max(n, m)  # @7
        from collections import deque; queue = deque()  # @8
        seen = set()  # @9
        queue.append([0] * width)  # @10
        seen.add(0)  # @11
        used = 0  # @12
        while queue:  # @13
            count = len(queue)  # @14
            for p in range(0, count):  # @15
                h = queue.popleft()  # @16
                x = 0  # @17
                for j in range(1, width):  # @18
                    if h[j] < h[x]:  # @19
                        x = j  # @20
                y = h[x]  # @23
                if y == height:  # @24
                    return used  # @25
                limit = min(width - x, height - y)  # @27
                for side in range(1, limit + 1):  # @28
                    if h[x + side - 1] != y:  # @29
                        break  # @30
                    next = h.copy()  # @32
                    for j in range(x, x + side):  # @33
                        next[j] += side  # @34
                    code = 0  # @36
                    rev = 0  # @37
                    for j in range(0, width):  # @38
                        code = (code << 4) + next[j]  # @39
                        rev = (rev << 4) + next[width - j - 1]  # @40
                    key = min(code, rev)  # @42
                    if key not in seen:  # @43
                        seen.add(key)  # @44
                        queue.append(next)  # @45
            used += 1  # @49
        return -1  # @51
# %%
def solve(data, s):
    a = data.range(data.num(),1,13)
    b = data.range(data.num(),1,13)
    return s.tilingRectangle(a, b)

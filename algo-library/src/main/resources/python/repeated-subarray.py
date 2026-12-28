class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findLength(self, first: list[int], second: list[int]) -> int:  # @5
        a = first if len(first) <= len(second) else second  # @6
        b = second if a == first else first  # @7
        if len(a) == 0:  # @8
            return 0  # @9
        cap = 2 * len(a) + 1  # @11
        go = [[0] * 101 for _ in range(cap)]  # @12
        span, link = [0] * cap, [0] * cap  # @13
        size, last = 1, 0  # @14
        link[0] = -1  # @15
        for x in a:  # @16
            cur = size  # @17
            size += 1  # @- 更新 size，供下一步使用。
            span[cur] = span[last] + 1  # @18
            p = last  # @19
            while p >= 0 and go[p][x] == 0:  # @20
                go[p][x] = cur  # @21
                p = link[p]  # @22
            if p < 0:  # @24
                link[cur] = 0  # @25
            else:  # @26
                q = go[p][x]  # @27
                if span[p] + 1 == span[q]:  # @28
                    link[cur] = q  # @29
                else:  # @30
                    clone = size  # @31
                    size += 1  # @- 更新 size，供下一步使用。
                    go[clone] = go[q][:]  # @32
                    span[clone] = span[p] + 1  # @33
                    link[clone] = link[q]  # @34
                    while p >= 0 and go[p][x] == q:  # @35
                        go[p][x] = clone  # @36
                        p = link[p]  # @37
                    link[q] = clone  # @39
                    link[cur] = clone  # @40
            last = cur  # @43
        v, length, best = 0, 0, 0  # @45
        for x in b:  # @46
            while v != 0 and go[v][x] == 0:  # @47
                v = link[v]  # @48
                length = span[v]  # @49
            if go[v][x] != 0:  # @51
                v = go[v][x]  # @52
                length += 1  # @53
            best = max(best, length)  # @55
        return best  # @57
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for x in [a, b]:
        data.check(len(x) <= 64, '每行最多 64 项')
        for v in x:
            data.range(v, 0, 100)
    return s.findLength(a, b)

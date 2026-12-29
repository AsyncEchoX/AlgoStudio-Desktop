class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestDupSubstring(self, text: str) -> str:  # @5
        n = len(text)  # @6
        if n < 2:  # @7
            return ""  # @8
        go = [[0] * 26 for _ in range(2 * n)]  # @10
        link = [0] * (2 * n)  # @11
        length = [0] * (2 * n)  # @12
        times = [0] * (2 * n)  # @13
        first = [0] * (2 * n)  # @14
        link[0] = -1  # @15
        size = 1  # @16
        last = 0  # @17
        for i in range(n):  # @18
            ch = ord(text[i]) - ord('a')  # @19
            cur = size  # @20
            size += 1  # @21
            length[cur] = length[last] + 1  # @22
            first[cur] = i  # @23
            times[cur] = 1  # @24
            p = last  # @25
            while p >= 0 and go[p][ch] == 0:  # @26
                go[p][ch] = cur  # @27
                p = link[p]  # @28
            if p < 0:  # @30
                link[cur] = 0  # @31
            else:  # @32
                q = go[p][ch]  # @33
                if length[p] + 1 == length[q]:  # @34
                    link[cur] = q  # @35
                else:  # @36
                    cloneNode = size  # @37
                    size += 1  # @38
                    length[cloneNode] = length[p] + 1  # @39
                    go[cloneNode] = go[q].copy()  # @40
                    first[cloneNode] = first[q]  # @41
                    link[cloneNode] = link[q]  # @42
                    while p >= 0 and go[p][ch] == q:  # @43
                        go[p][ch] = cloneNode  # @44
                        p = link[p]  # @45
                    link[q] = cloneNode  # @47
                    link[cur] = cloneNode  # @48
            last = cur  # @51
        buckets = [0] * (n + 1)  # @53
        for v in range(size):  # @54
            buckets[length[v]] += 1  # @55
        for i in range(1, n + 1):  # @57
            buckets[i] += buckets[i - 1]  # @58
        order = [0] * size  # @60
        for v in range(size):  # @61
            buckets[length[v]] -= 1  # @62
            order[buckets[length[v]]] = v  # @63
        best = 0  # @65
        start = 0  # @66
        for i in range(size - 1, 0, -1):  # @67
            v = order[i]  # @68
            times[link[v]] += times[v]  # @69
            pos = first[v] - length[v] + 1  # @70
            if times[v] >= 2 and (length[v] > best or length[v] == best and pos < start):  # @71
                start = pos  # @72
                best = length[v]  # @73
        return text[start:start + best]  # @76
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 24, "text 长度应在 0 到 24 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.longestDupSubstring(text)

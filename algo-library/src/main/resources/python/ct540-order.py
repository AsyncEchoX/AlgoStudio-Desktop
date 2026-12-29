class Solution:  # @4 封装解法，每次处理一组独立输入。
    def alienOrder(self, words: list[str]) -> str:  # @5
        n = len(words)  # @6
        seen = [0] * (26)  # @7
        for w in words:  # @8
            for c in w:  # @9
                seen[ord(c) - ord('a')] = 1  # @10
        letters = []  # @13
        for i in range(0, 26):  # @14
            if seen[i] == 1:  # @15
                letters.append(chr(ord('a') + i))  # @16
        m = len(letters)  # @19
        need = [0] * (m)  # @20
        for i in range(1, n):  # @21
            a, b = words[i-1], words[i]  # @22
            j = 0  # @23
            while j < len(a) and j < len(b) and a[j] == b[j]:  # @24
                j += 1  # @25
            if j == len(b) and j < len(a):  # @27
                return ""  # @28
            if j < len(b) and j < len(a):  # @30
                u = letters.index(a[j])  # @31
                v = letters.index(b[j])  # @32
                need[v] |= 1 << u  # @33
        full = (1 << m) - 1  # @36
        out = []  # @37
        used = 0  # @38
        while used != full:  # @39
            pick = -1  # @40
            for k in range(0, m):  # @41
                if not used & (1 << k) and used & need[k] == need[k]:  # @42
                    pick = k  # @43
                    break  # @44
            if pick < 0:  # @47
                return ""  # @48
            out.append(letters[pick])  # @50
            used |= 1 << pick  # @51
        return ''.join(out)  # @53
# %%
def solve(data, s):
    words = data.words()
    data.range(len(words), 1, 12)
    for w in words:
        data.check(1 <= len(w) <= 12 and all('a' <= c <= 'z' for c in w), "需要小写字母。")
    data.check(len(set("".join(words))) <= 7, "最多 7 种字母。")
    return s.alienOrder(words)

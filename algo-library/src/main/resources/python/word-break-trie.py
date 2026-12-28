class Solution:  # @4 把解法和辅助方法放在同一类中。
    def wordBreak(self, s: str, words: list[str]) -> bool:  # @5
        n = len(s)  # @6
        ok = [False] * (n + 1)  # @7
        ok[0] = True  # @8
        next = []  # @9
        end = []  # @10
        next.append([0] * 26)  # @11
        end.append(False)  # @12
        for word in words:  # @13
            u = 0  # @14
            for j in range(len(word)):  # @15
                c = ord(word[j]) - ord('a')  # @16
                if next[u][c] == 0:  # @17
                    next[u][c] = len(next)  # @18
                    next.append([0] * 26)  # @19
                    end.append(False)  # @20
                u = next[u][c]  # @22
            end[u] = True  # @24
        for i in range(n):  # @26
            if not ok[i]:  # @27
                continue  # @28
            u = 0  # @30
            for j in range(i, n):  # @31
                u = next[u][ord(s[j]) - ord('a')]  # @32
                if u == 0:  # @33
                    break  # @34
                if end[u]:  # @36
                    ok[j + 1] = True  # @37
        return ok[n]  # @41
# %%
def solve(data, s):
    textValue = data.line()
    words = data.words()
    data.check(re.fullmatch('[a-z]{0,40}', textValue) and len(words) <= 16, '目标最多 40 个小写字母，字典最多 16 个词')
    for w in words:
        data.check(re.fullmatch('[a-z]{1,20}', w), '字典词需要 1～20 个小写字母')
    return s.wordBreak(textValue, list(words))

class Solution:  # @4 封装本题解法。
    def stringMatching(self, words: list[str]) -> list[str]:  # @5
        n = len(words)  # @6
        answer = []  # @7
        for i in range(0, n):  # @8
            pattern = words[i]  # @9
            m = len(pattern)  # @10
            found = False  # @11
            pi = [0] * (m)  # @12
            for p in range(1, m):  # @13
                q = pi[p - 1]  # @14
                while q > 0 and pattern[p] != pattern[q]:  # @15
                    q = pi[q - 1]  # @16
                if pattern[p] == pattern[q]:  # @18
                    q += 1  # @19
                pi[p] = q  # @21
            for j in range(0, n):  # @23
                text = words[j]  # @24
                if len(text) > m:  # @25
                    q = 0  # @26
                    for p in range(0, len(text)):  # @27
                        while q > 0 and text[p] != pattern[q]:  # @28
                            q = pi[q - 1]  # @29
                        if text[p] == pattern[q]:  # @31
                            q += 1  # @32
                        if q == m:  # @34
                            found = True  # @35
                            break  # @36
                if found:  # @40
                    break  # @41
            if found:  # @44
                answer.append(pattern)  # @45
        return answer  # @48
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,24)
    for w in a:
        data.range(len(w),1,30)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(len(set(a))==len(a),"单词必须互不相同。")
    return s.stringMatching(a)

class Solution:  # @4 封装本题解法。
    def stringMatching(self, words: list[str]) -> list[str]:  # @5
        n = len(words)  # @6
        answer = []  # @7
        for i in range(0, n):  # @8
            pattern = words[i]  # @9
            m = len(pattern)  # @10
            found = False  # @11
            for j in range(0, n):  # @12
                if i != j:  # @13
                    text = words[j]  # @14
                    limit = len(text) - m  # @15
                    for start in range(0, limit + 1):  # @16
                        p = 0  # @17
                        while p < m and pattern[p] == text[start + p]:  # @18
                            p += 1  # @19
                        if p == m:  # @21
                            found = True  # @22
                            break  # @23
                if found:  # @27
                    break  # @28
            if found:  # @31
                answer.append(pattern)  # @32
        return answer  # @35
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,24)
    for w in a:
        data.range(len(w),1,30)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(len(set(a))==len(a),"单词必须互不相同。")
    return s.stringMatching(a)

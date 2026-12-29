class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numSimilarGroups(self, words: list[str]) -> int:  # @5
        n = len(words)  # @6
        width = len(words[0])  # @7
        parent = [0] * (n)  # @8
        groups = n  # @9
        for i in range(0, n):  # @10
            parent[i] = i  # @11
        for i in range(0, n):  # @13
            for j in range(i + 1, n):  # @14
                diff = 0  # @15
                for k in range(0, width):  # @16
                    if words[i][k] != words[j][k]:  # @17
                        diff += 1  # @18
                if diff == 0 or diff == 2:  # @21
                    a = i  # @22
                    while parent[a] != a:  # @23
                        a = parent[a]  # @24
                    b = j  # @26
                    while parent[b] != b:  # @27
                        b = parent[b]  # @28
                    if a != b:  # @30
                        parent[a] = b  # @31
                        groups -= 1  # @32
        return groups  # @37
# %%
def solve(data, s):
    w=data.words()
    data.check(len(w) >= 1 and len(w) <= 14,"单词数无效。")
    base=sorted(w[0])
    for x in w:data.check(re.fullmatch("[a-z]{1,9}",x) and sorted(x)==base,"单词必须互为异位词。")
    return s.numSimilarGroups(w)

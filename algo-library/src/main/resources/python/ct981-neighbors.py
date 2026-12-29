from collections import deque  # @- 使用双端队列进行逐层搜索。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numSimilarGroups(self, words: list[str]) -> int:  # @5
        n = len(words)  # @6
        width = len(words[0])  # @7
        rest = set(words)  # @8
        q = deque()  # @9
        groups = 0  # @10
        for start in words:  # @11
            if start in rest:  # @12
                groups += 1  # @13
                rest.remove(start)  # @14
                q.append(start)  # @15
                while q:  # @16
                    word = q.popleft()  # @17
                    chars = list(word)  # @18
                    for i in range(0, width):  # @19
                        for j in range(i + 1, width):  # @20
                            tmp = chars[i]  # @21
                            chars[i] = chars[j]  # @22
                            chars[j] = tmp  # @23
                            next = "".join(chars)  # @24
                            if next in rest:  # @25
                                rest.remove(next)  # @26
                                q.append(next)  # @27
                            chars[j] = chars[i]  # @29
                            chars[i] = tmp  # @30
        return groups  # @36
# %%
def solve(data, s):
    w=data.words()
    data.check(len(w) >= 1 and len(w) <= 14,"单词数无效。")
    base=sorted(w[0])
    for x in w:data.check(re.fullmatch("[a-z]{1,9}",x) and sorted(x)==base,"单词必须互为异位词。")
    return s.numSimilarGroups(w)

class Solution:  # @4 封装解法，每次处理一组独立输入。
    def arrangeWords(self, text: str) -> str:  # @5
        lower = text.lower()  # @6
        words = lower.split(" ")  # @7
        n = len(words)  # @8
        lengths = [0] * (n)  # @9
        for i in range(0, n):  # @10
            lengths[i] = len(words[i])  # @11
        limit = len(text)  # @13
        count = [0] * (limit + 1)  # @14
        for size in lengths:  # @15
            count[size] += 1  # @16
        next = [0] * (limit + 1)  # @18
        for i in range(1, limit + 1):  # @19
            next[i] = next[i - 1] + count[i - 1]  # @20
        order = [0] * (n)  # @22
        for i in range(0, n):  # @23
            size = lengths[i]  # @24
            order[next[size]] = i  # @25
            next[size] += 1  # @26
        out = []  # @28
        for i in order:  # @29
            out.append(words[i])  # @30
        joined = " ".join(out)  # @32
        return joined[0].upper() + joined[1:]  # @33
# %%
def solve(data, s):
    t=data.line()
    data.check(len(t)<=64 and re.fullmatch("[A-Z][a-z]*( [a-z]+)*",t),"句子格式无效。")
    return s.arrangeWords(t)

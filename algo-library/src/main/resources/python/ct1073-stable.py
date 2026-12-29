class Solution:  # @4 封装解法，每次处理一组独立输入。
    def arrangeWords(self, text: str) -> str:  # @5
        lower = text.lower()  # @6
        words = lower.split(" ")  # @7
        n = len(words)  # @8
        lengths = [0] * (n)  # @9
        for i in range(0, n):  # @10
            lengths[i] = len(words[i])  # @11
        order = [0] * n  # @13
        for i in range(0, n):  # @14
            order[i] = i  # @15
        order.sort(key=lambda i: lengths[i])  # @17
        out = []  # @18
        for i in order:  # @19
            out.append(words[i])  # @20
        joined = " ".join(out)  # @22
        return joined[0].upper() + joined[1:]  # @23
# %%
def solve(data, s):
    t=data.line()
    data.check(len(t)<=64 and re.fullmatch("[A-Z][a-z]*( [a-z]+)*",t),"句子格式无效。")
    return s.arrangeWords(t)

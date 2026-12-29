class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isAlienSorted(self, words: list[str], order: str) -> bool:  # @5
        n = len(words)  # @6
        codes = [""] * n  # @7
        for i in range(0, n):  # @8
            word = []  # @9
            m = len(words[i])  # @10
            for j in range(0, m):  # @11
                pos = order.index(words[i][j])  # @12
                word.append(chr(ord('a') + pos))  # @13
            codes[i] = "".join(word)  # @15
        ordered = codes.copy()  # @17
        ordered.sort()  # @18
        return codes == ordered  # @19
# %%
def solve(data, s):
    w,t=data.words(),data.line()
    data.check(len(w) >= 1 and len(w) <= 16,"单词数无效。")
    for x in w:data.check(re.fullmatch("[a-z]{1,16}",x),"单词无效。")
    data.check(sorted(t)==list("abcdefghijklmnopqrstuvwxyz"),"字母表无效。")
    return s.isAlienSorted(w,t)

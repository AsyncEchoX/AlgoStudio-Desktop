class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findNumOfValidWords(self, words: list[str], puzzles: list[str]) -> list[int]:  # @5
        n = len(words)  # @6
        masks = [0] * (n)  # @7
        for i in range(0, n):  # @8
            mask = 0  # @9
            width = len(words[i])  # @10
            for j in range(0, width):  # @11
                bit = ord(words[i][j]) - ord('a')  # @12
                mask |= 1 << bit  # @13
            masks[i] = mask  # @15
        out = []  # @17
        for p in puzzles:  # @18
            first = 1 << (ord(p[0]) - ord('a'))  # @19
            rest = 0  # @20
            for j in range(1, 7):  # @21
                rest |= 1 << (ord(p[j]) - ord('a'))  # @22
            allowed = first | rest  # @24
            count = 0  # @25
            for mask in masks:  # @26
                if (mask & first) != 0 and (mask & allowed) == mask:  # @27
                    count += 1  # @28
            out.append(count)  # @31
        return out  # @33
# %%
def solve(data, s):
    w,p=data.words(),data.words()
    data.check(len(w) >= 1 and len(w) <= 32 and len(p) >= 1 and len(p) <= 12,"单词或谜面数量不在范围内。")
    for t in w:data.check(re.fullmatch("[a-z]{4,50}",t),"单词无效。")
    for t in p:data.check(re.fullmatch("[a-z]{7}",t) and len(set(t))==7,"谜面应由七个互异字母构成。")
    return s.findNumOfValidWords(w,p)

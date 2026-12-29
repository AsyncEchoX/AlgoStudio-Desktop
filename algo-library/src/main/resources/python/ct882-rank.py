class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isAlienSorted(self, words: list[str], order: str) -> bool:  # @5
        n = len(words)  # @6
        rank = [0] * (26)  # @7
        for i in range(0, 26):  # @8
            x = ord(order[i]) - ord('a')  # @9
            rank[x] = i  # @10
        for i in range(1, n):  # @12
            a = words[i - 1]  # @13
            b = words[i]  # @14
            m = min(len(a), len(b))  # @15
            j = 0  # @16
            while j < m and a[j] == b[j]:  # @17
                j += 1  # @18
            if j == m:  # @20
                if len(a) > len(b):  # @21
                    return False  # @22
            else:  # @25
                u = ord(a[j]) - ord('a')  # @26
                v = ord(b[j]) - ord('a')  # @27
                if rank[u] > rank[v]:  # @28
                    return False  # @29
        return True  # @33
# %%
def solve(data, s):
    w,t=data.words(),data.line()
    data.check(len(w) >= 1 and len(w) <= 16,"单词数无效。")
    for x in w:data.check(re.fullmatch("[a-z]{1,16}",x),"单词无效。")
    data.check(sorted(t)==list("abcdefghijklmnopqrstuvwxyz"),"字母表无效。")
    return s.isAlienSorted(w,t)

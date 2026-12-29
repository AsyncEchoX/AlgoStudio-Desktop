class Solution:  # @4 封装本题解法。
    def search(self, words, pre, suf):  # @5
        out = [0] * len(pre)  # @6
        index = {}  # @7
        for i in range(len(words)):  # @8
            w = words[i]  # @9
            n = len(w)  # @10
            for a in range(1, n+1):  # @11
                for b in range(1, n+1):  # @12
                    key = w[:a] + "#" + w[n-b:]  # @13
                    index[key] = i  # @14
        for j in range(len(out)):  # @18
            key = pre[j] + "#" + suf[j]  # @19
            out[j] = index.get(key,-1)  # @20
        return out  # @22
# %%
def solve(data,s):
    w,p,q=data.words(),data.words(),data.words()
    data.check(1<=len(w)<=16 and 1<=len(p)==len(q)<=16,"词典与查询各 1 至 16 项，前后缀等量。")
    for v in w+p+q:
        data.check(1<=len(v)<=7 and all("a"<=x<="z" for x in v),"每项为 1 至 7 个小写字母。")
    return s.search(w,p,q)

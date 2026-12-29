class Solution:  # @4 封装本题解法。
    def search(self, words, pre, suf):  # @5
        out = [0] * len(pre)  # @6
        for j in range(len(out)):  # @7
            out[j] = -1  # @8
            for i in range(len(words)-1,-1,-1):  # @9
                w = words[i]  # @10
                if w.startswith(pre[j]) and w.endswith(suf[j]):  # @11
                    out[j] = i  # @12
                    break  # @13
        return out  # @17
# %%
def solve(data,s):
    w,p,q=data.words(),data.words(),data.words()
    data.check(1<=len(w)<=16 and 1<=len(p)==len(q)<=16,"词典与查询各 1 至 16 项，前后缀等量。")
    for v in w+p+q:
        data.check(1<=len(v)<=7 and all("a"<=x<="z" for x in v),"每项为 1 至 7 个小写字母。")
    return s.search(w,p,q)

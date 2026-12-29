class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getFolderNames(self, names: list[str]) -> list[str]:  # @5
        n = len(names)  # @6
        out = []  # @7
        next = {}  # @8
        for i in range(0, n):  # @9
            base = names[i]  # @10
            chosen = base  # @11
            if base in next:  # @12
                k = next[base]  # @13
                while chosen in next:  # @14
                    chosen = base + "(" + str(k) + ")"  # @15
                    k += 1  # @16
                next[base] = k  # @18
            next[chosen] = 1  # @20
            out.append(chosen)  # @21
        return out  # @23
# %%
def solve(data, s):
    a=data.words()
    data.check(len(a) >= 1 and len(a) <= 32,"名称数量无效。")
    for t in a:data.check(re.fullmatch("[a-z0-9()]{1,20}",t),"名称格式无效。")
    return s.getFolderNames(a)

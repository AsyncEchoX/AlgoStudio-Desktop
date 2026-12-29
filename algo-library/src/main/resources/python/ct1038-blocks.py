import re  # @- 验证已用后缀是否为规范正整数。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getFolderNames(self, names: list[str]) -> list[str]:  # @5
        n = len(names)  # @6
        out = []  # @7
        for i in range(0, n):  # @8
            base = names[i]  # @9
            chosen = base  # @10
            taken = False  # @11
            used = [0] * (i + 2)  # @12
            prefix = base + "("  # @13
            for old in out:  # @14
                if old == base:  # @15
                    taken = True  # @16
                if old.startswith(prefix) and old.endswith(")"):  # @18
                    digits = old[len(prefix):-1]  # @19
                    if re.fullmatch("[1-9][0-9]?", digits):  # @20
                        value = int(digits)  # @21
                        if value <= i + 1:  # @22
                            used[value] = 1  # @23
            if taken:  # @28
                k = 1  # @29
                while used[k] == 1:  # @30
                    k += 1  # @31
                chosen = base + "(" + str(k) + ")"  # @33
            out.append(chosen)  # @35
        return out  # @37
# %%
def solve(data, s):
    a=data.words()
    data.check(len(a) >= 1 and len(a) <= 32,"名称数量无效。")
    for t in a:data.check(re.fullmatch("[a-z0-9()]{1,20}",t),"名称格式无效。")
    return s.getFolderNames(a)

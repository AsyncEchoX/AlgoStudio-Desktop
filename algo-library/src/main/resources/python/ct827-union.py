class Solution:  # @4 封装解法，每次处理一组独立输入。
    def equationsPossible(self, equations: list[str]) -> bool:  # @5
        n = len(equations)  # @6
        parent = [0] * (26)  # @7
        for i in range(0, 26):  # @8
            parent[i] = i  # @9
        for phase in range(0, 2):  # @11
            for i in range(0, n):  # @12
                e = equations[i]  # @13
                equal = e[1] == '='  # @14
                if equal == (phase == 0):  # @15
                    a = ord(e[0]) - ord('a')  # @16
                    b = ord(e[3]) - ord('a')  # @17
                    while parent[a] != a:  # @18
                        a = parent[a]  # @19
                    while parent[b] != b:  # @21
                        b = parent[b]  # @22
                    if equal:  # @24
                        parent[a] = b  # @25
                    else:  # @27
                        if a == b:  # @28
                            return False  # @29
        return True  # @35
# %%
def solve(data, s):
    a=data.words()
    data.check(len(a) >= 1 and len(a) <= 18,"约束条数无效。")
    for s0 in a:data.check(re.fullmatch("[a-z][!=]=[a-z]",s0),"约束格式不正确。")
    return s.equationsPossible(a)

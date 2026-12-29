class Solution:  # @4 封装本题解法。
    def simulate(self, ops):  # @5
        out = []  # @6
        cap = max(17, len(ops))  # @7
        table = []  # @8
        for i in range(cap):  # @9
            table.append([])  # @10
        for op in ops:  # @12
            key = op[1]  # @13
            chain = table[key % cap]  # @14
            pos = chain.index(key) if key in chain else -1  # @15
            if op[0] == 0:  # @16
                out.append(int(pos >= 0))  # @17
            if op[0] == 1 and pos < 0:  # @19
                chain.append(key)  # @20
            if op[0] == 2 and pos >= 0:  # @22
                chain.pop(pos)  # @23
        return out  # @26
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=48,"至多 48 项。")
    for p in a:
        data.check(len(p)==2 and 0<=p[0]<=2 and 0<=p[1]<=1000000,"操作或键无效。")
    return s.simulate(a)

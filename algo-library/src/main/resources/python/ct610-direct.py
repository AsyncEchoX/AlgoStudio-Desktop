class Solution:  # @4 封装本题解法。
    def simulate(self, ops):  # @5
        out = []  # @6
        present = bytearray(1000001)  # @7
        for op in ops:  # @8
            key = op[1]  # @9
            before = bool(present[key])  # @10
            if op[0] == 0:  # @11
                out.append(int(before))  # @12
            else:  # @13
                present[key] = op[0] == 1  # @14
        return out  # @17
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=48,"至多 48 项。")
    for p in a:
        data.check(len(p)==2 and 0<=p[0]<=2 and 0<=p[1]<=1000000,"操作或键无效。")
    return s.simulate(a)

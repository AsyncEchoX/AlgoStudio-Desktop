class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        out = []  # @6
        values = []  # @7
        sums = set()  # @8
        for op in ops:  # @9
            v = op[1]  # @10
            if op[0]==0:  # @11
                for x in values:  # @12
                    total = x+v  # @13
                    sums.add(total)  # @14
                values.append(v)  # @16
            else:  # @17
                ok = v in sums  # @18
                out.append(ok)  # @19
        return out  # @22
# %%
def solve(data,s):
    ops=data.grid()
    data.check(len(ops)<=24,"课堂至多 24 条指令。")
    for op in ops:
        data.check(len(op)==2 and op[0] in (0,1),"操作用 0 添加或 1 查询。")
        if op[0]==0:
            data.range(op[1],-100000,100000)
    return s.simulate(ops)

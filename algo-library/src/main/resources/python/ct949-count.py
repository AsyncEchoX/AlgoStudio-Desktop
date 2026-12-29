class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        out = []  # @6
        count = {}  # @7
        keys = []  # @8
        for op in ops:  # @9
            v = op[1]  # @10
            if op[0]==0:  # @11
                if v not in count:  # @12
                    keys.append(v)  # @13
                count[v] = count.get(v,0)+1  # @15
            else:  # @16
                ok = False  # @17
                for x in keys:  # @18
                    need = v-x  # @19
                    copies = count.get(need,0)  # @20
                    if copies>int(x==need):  # @21
                        ok = True  # @22
                        break  # @23
                out.append(ok)  # @26
        return out  # @29
# %%
def solve(data,s):
    ops=data.grid()
    data.check(len(ops)<=24,"课堂至多 24 条指令。")
    for op in ops:
        data.check(len(op)==2 and op[0] in (0,1),"操作用 0 添加或 1 查询。")
        if op[0]==0:
            data.range(op[1],-100000,100000)
    return s.simulate(ops)

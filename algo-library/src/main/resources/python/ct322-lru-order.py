class Solution:  # @4 把解法和辅助方法放在同一类中。
    def apply(self, capacity: int, ops: list[list[int]]) -> list[int]:  # @5
        order = []  # @6
        out = []  # @7
        for op in ops:  # @8
            i = 0  # @9
            while i < len(order) and order[i][0] != op[1]:  # @10
                i += 1  # @11
            hit = i < len(order)  # @13
            value = op[2]  # @14
            if op[0] == 0:  # @15
                value = order[i][1] if hit else -1  # @16
                out.append(value)  # @17
                if not hit:  # @18
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
            if hit:  # @20
                order.pop(i)  # @- 先取出旧位置，再把该键放到最近访问的一端。
            order.append([op[1], value])  # @21
            if len(order) > capacity:  # @22
                order.pop(0)  # @23
        return out  # @26
# %%
def solve(data, s):
    c = data.range(data.num(), 1, 12)
    ops = data.grid()
    data.check(len(ops) <= 40, '最多 40 条缓存操作')
    for r in ops:
        data.check(len(r) == 3 and (r[0] == 1 or r[0] == 0 and r[2] == 0), '写入用 1 k v，读取用 0 k 0')
    return s.apply(c, ops)

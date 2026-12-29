class Solution:  # @4 把解法和辅助方法放在同一类中。
    def apply(self, capacity: int, ops: list[list[int]]) -> list[int]:  # @5
        values = {}  # @6
        when = {}  # @7
        out = []  # @8
        for clock in range(len(ops)):  # @9
            key = ops[clock][1]  # @10
            hit = key in values  # @11
            if ops[clock][0] == 0:  # @12
                out.append(values.get(key) if hit else -1)  # @13
                if not hit:  # @14
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
            else:  # @15
                if not hit and len(values) == capacity:  # @16
                    victim, oldest = 0, (2**31 - 1)  # @17
                    for record in sorted(when.items()):  # @18
                        k = record[0]  # @19
                        stamp = record[1]  # @20
                        if stamp < oldest:  # @21
                            oldest = stamp  # @22
                            victim = k  # @23
                    values.pop(victim, None)  # @26
                    when.pop(victim, None)  # @27
                values[key] = ops[clock][2]  # @29
            when[key] = clock  # @31
        return out  # @33
# %%
def solve(data, s):
    c = data.range(data.num(), 1, 12)
    ops = data.grid()
    data.check(len(ops) <= 40, '最多 40 条缓存操作')
    for r in ops:
        data.check(len(r) == 3 and (r[0] == 1 or r[0] == 0 and r[2] == 0), '写入用 1 k v，读取用 0 k 0')
    return s.apply(c, ops)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[list[int]]) -> list[int]:  # @5
        capacity = max(17, len(ops))  # @6
        keys = []  # @7
        values = []  # @8
        for i in range(capacity):  # @9
            keys.append([])  # @10
            values.append([])  # @11
        ans = []  # @13
        for op in ops:  # @14
            key = op[1]  # @15
            bucket = key % capacity  # @16
            pos = -1  # @17
            for j in range(len(keys[bucket])):  # @18
                if keys[bucket][j] == key:  # @19
                    pos = j  # @20
                    break  # @21
            if op[0] == 0:  # @24
                ans.append(-1 if pos < 0 else values[bucket][pos])  # @25
            if op[0] == 1:  # @27
                if pos < 0:  # @28
                    keys[bucket].append(key)  # @29
                    values[bucket].append(op[2])  # @30
                else:  # @31
                    values[bucket][pos] = op[2]  # @32
            if op[0] == 2 and pos >= 0:  # @35
                keys[bucket].pop(pos)  # @36
                values[bucket].pop(pos)  # @37
        return ans  # @40
# %%
def solve(data, s):
    ops = data.grid()
    data.check(len(ops) <= 48, "操作最多 48 次。")
    for event in ops:
        data.check(len(event) == 3 and (0 <= event[0] and event[0] <= 2) and (0 <= event[1] and event[1] <= 1000000) and (0 <= event[2] and event[2] <= 1000000) and (event[0] == 1 or event[2] == 0), "请使用三列的合法操作，键和值均在 0 至一百万之间。")
    return s.simulate(ops)

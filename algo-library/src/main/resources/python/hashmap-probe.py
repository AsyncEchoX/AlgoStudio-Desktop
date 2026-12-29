class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[list[int]]) -> list[int]:  # @5
        cap = 2 * len(ops) + 1  # @6
        keys = [0] * cap  # @7
        values = [0] * cap  # @8
        keys[:] = [-1] * len(keys)  # @9
        ans = []  # @10
        for op in ops:  # @11
            key = op[1]  # @12
            pos = key % cap  # @13
            freeSlot = -1  # @14
            while keys[pos] != -1 and keys[pos] != key:  # @15
                if keys[pos] == -2 and freeSlot < 0:  # @16
                    freeSlot = pos  # @17
                pos = (pos + 1) % cap  # @19
            found = keys[pos] == key  # @21
            if op[0] == 0:  # @22
                ans.append(values[pos] if found else -1)  # @23
            if op[0] == 1:  # @25
                if not found and freeSlot >= 0:  # @26
                    pos = freeSlot  # @27
                keys[pos] = key  # @29
                values[pos] = op[2]  # @30
            if op[0] == 2 and found:  # @32
                keys[pos] = -2  # @33
        return ans  # @36
# %%
def solve(data, s):
    ops = data.grid()
    data.check(len(ops) <= 48, "操作最多 48 次。")
    for event in ops:
        data.check(len(event) == 3 and (0 <= event[0] and event[0] <= 2) and (0 <= event[1] and event[1] <= 1000000) and (0 <= event[2] and event[2] <= 1000000) and (event[0] == 1 or event[2] == 0), "请使用三列的合法操作，键和值均在 0 至一百万之间。")
    return s.simulate(ops)

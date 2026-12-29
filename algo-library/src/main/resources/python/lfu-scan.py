class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, cap: int, ops: list[list[int]]) -> list[int]:  # @5
        keys = []  # @6
        values = {}  # @7
        freq = {}  # @8
        stamp = {}  # @9
        ans = []  # @10
        for time in range(len(ops)):  # @11
            key = ops[time][1]  # @12
            if ops[time][0] == 0:  # @13
                ans.append(values.get(key, -1))  # @14
                if key not in values:  # @15
                    continue  # @16
            if cap == 0:  # @19
                continue  # @20
            if key not in values:  # @22
                if len(keys) == cap:  # @23
                    index = 0  # @24
                    for j in range(1, len(keys)):  # @25
                        x = keys[j]  # @26
                        y = keys[index]  # @27
                        if freq[x] < freq[y] or freq[x] == freq[y] and stamp[x] < stamp[y]:  # @28
                            index = j  # @29
                    lost = keys[index]  # @32
                    values.pop(lost, None)  # @33
                    freq.pop(lost, None)  # @34
                    stamp.pop(lost, None)  # @35
                    keys.pop(index)  # @36
                keys.append(key)  # @38
                freq[key] = 0  # @39
            if ops[time][0] == 1:  # @41
                values[key] = ops[time][2]  # @42
            stamp[key] = time  # @44
            freq[key] += 1  # @45
        return ans  # @47
# %%
def solve(data, s):
    cap = data.num()
    ops = data.grid()
    data.check(0 <= cap and cap <= 12, "cap 取值为 0 至 12。")
    data.check(len(ops) <= 40, "最多四十个操作。")
    for op in ops:
        data.check(len(op) == 3 and (0 <= op[0] and op[0] <= 1) and op[1] >= 0 and op[2] >= 0 and (op[0] != 0 or op[2] == 0), "每行输入 1 k v 或 0 k 0，键值为非负整数。")
    return s.simulate(cap, ops)

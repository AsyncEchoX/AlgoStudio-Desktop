class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[str]) -> list[str]:  # @5
        values = []  # @6
        ans = []  # @7
        for p in range(0, len(ops), 2):  # @8
            cmd = ops[p]  # @9
            x = int(ops[p + 1])  # @10
            if cmd == "getRandom":  # @11
                ans.append(str(values[x]))  # @12
                continue  # @13
            pos = -1  # @15
            for j in range(len(values)):  # @16
                if values[j] == x:  # @17
                    pos = j  # @18
                    break  # @19
            if cmd == "insert":  # @22
                if pos < 0:  # @23
                    values.append(x)  # @24
                ans.append("true" if pos < 0 else "false")  # @26
            else:  # @27
                if pos >= 0:  # @28
                    values[pos] = values[-1]  # @29
                    values.pop()  # @30
                ans.append("true" if pos >= 0 else "false")  # @32
        return ans  # @35
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) % 2 == 0 and len(ops) <= 80, "每项操作包括一个指令和一个整数，最多 40 次操作。")
    active = set()
    for pIn in range(0, len(ops), 2):
        nameIn = ops[pIn]
        vIn = data.integer(ops[pIn + 1])
        if nameIn == "insert":
            active.add(vIn)
        else:
            if nameIn == "remove":
                active.discard(vIn)
            else:
                data.check(nameIn == "getRandom" and (0 <= vIn and vIn < len(active)), "getRandom 后的签号必须是非空集合的有效下标。")
    return s.simulate(ops)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[str]) -> list[str]:  # @5
        values = []  # @6
        indexMap = {}  # @7
        ans = []  # @8
        for p in range(0, len(ops), 2):  # @9
            cmd = ops[p]  # @10
            x = int(ops[p + 1])  # @11
            if cmd == "getRandom":  # @12
                ans.append(str(values[x]))  # @13
                continue  # @14
            exists = x in indexMap  # @16
            if cmd == "insert":  # @17
                if not exists:  # @18
                    indexMap[x] = len(values)  # @19
                    values.append(x)  # @20
                ans.append("false" if exists else "true")  # @22
            else:  # @23
                if exists:  # @24
                    pos = indexMap[x]  # @25
                    last = values[-1]  # @26
                    values[pos] = last  # @27
                    indexMap[last] = pos  # @28
                    values.pop()  # @29
                    indexMap.pop(x, None)  # @30
                ans.append("true" if exists else "false")  # @32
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

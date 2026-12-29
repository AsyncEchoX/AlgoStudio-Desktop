class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[str]) -> list[str]:  # @5
        values = []  # @6
        stamps = []  # @7
        result = []  # @8
        for p in range(0, len(ops), 2):  # @9
            cmd = ops[p]  # @10
            x = int(ops[p + 1])  # @11
            if cmd == "getRandom":  # @12
                result.append(str(values[x]))  # @13
                continue  # @14
            latest = -1  # @16
            for i in range(len(values)):  # @17
                if values[i] == x and (latest < 0 or stamps[i] > stamps[latest]):  # @18
                    latest = i  # @19
            if cmd == "insert":  # @22
                values.append(x)  # @23
                stamps.append(p)  # @24
                result.append("true" if latest < 0 else "false")  # @25
            else:  # @26
                if latest >= 0:  # @27
                    values[latest] = values[-1]  # @28
                    stamps[latest] = stamps[-1]  # @29
                    values.pop()  # @30
                    stamps.pop()  # @31
                result.append("true" if latest >= 0 else "false")  # @33
        return result  # @36
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) % 2 == 0 and len(ops) <= 72, "每次请给指令和一个整数，至多 36 次。")
    freqIn = {}
    sizeIn = 0
    for pIn in range(0, len(ops), 2):
        cmdIn = ops[pIn]
        valIn = data.integer(ops[pIn + 1])
        if cmdIn == "insert":
            freqIn[valIn] = freqIn.get(valIn, 0) + 1
            sizeIn += 1
        else:
            if cmdIn == "remove":
                if freqIn.get(valIn, 0) > 0:
                    freqIn[valIn] -= 1
                    sizeIn -= 1
            else:
                data.check(cmdIn == "getRandom" and (0 <= valIn and valIn < sizeIn), "查询时请给出当前有效的抽样下标。")
    return s.simulate(ops)

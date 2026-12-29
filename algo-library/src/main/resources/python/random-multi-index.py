class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[str]) -> list[str]:  # @5
        positions = {}  # @6
        values = []  # @7
        offsets = []  # @8
        result = []  # @9
        for p in range(0, len(ops), 2):  # @10
            cmd = ops[p]  # @11
            x = int(ops[p + 1])  # @12
            if cmd == "getRandom":  # @13
                result.append(str(values[x]))  # @14
                continue  # @15
            exists = x in positions  # @17
            if cmd == "insert":  # @18
                if not exists:  # @19
                    positions[x] = []  # @20
                offsets.append(len(positions[x]))  # @22
                positions[x].append(len(values))  # @23
                values.append(x)  # @24
                result.append("false" if exists else "true")  # @25
            else:  # @26
                if exists:  # @27
                    hole = positions[x][-1]  # @28
                    positions[x].pop()  # @29
                    if hole != len(values) - 1:  # @30
                        moved = values[-1]  # @31
                        slot = offsets[-1]  # @32
                        values[hole] = moved  # @33
                        offsets[hole] = slot  # @34
                        positions[moved][slot] = hole  # @35
                    values.pop()  # @37
                    offsets.pop()  # @38
                    if len(positions[x]) == 0:  # @39
                        positions.pop(x, None)  # @40
                result.append("true" if exists else "false")  # @43
        return result  # @46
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

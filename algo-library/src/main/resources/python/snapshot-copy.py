class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def snapshotArray(self, length: int, ops: list[str]) -> list[int]:  # @5
        current = [0] * length  # @6
        history = []  # @7
        result = []  # @8
        p = 0  # @9
        while p < len(ops):  # @10
            if ops[p] == "snap":  # @11
                result.append(len(history))  # @12
                history.append(current.copy())  # @13
                p += 1  # @14
            else:  # @15
                index = int(ops[p + 1])  # @16
                arg = int(ops[p + 2])  # @17
                if ops[p] == "set":  # @18
                    current[index] = arg  # @19
                else:  # @20
                    result.append(history[arg][index])  # @21
                p += 3  # @23
        return result  # @26
# %%
def solve(data, s):
    length = data.num()
    ops = data.words()
    data.check(1 <= length and length <= 24, "length 取值为 1 至 24。")
    data.check(len(ops) <= 84, "一行最多 84 项指令及参数。")
    pIn = 0
    snapsIn = 0
    while pIn < len(ops):
        cmdIn = ops[pIn]
        if cmdIn == "snap":
            snapsIn += 1
            pIn += 1
        else:
            data.check((cmdIn == "set" or cmdIn == "get") and pIn + 2 < len(ops), "set、get 后都需要两个参数。")
            idxIn = data.integer(ops[pIn + 1])
            valIn = data.integer(ops[pIn + 2])
            data.check(0 <= idxIn and idxIn < length, "下标超出数组范围。")
            data.check(cmdIn == "set" or 0 <= valIn and valIn < snapsIn, "请查询已经保存的快照。")
            pIn += 3
    return s.snapshotArray(length, ops)

class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def snapshotArray(self, length: int, ops: list[str]) -> list[int]:  # @5
        versions = []  # @6
        values = []  # @7
        for i in range(length):  # @8
            versions.append([])  # @9
            values.append([])  # @10
        version = 0  # @12
        p = 0  # @13
        result = []  # @14
        while p < len(ops):  # @15
            if ops[p] == "snap":  # @16
                result.append(version)  # @17
                version += 1  # @18
                p += 1  # @19
                continue  # @20
            index = int(ops[p + 1])  # @22
            arg = int(ops[p + 2])  # @23
            size = len(versions[index])  # @24
            if ops[p] == "set":  # @25
                if size > 0 and versions[index][size - 1] == version:  # @26
                    values[index][size - 1] = arg  # @27
                else:  # @28
                    versions[index].append(version)  # @29
                    values[index].append(arg)  # @30
            else:  # @32
                left = 0  # @33
                right = size  # @34
                while left < right:  # @35
                    mid = (left + right) // 2  # @36
                    if versions[index][mid] <= arg:  # @37
                        left = mid + 1  # @38
                    else:  # @39
                        right = mid  # @40
                value = 0 if left == 0 else values[index][left - 1]  # @43
                result.append(value)  # @44
            p += 3  # @46
        return result  # @48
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

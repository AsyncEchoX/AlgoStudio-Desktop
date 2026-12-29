class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, cap: int, ops: list[list[int]]) -> list[int]:  # @5
        values = {}  # @6
        freq = {}  # @7
        prev = {}  # @8
        nxt = {}  # @9
        first = {}  # @10
        last = {}  # @11
        low = 0  # @12
        ans = []  # @13
        for op in ops:  # @14
            key = op[1]  # @15
            exists = key in values  # @16
            if op[0] == 0:  # @17
                ans.append(values.get(key, -1))  # @18
                if not exists:  # @19
                    continue  # @20
            if cap == 0:  # @23
                continue  # @24
            target = 1  # @26
            if exists:  # @27
                old = freq[key]  # @28
                self.unlink(key, old, prev, nxt, first, last)  # @29
                target = old + 1  # @30
                if old == low and old not in first:  # @31
                    low = target  # @32
            else:  # @34
                if len(values) == cap:  # @35
                    lost = first[low]  # @36
                    self.unlink(lost, low, prev, nxt, first, last)  # @37
                    values.pop(lost, None)  # @38
                    freq.pop(lost, None)  # @39
                low = 1  # @41
            if op[0] == 1:  # @43
                values[key] = op[2]  # @44
            freq[key] = target  # @46
            tail = last.get(target, -1)  # @47
            prev[key] = tail  # @48
            nxt[key] = -1  # @49
            if tail == -1:  # @50
                first[target] = key  # @51
            else:  # @52
                nxt[tail] = key  # @53
            last[target] = key  # @55
        return ans  # @57

    def unlink(self, key: int, level: int, prev: dict[int, int], nxt: dict[int, int], first: dict[int, int], last: dict[int, int]) -> None:  # @60
        a = prev[key]  # @61
        b = nxt[key]  # @62
        if a == -1:  # @63
            first[level] = b  # @64
        else:  # @65
            nxt[a] = b  # @66
        if b == -1:  # @68
            last[level] = a  # @69
        else:  # @70
            prev[b] = a  # @71
        if first[level] == -1:  # @73
            first.pop(level, None)  # @74
            last.pop(level, None)  # @75
        prev.pop(key, None)  # @77
        nxt.pop(key, None)  # @78
        return  # @79
# %%
def solve(data, s):
    cap = data.num()
    ops = data.grid()
    data.check(0 <= cap and cap <= 12, "cap 取值为 0 至 12。")
    data.check(len(ops) <= 40, "最多四十个操作。")
    for op in ops:
        data.check(len(op) == 3 and (0 <= op[0] and op[0] <= 1) and op[1] >= 0 and op[2] >= 0 and (op[0] != 0 or op[2] == 0), "每行输入 1 k v 或 0 k 0，键值为非负整数。")
    return s.simulate(cap, ops)

class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.buckets = [None] * 5  # @11
        self.size = 0  # @12

    class Node:  # @5
        def __init__(self, k: int, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @7
            self.key = k  # @8
            self.value = v  # @- 把右侧计算结果保存到 self.value。

    def edit(self, initial: list[int], ops: list[list[str]]) -> list[list[int]]:  # @14
        if len(initial) % 2 != 0 or len(initial) > 128:  # @15
            raise ValueError('初始数据应为至多 64 对键值')  # @- 输入校验未通过，初始数据应为至多 64 对键值。
        self.size = 0  # @16
        for b in range(len(self.buckets)):  # @17
            self.buckets[b] = Solution.Node(0, 0)  # @18
        for i in range(0, len(initial), 2):  # @20
            self.apply('put', initial[i], initial[i + 1])  # @21
        for i in range(len(ops)):  # @23
            op = ops[i]  # @24
            cmd = op[0]  # @25
            put = cmd == 'put'  # @26
            if not put and not cmd == 'get' and not cmd == 'remove':  # @27
                raise ValueError('仅支持 put、get、remove')  # @- 输入校验未通过，仅支持 put、get、remove。
            if len(op) != (3 if put else 2):  # @28
                raise ValueError('请检查键和值的个数')  # @- 输入校验未通过，请检查键和值的个数。
            key = int(op[1])  # @29
            value = int(op[2]) if put else 0  # @30
            result = self.apply(cmd, key, value)  # @31
        rows = []  # @33
        for head in self.buckets:  # @34
            p = head.next  # @- 把右侧计算结果保存到 p。
            while p is not None:  # @35
                rows.append([p.key, p.value])  # @36
                p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        rows.sort(key=lambda row: row[0])  # @39
        return rows  # @40

    def apply(self, cmd: str, key: int, value: int) -> int:  # @43
        b = key % len(self.buckets)  # @44
        prev = self.buckets[b]  # @45
        p = prev.next  # @46
        while p is not None:  # @47
            if p.key == key:  # @48
                break  # @- 结束当前循环，转到循环之后。
            prev = p  # @49
            p = prev.next  # @50
        if cmd == 'put':  # @52
            if p is None:  # @53
                if self.size >= 64:  # @54
                    raise ValueError('同时最多保留 64 个不同的键')  # @- 输入校验未通过，同时最多保留 64 个不同的键。
                p = Solution.Node(key, value)  # @55
                prev.next = p  # @56
                self.size += 1  # @57
            else:  # @58
                p.value = value  # @59
            return value  # @61
        if p is None:  # @63
            return None  # @64
        old = p.value  # @66
        if cmd == 'remove':  # @67
            prev.next = p.next  # @68
            self.size -= 1  # @69
        return old  # @71
# %%
def solve(data, s):
    first = data.line().strip()
    initial = [] if first == '-' else data.numbers(first)
    return s.edit(initial, data.operations())

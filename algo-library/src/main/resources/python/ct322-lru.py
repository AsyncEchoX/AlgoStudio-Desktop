class Solution:  # @4 把解法和辅助方法放在同一类中。
    class LRUCache:  # @5
        def __init__(self, capacity: int):  # @10
            self.index = {}  # @7
            self.head = Solution.Node(0, 0)  # @8
            self.tail = Solution.Node(0, 0)  # @- 把右侧计算结果保存到 self.tail。
            self.capacity = capacity  # @11
            self.head.next = self.tail  # @12
            self.tail.prev = self.head  # @13

        def unlink(self, p) -> None:  # @16
            p.prev.next = p.next  # @17
            p.next.prev = p.prev  # @18

        def prepend(self, p) -> None:  # @21
            p.prev = self.head  # @22
            p.next = self.head.next  # @23
            p.next.prev = p  # @24
            self.head.next = p  # @25

        def get(self, key: int) -> int:  # @28
            p = self.index.get(key)  # @29
            if p is None:  # @30
                return -1  # @31
            self.unlink(p)  # @33
            self.prepend(p)  # @34
            return p.value  # @35

        def put(self, key: int, value: int) -> None:  # @38
            p = self.index.get(key)  # @39
            if p is not None:  # @40
                self.unlink(p)  # @41
                p.value = value  # @42
            else:  # @43
                p = Solution.Node(key, value)  # @44
                self.index[key] = p  # @45
            self.prepend(p)  # @47
            if len(self.index) > self.capacity:  # @48
                oldest = self.tail.prev  # @49
                self.unlink(oldest)  # @50
                self.index.pop(oldest.key, None)  # @51

    class Node:  # @57
        def __init__(self, key: int, value: int):  # @- 初始化当前实例的独立状态。
            self.prev = None  # @59
            self.next = None  # @- 新节点暂时没有后继，接入链表时再设置 next。
            self.key = key  # @60
            self.value = value  # @- 把右侧计算结果保存到 self.value。

    def apply(self, capacity: int, ops: list[list[int]]) -> list[int]:  # @63
        cache = Solution.LRUCache(capacity)  # @64
        out = []  # @65
        for op in ops:  # @66
            if op[0] == 1:  # @67
                cache.put(op[1], op[2])  # @- 写入键值对并更新最近使用的顺序，超出容量时淘汰最久未访问的键。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                out.append(cache.get(op[1]))  # @68
        return out  # @70
# %%
def solve(data, s):
    c = data.range(data.num(), 1, 12)
    ops = data.grid()
    data.check(len(ops) <= 40, '最多 40 条缓存操作')
    for r in ops:
        data.check(len(r) == 3 and (r[0] == 1 or r[0] == 0 and r[2] == 0), '写入用 1 k v，读取用 0 k 0')
    return s.apply(c, ops)

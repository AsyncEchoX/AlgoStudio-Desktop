class Solution:  # @4 把解法和辅助方法放在同一类中。
    def copyRandomList(self, head):  # @5
        copies = {}  # @6
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @7
            copies[p] = Solution.Node(p.val)  # @8
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @10
            q = copies.get(p)  # @11
            q.next = copies.get(p.next)  # @12
            q.random = copies.get(p.random)  # @13
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return copies.get(head)  # @15 原头为空则返回 None

    class Node:  # @18
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @20
            self.random = None  # @- 把右侧计算结果保存到 self.random。
            self.val = val  # @21

    def create(self, values: list[int], random: list[int]):  # @24
        a = [None] * len(values)  # @25
        for i in range(len(a)):  # @26
            a[i] = Solution.Node(values[i])  # @- 把右侧计算结果保存到 a[i]。
        for i in range(len(a)):  # @27
            if i + 1 < len(a):  # @28
                a[i].next = a[i + 1]  # @- 把右侧计算结果保存到 a[i].next。
            if random[i] >= 0:  # @29
                a[i].random = a[random[i]]  # @- 把右侧计算结果保存到 a[i].random。
        return None if len(a) == 0 else a[0]  # @31

    def encode(self, head) -> list[list[int]]:  # @34
        pos = {}  # @35
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @36
            pos[p] = len(pos)  # @- 把右侧计算结果保存到 pos[p]。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        rows = []  # @37
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @38
            rows.append([p.val, -1 if p.random is None else pos.get(p.random)])  # @39
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return rows  # @41
# %%
def solve(data, s):
    a = data.ints()
    r = data.ints()
    data.check(len(a) == len(r) and len(a) <= 24, '两行需等长，且最多 24 项')
    for x in r:
        data.range(x, -1, len(a) - 1)
    return s.encode(s.copyRandomList(s.create(a, r)))

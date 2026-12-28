class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortList(self, head):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        n = 0  # @8
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @9
            n += 1  # @10
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        size = 1  # @- 把右侧计算结果保存到 size。
        while size < n:  # @12
            rest, tail = dummy.next, dummy  # @13
            while rest is not None:  # @14
                a = rest  # @15
                b = self.cut(a, size)  # @16
                rest = self.cut(b, size)  # @17
                while a is not None or b is not None:  # @18
                    if b is None or a is not None and a.val <= b.val:  # @19
                        tail.next = a  # @20
                        a = a.next  # @21
                    else:  # @22
                        tail.next = b  # @23
                        b = b.next  # @24
                    tail = tail.next  # @26
                tail.next = rest  # @28
            size *= 2  # @- 下一轮每段链表的目标长度加倍。
        return dummy.next  # @31

    def cut(self, p, count: int):  # @34
        if p is None:  # @35
            return None  # @36
        i = 1  # @- 跳过下标 0，从下一项开始检查。
        while i < count and p.next is not None:  # @38
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
            i += 1  # @- 更新 i，供下一步使用。
        next = p.next  # @39
        p.next = None  # @40
        return next  # @41

    class ListNode:  # @44
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @46 指向后继，末尾是 None
            self.val = val  # @47

    def list(self, a: list[int]):  # @50
        head = None  # @51
        for i in range(len(a) - 1, -1, -1):  # @52
            p = Solution.ListNode(a[i])  # @53
            p.next = head  # @54
            head = p  # @55
        return head  # @57

    def values(self, head) -> list[int]:  # @60
        out = []  # @61
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @62
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @63
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.values(s.sortList(s.list(a)))

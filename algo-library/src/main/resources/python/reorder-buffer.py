class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reorderList(self, head) -> None:  # @5
        nodes = []  # @6
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @7
            nodes.append(p)  # @8
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        l, r = 0, len(nodes) - 1  # @10
        tail = None  # @11
        front = True  # @12
        while l <= r:  # @13
            p = nodes[l if front else r]  # @14
            if front:  # @- 判断 front，成立时执行下方缩进语句。
                l += 1  # @- 更新 l，供下一步使用。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                r -= 1  # @- 更新 r，供下一步使用。
            p.next = None  # @15
            if tail is not None:  # @16
                tail.next = p  # @- 把右侧计算结果保存到 tail.next。
            tail = p  # @17
            front = not front  # @18
        return  # @20

    class ListNode:  # @23
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @25
            self.val = v  # @26 初始后继为 None

    def list(self, values: list[int]):  # @29
        head = None  # @30
        for i in range(len(values) - 1, -1, -1):  # @31
            node = Solution.ListNode(values[i])  # @32
            node.next = head  # @33
            head = node  # @34
        return head  # @36 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @39
        ans = []  # @40
        while head is not None:  # @41 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @42
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '最多演示 48 个节点')
    head = s.list(a)
    s.reorderList(head)
    return s.values(head)

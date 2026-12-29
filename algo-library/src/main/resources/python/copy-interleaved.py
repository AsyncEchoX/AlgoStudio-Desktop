class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class Node:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
            self.random = None  # @- 另一个方向也从空连接开始。
    def copyRandomList(self, head: Node | None) -> Node | None:  # @10
        if head is None:  # @11
            return None  # @12
        cur = head  # @14
        while cur is not None:  # @15
            twin = Solution.Node(cur.val)  # @16
            twin.next = cur.next  # @17
            cur.next = twin  # @18
            cur = twin.next  # @19
        cur = head  # @21
        while cur is not None:  # @22
            if cur.random is not None:  # @23
                cur.next.random = cur.random.next  # @24
            cur = cur.next.next  # @26
        result = head.next  # @28
        cur = head  # @29
        while cur is not None:  # @30
            twin = cur.next  # @31
            cur.next = twin.next  # @32
            if cur.next is not None:  # @33
                twin.next = cur.next.next  # @34
            cur = cur.next  # @36
        return result  # @38
# %%
def solve(data, s):
    vals, targets = data.ints(), data.ints()
    data.check(len(vals) <= 24 and len(vals) == len(targets), "两行长度需相同且不超过 24 项。")
    nodes = [Solution.Node(value) for value in vals]
    for k, node in enumerate(nodes):
        if k+1 < len(nodes):
            node.next = nodes[k+1]
        dest = data.range(targets[k], -1, len(nodes)-1)
        if dest >= 0:
            node.random = nodes[dest]
    head = nodes[0] if nodes else None
    clone = s.copyRandomList(head)
    pos = {}
    p = clone
    while p:
        pos[p] = len(pos)
        p = p.next
    return [[p.val, pos.get(p.random, -1)] for p in pos]

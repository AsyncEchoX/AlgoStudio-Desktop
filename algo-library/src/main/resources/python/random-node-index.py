class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def getRandom(self, head: ListNode | None, draws: list[int]) -> int:  # @10
        values = []  # @11
        cur = head  # @12
        while cur is not None:  # @13
            values.append(cur.val)  # @14
            cur = cur.next  # @15
        index = len(draws) - 1  # @17
        while draws[index] != 0:  # @18
            index -= 1  # @19
        return values[index]  # @21
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    draws = data.ints()
    data.check(1 <= len(draws) and len(draws) <= 48, "抽签次数应在 1 至 48 之间。")
    scanIn = head
    for pIn in range(len(draws)):
        data.check(scanIn is not None and (0 <= draws[pIn] and draws[pIn] <= pIn), "第 i 个签号从 0 到 i−1，且签数应与链表长度一致。")
        scanIn = scanIn.next
    data.check(scanIn is None, "请给每个节点一个签号。")
    return s.getRandom(head, draws)

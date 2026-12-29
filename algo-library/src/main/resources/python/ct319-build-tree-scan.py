class Solution:  # @4 把解法和辅助方法放在同一类中。
    def buildTree(self, pre: list[int], order: list[int]):  # @5
        n = len(pre)  # @6
        root = self.build(pre, order, 0, 0, n)  # @7
        return root  # @8

    def build(self, pre: list[int], order: list[int], begin: int, lo: int, hi: int):  # @10
        if lo == hi:  # @11
            return None  # @12
        mid = lo  # @14
        while mid < hi and order[mid] != pre[begin]:  # @15
            mid += 1  # @16
        if mid == hi:  # @18
            raise ValueError('两行遍历不一致')  # @19
        root = Solution.TreeNode(pre[begin])  # @21
        a = self.build(pre, order, begin + 1, lo, mid)  # @22
        root.left = a  # @23
        b = self.build(pre, order, begin + 1 + mid - lo, mid + 1, hi)  # @24
        root.right = b  # @25
        return root  # @26

    class TreeNode:  # @29
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @31 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @32

    def encode(self, root) -> list[int]:  # @36
        values = []  # @37
        q = []  # @38 此处允许保存 None
        q.append(root)  # @39
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(q):  # @40
            p = q[i]  # @41
            values.append(None if p is None else p.val)  # @42
            if p is not None:  # @43
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @- 更新 i，供下一步使用。
        while values and values[-1] is None:  # @45
            values.pop()  # @- 删除末尾元素。
        return values  # @46
# %%
def solve(data, s):
    pre = data.ints()
    order = data.ints()
    data.check(len(pre) <= 31 and len(pre) == len(order) and len(set(order)) == len(order), '遍历必须等长、节点互异且不超过 31 个')
    return s.encode(s.buildTree(pre, order))

from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxPathSum(self, root) -> int:  # @5
        return self.maximum(root)  # @6

    def maximum(self, root) -> int:  # @8 从整棵树中找最大路径和，允许最优路径不经过根。
        order = []  # @9
        st = deque()  # @10
        st.append(root)  # @11
        while st:  # @12
            p = st.pop()  # @13
            order.append(p)  # @14
            if p.left is not None:  # @15
                st.append(p.left)  # @- 将新元素追加到 st 末尾。
            if p.right is not None:  # @16
                st.append(p.right)  # @- 将新元素追加到 st 末尾。
        gain = {}  # @18
        best = (-2**63)  # @19
        for i in range(len(order) - 1, -1, -1):  # @20
            p = order[i]  # @21
            a = max(0, gain.get(p.left, 0))  # @22
            b = max(0, gain.get(p.right, 0))  # @23
            best = max(best, a + b + p.val)  # @24
            arm = p.val + max(a, b)  # @25
            gain[p] = arm  # @26
        return best  # @28

    class TreeNode:  # @31
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @33 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @34

    def tree(self, a: list[str]):  # @37
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @38
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @39
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @40
        q = deque()  # @41
        q.append(root)  # @42
        i = 1  # @43
        while i < len(a):  # @44
            if not q:  # @45
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @46
            if not a[i] == 'null':  # @47
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @48
            if i < len(a) and not a[i] == 'null':  # @49
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @50
        return root  # @52
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    root = s.tree(a)
    data.check(root is not None, '最大路径和需要至少一个节点')
    return s.maximum(root)

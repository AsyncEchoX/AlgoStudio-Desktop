from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.best = 0  # @5

    def maxPathSum(self, root) -> int:  # @7
        return self.maximum(root)  # @8

    def maximum(self, root) -> int:  # @11 使用 ACM 演示允许的完整路径和范围。
        self.best = (-2**63)  # @12
        self.gain(root)  # @13
        return self.best  # @14

    def gain(self, p) -> int:  # @17
        if p is None:  # @18
            return 0  # @19
        left = max(0, self.gain(p.left))  # @21
        right = max(0, self.gain(p.right))  # @22
        through = p.val + left + right  # @23
        self.best = max(self.best, through)  # @24
        up = p.val + max(left, right)  # @25
        return up  # @26

    class TreeNode:  # @29
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @31 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @32

    def tree(self, a: list[str]):  # @35
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @36
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @37
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @38
        q = deque()  # @39
        q.append(root)  # @40
        i = 1  # @41
        while i < len(a):  # @42
            if not q:  # @43
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @44
            if not a[i] == 'null':  # @45
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @46
            if i < len(a) and not a[i] == 'null':  # @47
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @48
        return root  # @50
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    root = s.tree(a)
    data.check(root is not None, '最大路径和需要至少一个节点')
    return s.maximum(root)

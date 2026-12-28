from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def hasPathSum(self, root, targetSum: int) -> bool:  # @5
        ok = self.walk(root, targetSum)  # @6
        return ok  # @7

    def walk(self, p, need: int) -> bool:  # @10
        if p is None:  # @11
            return False  # @12
        rest = need - p.val  # @14
        if p.left is None and p.right is None:  # @15
            return rest == 0  # @16
        ok = self.walk(p.left, rest) or self.walk(p.right, rest)  # @18
        return ok  # @19

    class TreeNode:  # @22
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @24 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @25

    def tree(self, a: list[str]):  # @28
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @29
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @30
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @31
        q = deque()  # @32
        q.append(root)  # @33
        i = 1  # @34
        while i < len(a):  # @35
            if not q:  # @36
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @37
            if not a[i] == 'null':  # @38
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @39
            if i < len(a) and not a[i] == 'null':  # @40
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @41
        return root  # @43
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    target = data.num()
    return s.hasPathSum(s.tree(a), target)

from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def hasPathSum(self, root, target: int) -> bool:  # @5
        nodesToVisit = deque()  # @6
        values = deque()  # @7
        if root is not None:  # @8
            nodesToVisit.append(root)  # @9
            values.append(root.val)  # @10
        while nodesToVisit:  # @12
            p = nodesToVisit.popleft()  # @13
            value = values.popleft()  # @14
            if p.left is None and p.right is None and value == target:  # @15
                return True  # @16
            if p.left is not None:  # @18
                nodesToVisit.append(p.left)  # @19
                values.append(value + p.left.val)  # @20
            if p.right is not None:  # @22
                nodesToVisit.append(p.right)  # @23
                values.append(value + p.right.val)  # @24
        return False  # @27

    class TreeNode:  # @30
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @32 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @33

    def tree(self, a: list[str]):  # @36
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @37
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @38
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @39
        q = deque()  # @40
        q.append(root)  # @41
        i = 1  # @42
        while i < len(a):  # @43
            if not q:  # @44
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @45
            if not a[i] == 'null':  # @46
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @47
            if i < len(a) and not a[i] == 'null':  # @48
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @49
        return root  # @51
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    target = data.num()
    return s.hasPathSum(s.tree(a), target)

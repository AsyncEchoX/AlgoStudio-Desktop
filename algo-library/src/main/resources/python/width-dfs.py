from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def widthOfBinaryTree(self, root) -> int:  # @5
        first = []  # @6
        best = self.width(root, 0, 0, first)  # @7
        return best  # @8

    def width(self, p, depth: int, pos: int, first: list[int]) -> int:  # @10
        if p is None:  # @11
            return 0  # @12
        if depth == len(first):  # @14
            first.append(pos)  # @15
        offset = pos - first[depth]  # @17
        a = self.width(p.left, depth + 1, 2 * offset, first)  # @18
        b = self.width(p.right, depth + 1, 2 * offset + 1, first)  # @19
        best = max(offset + 1, max(a, b))  # @20
        return best  # @21

    class TreeNode:  # @24
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @26 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @27

    def tree(self, a: list[str]):  # @30
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @31
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @32
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @33
        q = deque()  # @34
        q.append(root)  # @35
        i = 1  # @36
        while i < len(a):  # @37
            if not q:  # @38
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @39
            if not a[i] == 'null':  # @40
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @41
            if i < len(a) and not a[i] == 'null':  # @42
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @43
        return root  # @45
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.widthOfBinaryTree(s.tree(a))

from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxDepth(self, root) -> int:  # @5
        answer = self.depth(root)  # @6
        return answer  # @7

    def depth(self, p) -> int:  # @10
        if p is None:  # @11
            return 0  # @12
        left = self.depth(p.left)  # @14
        right = self.depth(p.right)  # @15
        d = 1 + max(left, right)  # @16
        return d  # @17

    class TreeNode:  # @20
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @22 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @23

    def tree(self, a: list[str]):  # @26
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @27
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @28
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @29
        q = deque()  # @30
        q.append(root)  # @31
        i = 1  # @32
        while i < len(a):  # @33
            if not q:  # @34
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @35
            if not a[i] == 'null':  # @36
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @37
            if i < len(a) and not a[i] == 'null':  # @38
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @39
        return root  # @41
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.maxDepth(s.tree(a))

from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def kthSmallest(self, root, k: int) -> int:  # @5
        stack = deque()  # @6
        p = root  # @7
        while p is not None or stack:  # @8
            while p is not None:  # @9
                stack.append(p)  # @10
                p = p.left  # @11
            p = stack.pop()  # @13
            k -= 1  # @14
            if k == 0:  # @15
                return p.val  # @16
            p = p.right  # @18
        raise ValueError('名次超过节点数量')  # @20

    class TreeNode:  # @23
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @25 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @26

    def tree(self, a: list[str]):  # @29
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @30
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @31
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @32
        q = deque()  # @33
        q.append(root)  # @34
        i = 1  # @35
        while i < len(a):  # @36
            if not q:  # @37
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @38
            if not a[i] == 'null':  # @39
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @40
            if i < len(a) and not a[i] == 'null':  # @41
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @42
        return root  # @44

    def sizeOfBST(self, p, low: int, high: int) -> int:  # @47
        if p is None:  # @48
            return 0  # @- 返回当前调用的结果 0。
        if p.val <= low or p.val >= high:  # @49
            raise ValueError('请给出无重复键的二叉搜索树')  # @- 输入校验未通过，请给出无重复键的二叉搜索树。
        return 1 + self.sizeOfBST(p.left, low, p.val) + self.sizeOfBST(p.right, p.val, high)  # @50
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    root = s.tree(a)
    n = s.sizeOfBST(root, (-2**63), (2**63 - 1))
    data.check(n > 0, '搜索树不能为空')
    return s.kthSmallest(root, data.range(data.num(), 1, n))

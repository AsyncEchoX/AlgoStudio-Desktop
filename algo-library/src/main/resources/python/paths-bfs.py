from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def pathSum(self, root, target: int) -> list[list[int]]:  # @5
        ans = []  # @6
        q = deque()  # @7
        paths = deque()  # @8
        sums = deque()  # @9
        if root is not None:  # @10
            q.append(root)  # @11
            paths.append([])  # @12
            sums.append(0)  # @13
        while q:  # @15
            p = q.popleft()  # @16
            path = paths.popleft()  # @17
            subtotal = sums.popleft() + p.val  # @18
            path.append(p.val)  # @19
            if p.left is None and p.right is None and subtotal == target:  # @20
                ans.append(path)  # @21
            if p.left is not None:  # @23
                q.append(p.left)  # @24
                paths.append(list(path))  # @25
                sums.append(subtotal)  # @26
            if p.right is not None:  # @28
                q.append(p.right)  # @29
                paths.append(list(path))  # @30
                sums.append(subtotal)  # @31
        return ans  # @34

    class TreeNode:  # @37
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @39 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @40

    def tree(self, a: list[str]):  # @43
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @44
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @45
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @46
        q = deque()  # @47
        q.append(root)  # @48
        i = 1  # @49
        while i < len(a):  # @50
            if not q:  # @51
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @52
            if not a[i] == 'null':  # @53
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @54
            if i < len(a) and not a[i] == 'null':  # @55
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @56
        return root  # @58
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.pathSum(s.tree(a), data.num())

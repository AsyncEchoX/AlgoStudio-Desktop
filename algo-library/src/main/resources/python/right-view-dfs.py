from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rightSideView(self, root) -> list[int]:  # @5
        ans = []  # @6
        self.visit(root, 0, ans)  # @7
        return ans  # @8

    def visit(self, p, depth: int, ans: list[int]) -> None:  # @10
        if p is None:  # @11
            return  # @- 当前分支处理完毕，结束本次调用。
        if len(ans) == depth:  # @12
            ans.append(p.val)  # @13
        self.visit(p.right, depth + 1, ans)  # @15
        self.visit(p.left, depth + 1, ans)  # @16

    class TreeNode:  # @19
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @21 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @22

    def tree(self, a: list[str]):  # @25
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @26
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @27
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @28
        q = deque()  # @29
        q.append(root)  # @30
        i = 1  # @31
        while i < len(a):  # @32
            if not q:  # @33
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @34
            if not a[i] == 'null':  # @35
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @36
            if i < len(a) and not a[i] == 'null':  # @37
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @38
        return root  # @40
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.rightSideView(s.tree(a))

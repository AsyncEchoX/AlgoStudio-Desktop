from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isBalanced(self, root) -> bool:  # @5
        ok = True  # @6
        st = deque()  # @7
        if root is not None:  # @8
            st.append(root)  # @9
        while st:  # @11
            p = st.pop()  # @12
            left = self.height(p.left)  # @13
            right = self.height(p.right)  # @14
            if abs(left - right) > 1:  # @15
                ok = False  # @16
            if p.right is not None:  # @18
                st.append(p.right)  # @19
            if p.left is not None:  # @21
                st.append(p.left)  # @22
        return ok  # @25

    def height(self, p) -> int:  # @27
        if p is None:  # @28
            return 0  # @29
        a = self.height(p.left)  # @31
        b = self.height(p.right)  # @32
        return 1 + max(a, b)  # @33

    class TreeNode:  # @36
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @38 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @39

    def tree(self, a: list[str]):  # @42
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @43
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @44
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @45
        q = deque()  # @46
        q.append(root)  # @47
        i = 1  # @48
        while i < len(a):  # @49
            if not q:  # @50
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @51
            if not a[i] == 'null':  # @52
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @53
            if i < len(a) and not a[i] == 'null':  # @54
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @55
        return root  # @57
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.isBalanced(s.tree(a))

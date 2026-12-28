from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def diameterOfBinaryTree(self, root) -> int:  # @5
        best = 0  # @6
        st = deque()  # @7
        if root is not None:  # @8
            st.append(root)  # @9
        while st:  # @11
            p = st.pop()  # @12
            left = self.height(p.left)  # @13
            right = self.height(p.right)  # @14
            best = max(best, left + right)  # @15
            if p.right is not None:  # @16
                st.append(p.right)  # @17
            if p.left is not None:  # @19
                st.append(p.left)  # @20
        return best  # @23

    def height(self, p) -> int:  # @25
        if p is None:  # @26
            return 0  # @27
        a = self.height(p.left)  # @29
        b = self.height(p.right)  # @30
        return 1 + max(a, b)  # @31

    class TreeNode:  # @34
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @36 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @37

    def tree(self, a: list[str]):  # @40
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @41
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @42
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @43
        q = deque()  # @44
        q.append(root)  # @45
        i = 1  # @46
        while i < len(a):  # @47
            if not q:  # @48
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @49
            if not a[i] == 'null':  # @50
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @51
            if i < len(a) and not a[i] == 'null':  # @52
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @53
        return root  # @55
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.diameterOfBinaryTree(s.tree(a))

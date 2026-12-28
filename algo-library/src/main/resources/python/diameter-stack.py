from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def diameterOfBinaryTree(self, root) -> int:  # @5
        best = 0  # @6
        st = deque()  # @7
        h = {}  # @8
        if root is not None:  # @9
            st.append(root)  # @10
        while st:  # @12
            p = st[-1]  # @13
            if p.left is not None and p.left not in h:  # @14
                st.append(p.left)  # @15
                continue  # @16
            if p.right is not None and p.right not in h:  # @18
                st.append(p.right)  # @19
                continue  # @20
            st.pop()  # @22
            left = h.get(p.left, 0)  # @23
            right = h.get(p.right, 0)  # @24
            best = max(best, left + right)  # @25
            value = 1 + max(left, right)  # @26
            h[p] = value  # @27
        return best  # @29

    class TreeNode:  # @32
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @34 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @35

    def tree(self, a: list[str]):  # @38
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @39
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @40
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @41
        q = deque()  # @42
        q.append(root)  # @43
        i = 1  # @44
        while i < len(a):  # @45
            if not q:  # @46
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @47
            if not a[i] == 'null':  # @48
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @49
            if i < len(a) and not a[i] == 'null':  # @50
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @51
        return root  # @53
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.diameterOfBinaryTree(s.tree(a))

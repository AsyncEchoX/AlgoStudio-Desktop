from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isBalanced(self, root) -> bool:  # @5
        ok = True  # @6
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
            if abs(left - right) > 1:  # @25
                ok = False  # @26
            value = 1 + max(left, right)  # @28
            h[p] = value  # @29
        return ok  # @31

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
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.isBalanced(s.tree(a))

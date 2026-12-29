from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isValidBST(self, root) -> bool:  # @5
        prev = None  # @6
        st = deque()  # @7
        cur = root  # @8
        while cur is not None or st:  # @9
            while cur is not None:  # @10
                st.append(cur)  # @11
                cur = cur.left  # @12
            cur = st.pop()  # @14
            if prev is not None and prev.val >= cur.val:  # @15
                return False  # @16
            prev = cur  # @18
            cur = cur.right  # @19
        return True  # @21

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
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.isValidBST(s.tree(a))

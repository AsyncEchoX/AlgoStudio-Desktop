from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxDepth(self, root) -> int:  # @5
        depth = 0  # @6
        st = deque()  # @7
        levels = deque()  # @8
        if root is not None:  # @9
            st.append(root)  # @10
            levels.append(1)  # @11
        while st:  # @13
            p = st.pop()  # @14
            level = levels.pop()  # @15
            depth = max(depth, level)  # @16
            if p.right is not None:  # @17
                st.append(p.right)  # @18
                levels.append(level + 1)  # @19
            if p.left is not None:  # @21
                st.append(p.left)  # @22
                levels.append(level + 1)  # @23
        return depth  # @26

    class TreeNode:  # @29
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @31 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @32

    def tree(self, a: list[str]):  # @35
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @36
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @37
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @38
        q = deque()  # @39
        q.append(root)  # @40
        i = 1  # @41
        while i < len(a):  # @42
            if not q:  # @43
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @44
            if not a[i] == 'null':  # @45
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @46
            if i < len(a) and not a[i] == 'null':  # @47
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @48
        return root  # @50
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.maxDepth(s.tree(a))

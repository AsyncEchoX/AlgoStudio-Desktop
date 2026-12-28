from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def levelOrder(self, root) -> list[list[int]]:  # @5
        ans = []  # @6
        q = deque()  # @7
        if root is not None:  # @8
            q.append(root)  # @- 将新元素追加到 q 末尾。
        while q:  # @9
            size = len(q)  # @10
            level = []  # @11
            for i in range(size):  # @12
                p = q.popleft()  # @13
                level.append(p.val)  # @14
                if p.left is not None:  # @15
                    q.append(p.left)  # @16
                if p.right is not None:  # @18
                    q.append(p.right)  # @19
            ans.append(level)  # @22
        return ans  # @24

    class TreeNode:  # @27
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @29 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @30

    def tree(self, a: list[str]):  # @33
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @34
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @35
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @36
        q = deque()  # @37
        q.append(root)  # @38
        i = 1  # @39
        while i < len(a):  # @40
            if not q:  # @41
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @42
            if not a[i] == 'null':  # @43
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @44
            if i < len(a) and not a[i] == 'null':  # @45
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @46
        return root  # @48
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.levelOrder(s.tree(a))

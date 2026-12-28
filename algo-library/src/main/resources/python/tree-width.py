from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。
from collections import namedtuple  # @- 用命名元组保存一组字段，让队列或堆中的记录可以按字段读取。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    Slot = namedtuple('Slot', 'node index')  # @5

    def widthOfBinaryTree(self, root) -> int:  # @6
        q = deque()  # @7
        if root is not None:  # @8
            q.append(Solution.Slot(root, 0))  # @- 将新元素追加到 q 末尾。
        best = 0  # @9
        while q:  # @10
            n = len(q)  # @11
            base = q[0].index  # @12
            width = q[-1].index - base + 1  # @13
            best = max(best, width)  # @14
            for k in range(n):  # @15
                cur = q.popleft()  # @16
                i = cur.index - base  # @17
                p = cur.node  # @18
                if p.left is not None:  # @19
                    q.append(Solution.Slot(p.left, 2 * i))  # @20
                if p.right is not None:  # @22
                    q.append(Solution.Slot(p.right, 2 * i + 1))  # @23
        return best  # @27

    class TreeNode:  # @30
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @32 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @33

    def tree(self, a: list[str]):  # @36
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @37
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @38
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @39
        q = deque()  # @40
        q.append(root)  # @41
        i = 1  # @42
        while i < len(a):  # @43
            if not q:  # @44
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @45
            if not a[i] == 'null':  # @46
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @47
            if i < len(a) and not a[i] == 'null':  # @48
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @49
        return root  # @51
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.widthOfBinaryTree(s.tree(a))

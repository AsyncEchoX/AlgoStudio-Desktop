from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def preorderTraversal(self, root) -> list[int]:  # @5
        ans = []  # @6
        cur = root  # @7
        while cur is not None:  # @8
            if cur.left is None:  # @9
                ans.append(cur.val)  # @10
                cur = cur.right  # @11
            else:  # @12
                pred = cur.left  # @13
                while pred.right is not None and pred.right is not cur:  # @14
                    pred = pred.right  # @15
                if pred.right is None:  # @17
                    ans.append(cur.val)  # @18
                    pred.right = cur  # @19
                    cur = cur.left  # @20
                else:  # @21
                    pred.right = None  # @22
                    cur = cur.right  # @23
        return ans  # @27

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
    data.check(len(a) <= 63, '最多 63 个树位置')
    return s.preorderTraversal(s.tree(a))

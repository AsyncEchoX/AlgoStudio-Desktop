from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def pathSum(self, root, targetSum: int) -> list[list[int]]:  # @5
        ans = []  # @6
        path = []  # @7
        self.walk(root, targetSum, path, ans)  # @8
        return ans  # @9

    def walk(self, p, need: int, path: list[int], ans: list[list[int]]) -> None:  # @12 need 表示当前节点到叶子还需凑出的总和。
        if p is None:  # @13
            return  # @14
        path.append(p.val)  # @16
        rest = need - p.val  # @17
        if p.left is None and p.right is None and rest == 0:  # @18
            ans.append(list(path))  # @19
        if p.left is not None:  # @21
            self.walk(p.left, rest, path, ans)  # @22
        if p.right is not None:  # @24
            self.walk(p.right, rest, path, ans)  # @25
        path.pop()  # @27
        return  # @28

    class TreeNode:  # @31
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @33 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @34

    def tree(self, a: list[str]):  # @37
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @38
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @39
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @40
        q = deque()  # @41
        q.append(root)  # @42
        i = 1  # @43
        while i < len(a):  # @44
            if not q:  # @45
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @46
            if not a[i] == 'null':  # @47
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @48
            if i < len(a) and not a[i] == 'null':  # @49
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @50
        return root  # @52
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.pathSum(s.tree(a), data.num())

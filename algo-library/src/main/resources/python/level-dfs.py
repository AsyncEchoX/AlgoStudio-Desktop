from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def levelOrder(self, root) -> list[list[int]]:  # @5
        ans = []  # @6
        self.collect(root, 0, ans)  # @7
        return ans  # @8

    def collect(self, p, depth: int, ans: list[list[int]]) -> None:  # @10
        if p is None:  # @11
            return  # @- 当前分支处理完毕，结束本次调用。
        if depth == len(ans):  # @12
            ans.append([])  # @- 将新元素追加到 ans 末尾。
        ans[depth].append(p.val)  # @13
        self.collect(p.left, depth + 1, ans)  # @14
        self.collect(p.right, depth + 1, ans)  # @15

    class TreeNode:  # @18
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @20 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @21

    def tree(self, a: list[str]):  # @24
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @25
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @26
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @27
        q = deque()  # @28
        q.append(root)  # @29
        i = 1  # @30
        while i < len(a):  # @31
            if not q:  # @32
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @33
            if not a[i] == 'null':  # @34
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @35
            if i < len(a) and not a[i] == 'null':  # @36
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @37
        return root  # @39
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.levelOrder(s.tree(a))

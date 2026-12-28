from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def postorderTraversal(self, root) -> list[int]:  # @5
        ans = []  # @6
        self.dfs(root, ans)  # @7
        return ans  # @8

    def dfs(self, node, ans: list[int]) -> None:  # @11
        if node is None:  # @12
            return  # @13
        self.dfs(node.left, ans)  # @15
        self.dfs(node.right, ans)  # @16
        ans.append(node.val)  # @17
        return  # @18

    class TreeNode:  # @21
        def __init__(self, x: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @23 两个引用分别指向左、右孩子，默认都为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = x  # @24

    def tree(self, data: list[str]):  # @27
        if len(data) == 0:  # @28
            return None  # @- 返回当前调用的结果 None。
        if data[0] == 'null' and len(data) == 1:  # @29
            return None  # @- 返回当前调用的结果 None。
        root = Solution.TreeNode(int(data[0]))  # @30
        q = deque()  # @31
        q.append(root)  # @32
        i = 1  # @33
        while i < len(data):  # @34
            if not q:  # @35
                raise ValueError('空节点不能再挂孩子')  # @- 输入校验未通过，空节点不能再挂孩子。
            p = q.popleft()  # @36
            if not data[i] == 'null':  # @37
                p.left = Solution.TreeNode(int(data[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @38
            if i < len(data) and not data[i] == 'null':  # @39
                p.right = Solution.TreeNode(int(data[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @40
        return root  # @42
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '最多 63 个树位置')
    return s.postorderTraversal(s.tree(a))

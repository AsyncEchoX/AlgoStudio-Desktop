from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def zigzagLevelOrder(self, root) -> list[list[int]]:  # @5
        ans = []  # @6
        self.collect(root, 0, ans)  # @7
        i = 1  # @- 跳过下标 0，从下一项开始检查。
        while i < len(ans):  # @8
            ans[i].reverse()  # @9
            i += 2  # @- 更新 i，供下一步使用。
        return ans  # @11

    def collect(self, p, depth: int, ans: list[list[int]]) -> None:  # @13
        if p is None:  # @14
            return  # @- 当前分支处理完毕，结束本次调用。
        if depth == len(ans):  # @15
            ans.append([])  # @- 将新元素追加到 ans 末尾。
        ans[depth].append(p.val)  # @16
        self.collect(p.left, depth + 1, ans)  # @17
        self.collect(p.right, depth + 1, ans)  # @18

    class TreeNode:  # @21
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @23 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @24

    def tree(self, a: list[str]):  # @27
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @28
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @29
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @30
        q = deque()  # @31
        q.append(root)  # @32
        i = 1  # @33
        while i < len(a):  # @34
            if not q:  # @35
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @36
            if not a[i] == 'null':  # @37
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @38
            if i < len(a) and not a[i] == 'null':  # @39
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @40
        return root  # @42
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.zigzagLevelOrder(s.tree(a))

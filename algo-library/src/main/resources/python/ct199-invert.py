from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def invertTree(self, root):  # @5
        q = deque()  # @6
        if root is not None:  # @7
            q.append(root)  # @- 将新元素追加到 q 末尾。
        while q:  # @8
            p = q.popleft()  # @9
            tmp = p.left  # @10
            p.left = p.right  # @11
            p.right = tmp  # @12
            if p.left is not None:  # @13
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            if p.right is not None:  # @14
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
        return root  # @16

    class TreeNode:  # @19
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @21 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @22

    def tree(self, a: list[str]):  # @25
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @26
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @27
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @28
        q = deque()  # @29
        q.append(root)  # @30
        i = 1  # @31
        while i < len(a):  # @32
            if not q:  # @33
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @34
            if not a[i] == 'null':  # @35
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @36
            if i < len(a) and not a[i] == 'null':  # @37
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @38
        return root  # @40

    def encode(self, root) -> list[int]:  # @43
        values = []  # @44
        q = []  # @45 此处允许保存 None
        q.append(root)  # @46
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(q):  # @47
            p = q[i]  # @48
            values.append(None if p is None else p.val)  # @49
            if p is not None:  # @50
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @- 更新 i，供下一步使用。
        while values and values[-1] is None:  # @52
            values.pop()  # @- 删除末尾元素。
        return values  # @53
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.encode(s.invertTree(s.tree(a)))

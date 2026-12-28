from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def zigzagLevelOrder(self, root) -> list[list[int]]:  # @5
        ans = []  # @6
        q = deque()  # @7
        forward = True  # @8
        if root is not None:  # @9
            q.append(root)  # @- 将新元素追加到 q 末尾。
        while q:  # @10
            size = len(q)  # @11
            row = []  # @12
            for i in range(size):  # @13
                p = q.popleft() if forward else q.pop()  # @14
                row.append(p.val)  # @15
                if forward:  # @16
                    if p.left is not None:  # @17
                        q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                    if p.right is not None:  # @18
                        q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
                else:  # @19
                    if p.right is not None:  # @20
                        q.appendleft(p.right)  # @- 逆向处理父节点时先把右孩子放到队首。
                    if p.left is not None:  # @21
                        q.appendleft(p.left)  # @- 再从队首插入左孩子，下一层就能从左往右读。
            ans.append(row)  # @24
            forward = not forward  # @25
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
    data.check(len(a) <= 63, '层序最多 63 个位置')
    return s.zigzagLevelOrder(s.tree(a))

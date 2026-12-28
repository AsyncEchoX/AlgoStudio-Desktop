from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isValidBST(self, root) -> bool:  # @5
        valid = True  # @6
        prev = None  # @7
        cur = root  # @8
        while cur is not None:  # @9
            if cur.left is None:  # @10
                if prev is not None and prev.val >= cur.val:  # @11
                    valid = False  # @- 把右侧计算结果保存到 valid。
                prev = cur  # @12
                cur = cur.right  # @13
            else:  # @14
                pred = cur.left  # @15
                while pred.right is not None and pred.right is not cur:  # @16
                    pred = pred.right  # @17
                if pred.right is None:  # @19
                    pred.right = cur  # @20
                    cur = cur.left  # @21
                else:  # @22
                    pred.right = None  # @23
                    if prev is not None and prev.val >= cur.val:  # @24
                        valid = False  # @- 把右侧计算结果保存到 valid。
                    prev = cur  # @25
                    cur = cur.right  # @26
        return valid  # @30

    class TreeNode:  # @33
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @35 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @36

    def tree(self, a: list[str]):  # @39
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @40
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @41
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @42
        q = deque()  # @43
        q.append(root)  # @44
        i = 1  # @45
        while i < len(a):  # @46
            if not q:  # @47
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @48
            if not a[i] == 'null':  # @49
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @50
            if i < len(a) and not a[i] == 'null':  # @51
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @52
        return root  # @54
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.isValidBST(s.tree(a))

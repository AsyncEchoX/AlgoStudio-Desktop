from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def flatten(self, root) -> None:  # @5
        p = root  # @6
        while p is not None:  # @7
            if p.left is not None:  # @8
                pred = p.left  # @9
                while pred.right is not None:  # @10
                    pred = pred.right  # @11
                pred.right = p.right  # @13
                p.right = p.left  # @14
                p.left = None  # @15
            p = p.right  # @17
        return  # @19

    class TreeNode:  # @22
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @24 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @25

    def tree(self, a: list[str]):  # @28
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @29
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @30
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @31
        q = deque()  # @32
        q.append(root)  # @33
        i = 1  # @34
        while i < len(a):  # @35
            if not q:  # @36
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @37
            if not a[i] == 'null':  # @38
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @39
            if i < len(a) and not a[i] == 'null':  # @40
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @41
        return root  # @43

    def output(self, root) -> list[int]:  # @46
        ans = []  # @47
        p = root  # @- 把右侧计算结果保存到 p。
        while p is not None:  # @48
            if p.left is not None:  # @49
                raise ValueError('仍有未处理的左子树')  # @- 输入校验未通过，仍有未处理的左子树。
            ans.append(p.val)  # @50
            p = p.right  # @- 把右侧计算结果保存到 p。
        return ans  # @52
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    root = s.tree(a)
    s.flatten(root)
    return s.output(root)

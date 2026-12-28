from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def pathSum(self, root, targetSum: int) -> int:  # @5
        freq = {}  # @6
        freq[0] = 1  # @7
        result = self.dfs(root, 0, targetSum, freq)  # @8
        return result  # @9

    def dfs(self, p, prefix: int, target: int, freq) -> int:  # @12
        if p is None:  # @13
            return 0  # @14
        subtotal = prefix + p.val  # @16
        here = freq.get(subtotal - target, 0)  # @17
        freq[subtotal] = freq.get(subtotal, 0) + 1  # @18
        left = self.dfs(p.left, subtotal, target, freq)  # @19
        right = self.dfs(p.right, subtotal, target, freq)  # @20
        freq[subtotal] -= 1  # @21
        if freq[subtotal] == 0:  # @- 判断 freq[subtotal] == 0，成立时执行下方缩进语句。
            freq.pop(subtotal, None)  # @- 回溯时移除计数归零的前缀，下一条路径不能使用它。
        total = here + left + right  # @22
        return total  # @23

    class TreeNode:  # @26
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @28 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @29

    def tree(self, a: list[str]):  # @32
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @33
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @34
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @35
        q = deque()  # @36
        q.append(root)  # @37
        i = 1  # @38
        while i < len(a):  # @39
            if not q:  # @40
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @41
            if not a[i] == 'null':  # @42
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @43
            if i < len(a) and not a[i] == 'null':  # @44
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @45
        return root  # @47
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    target = data.num()
    return s.pathSum(s.tree(a), target)

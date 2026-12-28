from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sumNumbers(self, root) -> int:  # @5
        subtotal = self.dfs(root, 0)  # @6
        if subtotal > (2**31 - 1):  # @7
            raise ValueError('总和超过 32 位整数')  # @- 输入校验未通过，总和超过 32 位整数。
        return subtotal  # @8

    def dfs(self, p, prefix: int) -> int:  # @10
        if p is None:  # @11
            return 0  # @12
        num = prefix * 10 + p.val  # @14
        if p.left is None and p.right is None:  # @15
            return num  # @16
        a = self.dfs(p.left, num)  # @18
        b = self.dfs(p.right, num)  # @19
        return a + b  # @20

    class TreeNode:  # @23
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @25 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @26

    def tree(self, a: list[str]):  # @29
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @30
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @31
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @32
        q = deque()  # @33
        q.append(root)  # @34
        i = 1  # @35
        while i < len(a):  # @36
            if not q:  # @37
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @38
            if not a[i] == 'null':  # @39
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @40
            if i < len(a) and not a[i] == 'null':  # @41
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @42
        return root  # @44
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '层序最多 63 个位置')
    depth = [0] * (2 * len(a) + 1)
    depth[0] = 1
    end = 1
    for i in range(len(a)):
        if not a[i] == 'null':
            data.check(re.fullmatch('[0-9]', a[i]) and depth[i] <= 10, '节点须为一位数字且最多 10 层')
            depth[end] = depth[i] + 1
            end += 1
            depth[end] = depth[i] + 1
            end += 1
    return s.sumNumbers(s.tree(a))

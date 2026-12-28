from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sumNumbers(self, root) -> int:  # @5
        q = deque()  # @6
        prefix = deque()  # @7
        subtotal = 0  # @8
        if root is not None:  # @9
            q.append(root)  # @10
            prefix.append(0)  # @11
        while q:  # @13
            p = q.popleft()  # @14
            before = prefix.popleft()  # @15
            num = before * 10 + p.val  # @16
            if p.left is None and p.right is None:  # @17
                subtotal += num  # @18
            if p.left is not None:  # @20
                q.append(p.left)  # @21
                prefix.append(num)  # @22
            if p.right is not None:  # @24
                q.append(p.right)  # @25
                prefix.append(num)  # @26
        if subtotal > (2**31 - 1):  # @29
            raise ValueError('总和超过 32 位整数')  # @- 输入校验未通过，总和超过 32 位整数。
        return subtotal  # @30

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

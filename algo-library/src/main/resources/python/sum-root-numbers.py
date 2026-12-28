from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sumNumbers(self, root) -> int:  # @5
        subtotal, num = 0, 0  # @6 subtotal 汇总各条路径的值，num 保存当前路径已经读到的数位。
        cur = root  # @7
        while cur is not None:  # @8
            if cur.left is None:  # @9
                num = num * 10 + cur.val  # @10
                if cur.right is None:  # @11
                    subtotal += num  # @12
                cur = cur.right  # @14
            else:  # @15
                pred = cur.left  # @16
                steps = 1  # @17
                while pred.right is not None and pred.right is not cur:  # @18
                    pred = pred.right  # @19
                    steps += 1  # @20
                if pred.right is None:  # @22
                    num = num * 10 + cur.val  # @23
                    pred.right = cur  # @24
                    cur = cur.left  # @25
                else:  # @26
                    if pred.left is None:  # @27
                        subtotal += num  # @28
                    pred.right = None  # @30
                    for k in range(steps):  # @31
                        num //= 10  # @32
                    cur = cur.right  # @34
        if subtotal > (2**31 - 1):  # @38
            raise ValueError('总和超过 32 位整数')  # @- 输入校验未通过，总和超过 32 位整数。
        return subtotal  # @39

    class TreeNode:  # @42
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @44 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @45

    def tree(self, a: list[str]):  # @48
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @49
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @50
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @51
        q = deque()  # @52
        q.append(root)  # @53
        i = 1  # @54
        while i < len(a):  # @55
            if not q:  # @56
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @57
            if not a[i] == 'null':  # @58
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @59
            if i < len(a) and not a[i] == 'null':  # @60
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @61
        return root  # @63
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

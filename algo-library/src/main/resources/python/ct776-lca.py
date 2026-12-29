from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lowestCommonAncestor(self, root, p, q):  # @5
        answer = self.find(root, p, q)  # @6
        return answer  # @7

    def find(self, v, p, q):  # @10
        if v is None or v is p or v is q:  # @11
            return v  # @12
        a = self.find(v.left, p, q)  # @14
        b = self.find(v.right, p, q)  # @15
        result = b if a is None else a if b is None else v  # @16
        return result  # @17

    class TreeNode:  # @20
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @22 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @23

    def tree(self, a: list[str]):  # @26
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @27
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @28
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @29
        q = deque()  # @30
        q.append(root)  # @31
        i = 1  # @32
        while i < len(a):  # @33
            if not q:  # @34
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @35
            if not a[i] == 'null':  # @36
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @37
            if i < len(a) and not a[i] == 'null':  # @38
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @39
        return root  # @41

    def targets(self, root, x: int, y: int):  # @44
        if x == y:  # @45
            raise ValueError('请选择两个不同的目标值')  # @- 输入校验未通过，请选择两个不同的目标值。
        q = deque()  # @46
        if root is not None:  # @47
            q.append(root)  # @- 将新元素追加到 q 末尾。
        seen = set()  # @48
        pair = [None] * 2  # @49
        while q:  # @50
            p = q.popleft()  # @51
            if p.val in seen:  # @52
                raise ValueError('目标按值指定，请输入互异的节点值')  # @- 输入校验未通过，目标按值指定，请输入互异的节点值。
            seen.add(p.val)  # @- 执行 seen.add(p.val)。
            if p.val == x:  # @53
                pair[0] = p  # @- 把右侧计算结果保存到 pair[0]。
            if p.val == y:  # @54
                pair[1] = p  # @- 把右侧计算结果保存到 pair[1]。
            if p.left is not None:  # @55
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            if p.right is not None:  # @56
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
        if pair[0] is None or pair[1] is None:  # @58
            raise ValueError('两个目标必须都在树内')  # @- 输入校验未通过，两个目标必须都在树内。
        return pair  # @59
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    root = s.tree(a)
    x = data.num()
    y = data.num()
    pair = s.targets(root, x, y)
    return s.lowestCommonAncestor(root, pair[0], pair[1]).val

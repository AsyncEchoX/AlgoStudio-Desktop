from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lowestCommonAncestor(self, root, p, q):  # @5
        parent = {}  # @6
        todo = deque()  # @7
        todo.append(root)  # @8
        while todo:  # @9
            cur = todo.popleft()  # @10
            if cur.left is not None:  # @11
                parent[cur.left] = cur  # @12
                todo.append(cur.left)  # @13
            if cur.right is not None:  # @15
                parent[cur.right] = cur  # @16
                todo.append(cur.right)  # @17
        seen = set()  # @20
        while p is not None:  # @21
            seen.add(p)  # @22
            p = parent.get(p)  # @23
        while q not in seen:  # @25
            q = parent.get(q)  # @26
        return q  # @28

    class TreeNode:  # @31
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @33 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @34

    def tree(self, a: list[str]):  # @37
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @38
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @39
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @40
        q = deque()  # @41
        q.append(root)  # @42
        i = 1  # @43
        while i < len(a):  # @44
            if not q:  # @45
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @46
            if not a[i] == 'null':  # @47
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @48
            if i < len(a) and not a[i] == 'null':  # @49
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @50
        return root  # @52

    def targets(self, root, x: int, y: int):  # @57
        if x == y:  # @58
            raise ValueError('请选择两个不同的目标值')  # @- 输入校验未通过，请选择两个不同的目标值。
        q = deque()  # @59
        if root is not None:  # @60
            q.append(root)  # @- 将新元素追加到 q 末尾。
        seen = set()  # @61
        pair = [None] * 2  # @62
        while q:  # @63
            p = q.popleft()  # @64
            if p.val in seen:  # @65
                raise ValueError('目标按值指定，请输入互异的节点值')  # @- 输入校验未通过，目标按值指定，请输入互异的节点值。
            seen.add(p.val)  # @- 记录从第一个节点向上走过的值，便于另一条路径检查交点。
            if p.val == x:  # @66
                pair[0] = p  # @- 把右侧计算结果保存到 pair[0]。
            if p.val == y:  # @67
                pair[1] = p  # @- 把右侧计算结果保存到 pair[1]。
            if p.left is not None:  # @68
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            if p.right is not None:  # @69
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
        if pair[0] is None or pair[1] is None:  # @71
            raise ValueError('两个目标必须都在树内')  # @- 输入校验未通过，两个目标必须都在树内。
        return pair  # @72
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    root = s.tree(a)
    x = data.num()
    y = data.num()
    pair = s.targets(root, x, y)
    return s.lowestCommonAncestor(root, pair[0], pair[1]).val

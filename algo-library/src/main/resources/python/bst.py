class Solution:  # @4 把解法和辅助方法放在同一类中。
    def process(self, ops: list[list[int]]) -> list[list[int]]:  # @5
        root = None  # @6
        queries = []  # @7
        for op in ops:  # @8
            key = op[1]  # @9
            if op[0] == 1:  # @10
                root = self.insert(root, key)  # @11
            elif op[0] == 0:  # @12
                queries.append(0 if self.searchBST(root, key) is None else 1)  # @13
            else:  # @14
                root = self.erase(root, key)  # @15
        ordered = []  # @18
        self.inorder(root, ordered)  # @19
        return [queries, ordered]  # @20

    def searchBST(self, root, val: int):  # @23
        p = root  # @24
        while p is not None and p.val != val:  # @25
            p = p.left if val < p.val else p.right  # @26
        return p  # @28 命中返回该节点，否则为 None

    def insert(self, p, key: int):  # @31
        if p is None:  # @32
            leaf = Solution.TreeNode(key)  # @33
            return leaf  # @34
        if key < p.val:  # @36
            p.left = self.insert(p.left, key)  # @37
        elif key > p.val:  # @38
            p.right = self.insert(p.right, key)  # @39
        return p  # @41

    def erase(self, p, key: int):  # @44
        if p is None:  # @45
            return None  # @46
        if key < p.val:  # @48
            p.left = self.erase(p.left, key)  # @49
        elif key > p.val:  # @50
            p.right = self.erase(p.right, key)  # @51
        else:  # @52
            if p.left is None or p.right is None:  # @53
                child = p.right if p.left is None else p.left  # @54
                return child  # @55
            next = p.right  # @57
            while next.left is not None:  # @58
                next = next.left  # @- 沿左孩子寻找这棵子树的最小键。
            p.val = next.val  # @59
            p.right = self.erase(p.right, next.val)  # @60
        return p  # @62

    class TreeNode:  # @65
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @67
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @68

    def inorder(self, p, out: list[int]) -> None:  # @71
        if p is None:  # @72
            return  # @- 当前分支处理完毕，结束本次调用。
        self.inorder(p.left, out)  # @73
        out.append(p.val)  # @74
        self.inorder(p.right, out)  # @75
# %%
def solve(data, s):
    ops = data.grid()
    data.check(len(ops) <= 36, '最多 36 次操作')
    for op in ops:
        data.check(len(op) == 2 and op[0] >= -1 and op[0] <= 1, '每条操作为 1 键、0 键或 -1 键')
    return s.process(ops)

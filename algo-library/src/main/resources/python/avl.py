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
        p = self.balance(p)  # @41
        return p  # @42

    def erase(self, p, key: int):  # @45
        if p is None:  # @46
            return None  # @47
        if key < p.val:  # @49
            p.left = self.erase(p.left, key)  # @50
        elif key > p.val:  # @51
            p.right = self.erase(p.right, key)  # @52
        else:  # @53
            if p.left is None or p.right is None:  # @54
                child = p.right if p.left is None else p.left  # @55
                return child  # @56
            next = p.right  # @58
            while next.left is not None:  # @59
                next = next.left  # @- 沿左孩子寻找这棵子树的最小键。
            p.val = next.val  # @60
            p.right = self.erase(p.right, next.val)  # @61
        p = self.balance(p)  # @63
        return p  # @64

    def height(self, p) -> int:  # @67
        return 0 if p is None else p.height  # @68

    def pull(self, p) -> None:  # @71
        p.height = 1 + max(self.height(p.left), self.height(p.right))  # @72

    def diff(self, p) -> int:  # @75
        return self.height(p.left) - self.height(p.right)  # @76

    def balance(self, p):  # @79
        self.pull(p)  # @80
        d = self.diff(p)  # @81
        if d > 1:  # @82
            if self.diff(p.left) < 0:  # @83
                p.left = self.left(p.left)  # @84
            return self.right(p)  # @86
        if d < -1:  # @88
            if self.diff(p.right) > 0:  # @89
                p.right = self.right(p.right)  # @90
            return self.left(p)  # @92
        return p  # @94

    def right(self, p):  # @97
        q = p.left  # @98
        p.left = q.right  # @99
        q.right = p  # @100
        self.pull(p)  # @101
        self.pull(q)  # @102
        return q  # @103

    def left(self, p):  # @106
        q = p.right  # @107
        p.right = q.left  # @108
        q.left = p  # @109
        self.pull(p)  # @110
        self.pull(q)  # @111
        return q  # @112

    class TreeNode:  # @115
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @117
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.height = 1  # @118
            self.val = val  # @119

    def inorder(self, p, out: list[int]) -> None:  # @122
        if p is None:  # @123
            return  # @- 当前分支处理完毕，结束本次调用。
        self.inorder(p.left, out)  # @124
        out.append(p.val)  # @125
        self.inorder(p.right, out)  # @126
# %%
def solve(data, s):
    ops = data.grid()
    data.check(len(ops) <= 36, '最多 36 次操作')
    for op in ops:
        data.check(len(op) == 2 and op[0] >= -1 and op[0] <= 1, '每条操作为 1 键、0 键或 -1 键')
    return s.process(ops)

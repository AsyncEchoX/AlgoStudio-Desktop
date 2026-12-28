class Solution:  # @4 把解法和辅助方法放在同一类中。
    def process(self, ops: list[list[int]]) -> list[list[int]]:  # @5
        root = None  # @6
        queries = []  # @7
        for op in ops:  # @8
            key = op[1]  # @9
            if op[0] == 1:  # @10
                root = self.insert(root, key)  # @11
                root.red = False  # @12
            elif op[0] == 0:  # @13
                queries.append(0 if self.searchBST(root, key) is None else 1)  # @14
            elif self.searchBST(root, key) is None:  # @15
                continue  # @16
            else:  # @17
                if not self.red(root.left) and not self.red(root.right):  # @18
                    root.red = True  # @19
                root = self.erase(root, key)  # @21
                if root is not None:  # @22
                    root.red = False  # @- 把右侧计算结果保存到 root.red。
        ordered = []  # @25
        self.inorder(root, ordered)  # @26
        return [queries, ordered]  # @27

    def searchBST(self, root, val: int):  # @30
        p = root  # @31
        while p is not None and p.val != val:  # @32
            p = p.left if val < p.val else p.right  # @33
        return p  # @35 命中返回该节点，否则为 None

    def insert(self, p, key: int):  # @38
        if p is None:  # @39
            leaf = Solution.TreeNode(key)  # @40
            return leaf  # @41
        if key < p.val:  # @43
            p.left = self.insert(p.left, key)  # @44
        elif key > p.val:  # @45
            p.right = self.insert(p.right, key)  # @46
        p = self.balance(p)  # @48
        return p  # @49

    def red(self, p) -> bool:  # @52
        return p is not None and p.red  # @53

    def left(self, p):  # @56
        q = p.right  # @57
        p.right = q.left  # @58
        q.left = p  # @59
        q.red = p.red  # @60
        p.red = True  # @61
        return q  # @62

    def right(self, p):  # @65
        q = p.left  # @66
        p.left = q.right  # @67
        q.right = p  # @68
        q.red = p.red  # @69
        p.red = True  # @70
        return q  # @71

    def flip(self, p) -> None:  # @74
        p.red = not p.red  # @75
        p.left.red = not p.left.red  # @76
        p.right.red = not p.right.red  # @77

    def balance(self, p):  # @80
        if self.red(p.right) and not self.red(p.left):  # @81
            p = self.left(p)  # @- 把右侧计算结果保存到 p。
        if self.red(p.left) and self.red(p.left.left):  # @82
            p = self.right(p)  # @- 把右侧计算结果保存到 p。
        if self.red(p.left) and self.red(p.right):  # @83
            self.flip(p)  # @- 翻转当前节点与两个孩子的颜色，处理两条红色子链接。
        return p  # @84

    def moveLeft(self, p):  # @87
        self.flip(p)  # @88
        if self.red(p.right.left):  # @89
            p.right = self.right(p.right)  # @90
            p = self.left(p)  # @91
            self.flip(p)  # @92
        return p  # @94

    def moveRight(self, p):  # @97
        self.flip(p)  # @98
        if self.red(p.left.left):  # @99
            p = self.right(p)  # @100
            self.flip(p)  # @101
        return p  # @103

    def eraseMin(self, p):  # @106
        if p.left is None:  # @107
            return None  # @108
        if not self.red(p.left) and not self.red(p.left.left):  # @110
            p = self.moveLeft(p)  # @- 把右侧计算结果保存到 p。
        p.left = self.eraseMin(p.left)  # @111
        p = self.balance(p)  # @112
        return p  # @113

    def erase(self, p, key: int):  # @116
        if key < p.val:  # @117
            if not self.red(p.left) and not self.red(p.left.left):  # @118
                p = self.moveLeft(p)  # @- 把右侧计算结果保存到 p。
            p.left = self.erase(p.left, key)  # @119
        else:  # @120
            if self.red(p.left):  # @121
                p = self.right(p)  # @- 把右侧计算结果保存到 p。
            if key == p.val and p.right is None:  # @122
                return None  # @123
            if not self.red(p.right) and not self.red(p.right.left):  # @125
                p = self.moveRight(p)  # @- 把右侧计算结果保存到 p。
            if key == p.val:  # @126
                next = p.right  # @127
                while next.left is not None:  # @128
                    next = next.left  # @- 沿左孩子寻找这棵子树的最小键。
                p.val = next.val  # @129
                p.right = self.eraseMin(p.right)  # @130
            else:  # @131
                p.right = self.erase(p.right, key)  # @132
        p = self.balance(p)  # @135
        return p  # @136

    class TreeNode:  # @139
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @141
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.red = True  # @142
            self.val = val  # @143

    def inorder(self, p, out: list[int]) -> None:  # @146
        if p is None:  # @147
            return  # @- 当前分支处理完毕，结束本次调用。
        self.inorder(p.left, out)  # @148
        out.append(p.val)  # @149
        self.inorder(p.right, out)  # @150
# %%
def solve(data, s):
    ops = data.grid()
    data.check(len(ops) <= 36, '最多 36 次操作')
    for op in ops:
        data.check(len(op) == 2 and op[0] >= -1 and op[0] <= 1, '每条操作为 1 键、0 键或 -1 键')
    return s.process(ops)

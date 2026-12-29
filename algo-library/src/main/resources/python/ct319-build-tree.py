class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.pos = {}  # @5
        self.cursor = 0  # @6

    def buildTree(self, preorder: list[int], inorder: list[int]):  # @8
        if len(preorder) != len(inorder):  # @9
            raise ValueError('两行长度必须相等')  # @- 输入校验未通过，两行长度必须相等。
        self.pos.clear()  # @10
        self.cursor = 0  # @11
        for i in range(len(inorder)):  # @12
            if inorder[i] in self.pos:  # @13
                raise ValueError('请使用互不重复的节点值')  # @- 输入校验未通过，请使用互不重复的节点值。
            self.pos[inorder[i]] = i  # @- 把右侧计算结果保存到 self.pos[inorder[i]]。
        root = self.build(preorder, 0, len(inorder))  # @15
        return root  # @16

    def build(self, preorder: list[int], left: int, right: int):  # @19
        if left >= right:  # @20
            return None  # @21
        val = preorder[self.cursor]  # @23
        self.cursor += 1  # @- 更新 self.cursor，供下一步使用。
        mid = self.pos.get(val, -1)  # @24
        if mid < left or mid >= right:  # @25
            raise ValueError('前序和中序不对应同一棵互异值二叉树')  # @- 输入校验未通过，前序和中序不对应同一棵互异值二叉树。
        p = Solution.TreeNode(val)  # @26
        p.left = self.build(preorder, left, mid)  # @27
        p.right = self.build(preorder, mid + 1, right)  # @28
        return p  # @29

    class TreeNode:  # @32
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @34 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @35

    def encode(self, root) -> list[int]:  # @39
        values = []  # @40
        q = []  # @41 此处允许保存 None
        q.append(root)  # @42
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(q):  # @43
            p = q[i]  # @44
            values.append(None if p is None else p.val)  # @45
            if p is not None:  # @46
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @- 更新 i，供下一步使用。
        while values and values[-1] is None:  # @48
            values.pop()  # @- 删除末尾元素。
        return values  # @49
# %%
def solve(data, s):
    pre = data.ints()
    order = data.ints()
    data.check(len(pre) <= 31, '最多 31 个节点')
    return s.encode(s.buildTree(pre, order))

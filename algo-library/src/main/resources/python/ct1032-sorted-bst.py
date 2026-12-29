class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortedArrayToBST(self, nums: list[int]):  # @5
        root = self.build(nums, 0, len(nums))  # @6
        return root  # @7

    def build(self, a: list[int], left: int, right: int):  # @10
        if left >= right:  # @11
            return None  # @12
        mid = left + (right - left) // 2  # @14
        p = Solution.TreeNode(a[mid])  # @15
        p.left = self.build(a, left, mid)  # @16
        p.right = self.build(a, mid + 1, right)  # @17
        return p  # @18

    class TreeNode:  # @21
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @23 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @24

    def encode(self, root) -> list[int]:  # @28
        values = []  # @29
        q = []  # @30 此处允许保存 None
        q.append(root)  # @31
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(q):  # @32
            p = q[i]  # @33
            values.append(None if p is None else p.val)  # @34
            if p is not None:  # @35
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @- 更新 i，供下一步使用。
        while values and values[-1] is None:  # @37
            values.pop()  # @- 删除末尾元素。
        return values  # @38
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 31, '最多 31 个键')
    for i in range(1, len(a)):
        data.check(a[i - 1] < a[i], '需要严格递增数组')
    return s.encode(s.sortedArrayToBST(a))

from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def buildTree(self, pre: list[int], order: list[int]):  # @5
        n = len(pre)  # @6
        if n == 0:  # @7
            return None  # @8
        root = Solution.TreeNode(pre[0])  # @10
        st = deque()  # @11
        st.append(root)  # @12
        j = 0  # @13
        for i in range(1, n):  # @14
            parent = None  # @15
            while st and st[-1].val == order[j]:  # @16
                parent = st.pop()  # @17
                j += 1  # @18
            p = Solution.TreeNode(pre[i])  # @20
            if parent is None:  # @21
                st[-1].left = p  # @22
            else:  # @23
                parent.right = p  # @24
            st.append(p)  # @26
        while st:  # @28
            top = st.pop()  # @29
            if top.val != order[j]:  # @30
                raise ValueError('两行遍历不一致')  # @31
            j += 1  # @- 更新 j，供下一步使用。
        return root  # @34

    class TreeNode:  # @37
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @39 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @40

    def encode(self, root) -> list[int]:  # @44
        values = []  # @45
        q = []  # @46 此处允许保存 None
        q.append(root)  # @47
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(q):  # @48
            p = q[i]  # @49
            values.append(None if p is None else p.val)  # @50
            if p is not None:  # @51
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @- 更新 i，供下一步使用。
        while values and values[-1] is None:  # @53
            values.pop()  # @- 删除末尾元素。
        return values  # @54
# %%
def solve(data, s):
    pre = data.ints()
    order = data.ints()
    data.check(len(pre) <= 31 and len(pre) == len(order) and len(set(order)) == len(order), '遍历必须等长、节点互异且不超过 31 个')
    return s.encode(s.buildTree(pre, order))

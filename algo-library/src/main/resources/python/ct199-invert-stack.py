from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def invertTree(self, root):  # @5
        st = deque()  # @6
        if root is not None:  # @7
            st.append(root)  # @8
        while st:  # @10
            p = st.pop()  # @11
            tmp = p.left  # @12
            p.left = p.right  # @13
            p.right = tmp  # @14
            if p.right is not None:  # @15
                st.append(p.right)  # @16
            if p.left is not None:  # @18
                st.append(p.left)  # @19
        return root  # @22

    class TreeNode:  # @25
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.left = None  # @27 左右子树根，空位为 None
            self.right = None  # @- 创建树节点时，右子树暂为空。
            self.val = val  # @28

    def tree(self, a: list[str]):  # @31
        if len(a) == 0 or len(a) == 1 and a[0] == 'null':  # @32
            return None  # @- 返回当前调用的结果 None。
        if a[0] == 'null':  # @33
            raise ValueError('空根不能再有孩子')  # @- 输入校验未通过，空根不能再有孩子。
        root = Solution.TreeNode(int(a[0]))  # @34
        q = deque()  # @35
        q.append(root)  # @36
        i = 1  # @37
        while i < len(a):  # @38
            if not q:  # @39
                raise ValueError('输入中有找不到父节点的孩子')  # @- 输入校验未通过，输入中有找不到父节点的孩子。
            p = q.popleft()  # @40
            if not a[i] == 'null':  # @41
                p.left = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成左孩子并接回父节点。
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
            i += 1  # @42
            if i < len(a) and not a[i] == 'null':  # @43
                p.right = Solution.TreeNode(int(a[i]))  # @- 把当前非空词元建成右孩子并接回父节点。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @44
        return root  # @46

    def encode(self, root) -> list[int]:  # @51
        values = []  # @52
        q = []  # @53 此处允许保存 None
        q.append(root)  # @54
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(q):  # @55
            p = q[i]  # @56
            values.append(None if p is None else p.val)  # @57
            if p is not None:  # @58
                q.append(p.left)  # @- 把左孩子加入队尾，保持层序。
                q.append(p.right)  # @- 把右孩子加入队尾，保持层序。
            i += 1  # @- 更新 i，供下一步使用。
        while values and values[-1] is None:  # @60
            values.pop()  # @- 删除末尾元素。
        return values  # @61
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 63, '树的层序输入最多 63 个位置')
    return s.encode(s.invertTree(s.tree(a)))
